(function () {
  const $ = (id) => document.getElementById(id);
  const results = $("results");
  const escape = (text) =>
    String(text).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const percent = (x) => x.toFixed(1) + "%";
  const points = (x) =>
    Math.abs(x) < 0.05
      ? '<span class="muted">0</span>'
      : (x > 0 ? "+" : "&minus;") + Math.abs(x).toFixed(1);
  const price = (a, b) => (a === b ? a : `${a} &rarr; ${b}`);

  // An item that left the game can have no file: the empty place keeps its size.
  const picture = (id) =>
    `<img class="picture" src="images/items/${id.replace("item_", "")}.png" width="44" height="32" alt=""
      loading="lazy" onerror="this.removeAttribute('src')">`;

  const NAME = {
    key: "name",
    title: "Item",
    show: (r) =>
      `<div class="named">${picture(r.id)}<span><strong>${escape(r.name)}</strong>` +
      (r.part_without_price ? ' <span class="badge">part without a price</span>' : "") +
      "</span></div>",
  };
  const PRICE = { key: "cost_after", title: "Price, g", show: (r) => price(r.cost_before, r.cost_after) };
  const values = (old, now, tip) => [
    { key: "before", title: old, tip, show: (r) => percent(r.before) },
    { key: "after", title: now, tip, show: (r) => percent(r.after) },
  ];
  const shift = (key, title, big = false) => ({ key, title, big, show: (r) => points(r[key]) });

  let shown = null; // columns, rows, sort, intro, tail
  let open = new Set(); // ids of the rows that show their causes
  let request = 0;

  function load(src, name) {
    return new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = src;
      script.onload = () => (script.remove(), resolve(window[name]));
      script.onerror = () => (script.remove(), reject(new Error("Cannot load " + src)));
      document.head.append(script);
    });
  }

  const list = (items, show = (i) => escape(i.name)) => items.map(show).join(", ") || "none";
  const block = (title, text) => `<h2>${title}</h2><p>${text}</p>`;

  // One model for both patches, every shift with its causes.
  async function report(patch) {
    const d = await load(`patch_${patch}/changes.js`, "PATCH_CHANGES");
    return {
      columns: [
        NAME,
        shift("by_valve", "Valve, total", true),
        shift("by_item", "Valve: this item"),
        shift("by_price", "Valve: prices of stats"),
        PRICE,
        ...values(d.previous, d.current, `Value / price, the model of ${d.current}`),
        shift("melee", "Valve, melee"),
        shift("ranged", "Valve, ranged"),
        shift("by_model", "Our model"),
      ],
      rows: d.items,
      causes: true,
      sort: { key: "by_valve", mode: "size" },
      intro: `<p>Value of an item as a percent of its price. The model of ${d.current} counts both
        patches, so the shifts of Valve and ours stand apart. Shifts are in percent points.</p><ul>
        <li><b>Valve: this item</b>: Valve changed the item or its price.</li>
        <li><b>Valve: prices of stats</b>: Valve changed an item that sets the price of a stat, or what
        an attribute gives.</li>
        <li><b>Our model</b>: we count in another way than the published page of ${d.previous}. Not a part
        of the total of Valve.</li></ul>
        <p>The order of the steps is our choice: another order splits the same shift in another way.
        Tap an item for the causes.</p>`,
      tail:
        block(`New in ${d.current}`, list(d.new, (i) => `${escape(i.name)} ${percent(i.percent)}`)) +
        block("Gone from the shop", list(d.gone)) +
        (d.incomparable.length
          ? block("Cannot be compared", list(d.incomparable, (i) => escape(`${i.name}: ${i.why}`)))
          : "") +
        block(`Not moved: ${d.not_moved.length} items`, list(d.not_moved)),
    };
  }

  // Published pages: each with the model of its time.
  async function published(old, now) {
    const a = await load(`patch_${old}/data.js`, "PATCH_DATA");
    const b = await load(`patch_${now}/data.js`, "PATCH_DATA");
    const before = new Map(a.items.map((i) => [i.id, i]));
    const after = new Set(b.items.map((i) => i.id));
    const value = (i) => (i.effective_cost / i.real_cost) * 100;
    const rows = b.items
      .filter((i) => before.has(i.id))
      .map((i) => {
        const was = before.get(i.id);
        return {
          id: i.id,
          name: i.name,
          part_without_price: i.part_without_price || was.part_without_price,
          cost_before: was.real_cost,
          cost_after: i.real_cost,
          before: value(was),
          after: value(i),
          shift: value(i) - value(was),
        };
      });
    return {
      columns: [NAME, shift("shift", "Shift", true), PRICE, ...values(old, now, "Value / price")],
      rows,
      causes: false,
      sort: { key: "shift", mode: "size" },
      intro: `<p class="warning">These are the numbers of the published pages. The models could differ,
        so a shift can be ours and not an edit of Valve.</p>
        <p>Value of an item as a percent of its price. Shifts are in percent points.</p>`,
      tail:
        block(`Only on the page of ${now}`, list(b.items.filter((i) => !before.has(i.id)))) +
        block(`Only on the page of ${old}`, list(a.items.filter((i) => !after.has(i.id)))) +
        '<p class="muted">An item can leave the page and stay in the game: the model does not price it now.</p>',
    };
  }

  function causes(row) {
    const parts = [
      ["This item", row.why_item],
      ["Prices of stats", row.why_price],
      ["Our model", row.why_model],
    ];
    return parts
      .filter(([, reasons]) => reasons.length)
      .map(([title, reasons]) => `<p><b>${title}:</b> ${reasons.map(escape).join("; ")}</p>`)
      .join("");
  }

  function draw() {
    const { columns, rows, sort, intro, tail } = shown;
    const by = (a, b) =>
      sort.key === "name" ? a.name.localeCompare(b.name) : a[sort.key] - b[sort.key];
    const order = {
      size: (a, b) => Math.abs(b[sort.key]) - Math.abs(a[sort.key]),
      down: (a, b) => by(b, a),
      up: by,
    }[sort.mode];
    const text = $("search").value.trim().toLowerCase();
    const visible = rows.filter((r) => r.name.toLowerCase().includes(text)).sort(order);
    const mark = { size: " (size)", down: " \u25BC", up: " \u25B2" }[sort.mode];
    const head = columns
      .map((c) => {
        const title = c.title + (c.key === sort.key ? mark : "");
        return `<th data-key="${c.key}" title="${c.tip || ""}">${title}</th>`;
      })
      .join("");
    const body = visible
      .map((r) => {
        const cells = columns.map((c) => `<td${c.big ? ' class="big"' : ""}>${c.show(r)}</td>`).join("");
        return shown.causes
          ? `<tr class="item" tabindex="0" data-id="${r.id}">${cells}</tr>
             <tr class="more"${open.has(r.id) ? "" : " hidden"}><td colspan="${columns.length}">${causes(r)}</td></tr>`
          : `<tr class="item plain">${cells}</tr>`;
      })
      .join("");
    results.innerHTML = `<div class="about">${intro}</div>
      <div class="table-container"><table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table></div>
      ${visible.length ? "" : "<p>No item found among those that moved.</p>"}
      <div class="about">${tail}</div>`;
  }

  async function compare() {
    const mine = ++request;
    const old = $("old").value;
    const now = $("new").value;
    try {
      const next = await (PATCHES_REPORTS[now] === old ? report(now) : published(old, now));
      if (mine !== request) return; // the reader has picked another pair
      shown = next;
      open = new Set();
      draw();
    } catch (error) {
      if (mine === request) results.innerHTML = `<p class="about warning">${escape(error.message)}</p>`;
    }
  }

  function fill(select, patches, chosen) {
    select.innerHTML = patches
      .map((p) => `<option${p === chosen ? " selected" : ""}>${p}</option>`)
      .join("");
  }

  function pickNew() {
    const older = PATCHES_LIST.slice(0, PATCHES_LIST.indexOf($("new").value));
    const kept = older.includes($("old").value) ? $("old").value : older.at(-1);
    fill($("old"), older.reverse(), kept);
    compare();
  }

  function toggle(row) {
    const id = row.dataset.id;
    open.has(id) ? open.delete(id) : open.add(id);
    row.nextElementSibling.hidden = !open.has(id);
  }

  results.addEventListener("click", (event) => {
    const head = event.target.closest("th");
    const row = event.target.closest("tr.item:not(.plain)");
    if (head) {
      const key = head.dataset.key;
      const modes = { name: ["up", "down"], cost_after: ["down", "up"], before: ["down", "up"], after: ["down", "up"] };
      const cycle = modes[key] || ["size", "down", "up"];
      const next = shown.sort.key === key ? cycle.indexOf(shown.sort.mode) + 1 : 0;
      shown.sort = { key, mode: cycle[next % cycle.length] };
      draw();
    } else if (row) {
      toggle(row);
    }
  });
  results.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && event.target.matches("tr.item")) toggle(event.target);
  });
  $("search").addEventListener("input", () => shown && draw());
  $("new").addEventListener("change", pickNew);
  $("old").addEventListener("change", compare);

  if (PATCHES_LIST.length < 2) {
    results.innerHTML = '<p class="about">A comparison needs two published patches.</p>';
  } else {
    fill($("new"), PATCHES_LIST.slice(1).reverse(), PATCHES_LATEST);
    pickNew();
  }
})();
