(function () {
  const $ = (id) => document.getElementById(id);
  const rows = [...document.querySelectorAll("#records .item")];
  const byId = new Map(rows.map((row) => [row.dataset.id, row]));
  const filter = filters(rows, render);
  const plot = scatter($("plot"), $("panel"), panel);
  const TYPES = ["strength", "agility", "intellect", "universal"];
  const dots = () => $("mode").value !== "candles";
  let size = "";
  const measure = () => `${$("plot").clientWidth} ${$("plot").clientHeight}`;

  function link(item) {
    const node = document.createElement("a");
    node.href = "items_table.html?item=" + item.id;
    node.textContent = "Show in the table";
    return node;
  }

  // others: names of the candles that this one may hide
  function panel(item, pinned, others) {
    const node = document.createElement("div");
    const stats = filter.view() === "stats";
    const percent = (gold) => Math.round((gold / item.price) * 100) + "%";
    const line = (name, text) => `<tr><td>${name}</td><td>${text}</td></tr>`;
    const brief = `<table>${line("Price", item.price + " g")}
      ${line(stats ? "Stats only, mean" : "Value, mean", `${Math.round(item.middle)} g, ${percent(item.middle)}`)}
      ${
        TYPES.includes($("mode").value)
          ? line($("mode").selectedOptions[0].textContent, `${Math.round(item.point)} g, ${percent(item.point)}`)
          : ""
      }
      ${item.top > item.bottom ? line("Different heroes", `${percent(item.bottom)} to ${percent(item.top)}`) : ""}
      ${item.top > item.bottom ? line("The best heroes for it", item.who) : ""}
      ${
        item.low < item.bottom || item.high > item.top
          ? line("With our guesses", `${percent(item.low)} to ${percent(item.high)}`)
          : ""
      }</table>
      ${item.part ? `<p>Not complete: ${stats ? "a stat" : "a part of the item"} has no price.</p>` : ""}`;
    node.innerHTML =
      '<button class="close" type="button" aria-label="Close">&times;</button><h3></h3><p class="others"></p>' +
      (pinned && !stats ? "" : brief) +
      (pinned ? (stats ? "<h3>The whole item</h3>" : "") : "<p>Click for details.</p>");
    node.querySelector("h3").append(byId.get(item.id).querySelector(".picture").cloneNode(), item.name);
    const hidden = node.querySelector(".others");
    if (others.length) hidden.textContent = `Also here, click again: ${others.join(", ")}`;
    else hidden.remove();
    return pinned ? [node, byId.get(item.id).querySelector(".details").cloneNode(true), link(item)] : [node];
  }

  function render() {
    plot.hide();
    size = measure();
    const gold = (row, name) => (filter.value(row, name) * row.dataset.price) / 100;
    const items = rows
      .filter((row) => filter.inRange(row) && filter.value(row, "group") !== "none")
      .map((row) => ({
        id: row.dataset.id,
        name: row.dataset.name,
        price: Number(row.dataset.price),
        low: gold(row, "low"),
        bottom: gold(row, "bottom"),
        middle: gold(row, "middle"),
        types: TYPES.map((name) => gold(row, name)),
        point: gold(row, dots() ? $("mode").value : "middle"),
        top: gold(row, "top"),
        high: gold(row, "high"),
        who: filter.value(row, "who"),
        part: filter.value(row, "group") === "part",
        found: filter.found(row),
      }));
    plot.draw(items, $("names").checked, dots());
    $("empty").hidden = items.some((item) => item.found);
  }

  for (const id of ["names", "mode"]) $(id).addEventListener("change", render);
  addEventListener("resize", () => measure() !== size && render());
  if (innerWidth <= 768) $("names").checked = false;
  render();

  const wanted = new URLSearchParams(location.search).get("item");
  if (byId.has(wanted)) {
    $("plot").scrollIntoView({ block: "center" });
    // The scroll event comes later and would close the panel.
    setTimeout(() => plot.pick(wanted), 100);
  }
})();
