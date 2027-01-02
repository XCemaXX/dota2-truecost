// Candles on two axes: price of an item across, its value up, both in gold.
function scatter(svg, panel, onPick) {
  const NS = "http://www.w3.org/2000/svg";
  const PAD = { top: 14, right: 14, bottom: 40, left: 52 };
  const REACH = 22; // px from the pointer to a candle
  const SAME = 7; // px: candles this near to the nearest one take turns
  let marks = [];
  let picked = null;

  const add = (parent, tag, attributes, text) => {
    const node = document.createElementNS(NS, tag);
    for (const [name, value] of Object.entries(attributes)) node.setAttribute(name, value);
    if (text !== undefined) node.textContent = text;
    parent.append(node);
    return node;
  };

  function ticks(low, high, count) {
    const rough = (high - low) / count;
    const power = 10 ** Math.floor(Math.log10(rough));
    const step = [1, 2, 2.5, 5, 10].map((n) => n * power).find((n) => n >= rough);
    const found = [];
    for (let t = Math.ceil(low / step) * step; t <= high; t += step) found.push(t);
    return found;
  }

  const overlap = (a, b) => a.x1 < b.x2 && b.x1 < a.x2 && a.y1 < b.y2 && b.y1 < a.y2;

  // items: {id, name, price, low, bottom, middle, top, high, types, point, part, found}; values in gold
  // dots: a dot at `point` in place of the candle
  function draw(items, names, dots) {
    const width = svg.clientWidth;
    const height = svg.clientHeight;
    const phone = width < 600;
    const thick = phone ? 5 : 8;
    svg.replaceChildren();
    marks = [];
    if (!items.length) return;

    // The scale holds every item of the price range, so a filter does not move the rest.
    const prices = items.map((i) => i.price);
    const span = Math.max(...prices) - Math.min(...prices);
    const x0 = Math.min(...prices) - span * 0.04;
    const x1 = Math.max(...prices) + span * 0.04;
    // Every mode has the same scale, so a switch shows how the items move.
    const y0 = Math.min(...items.map((i) => i.bottom)) * 0.8;
    const y1 = Math.max(...items.flatMap((i) => [i.middle, ...i.types])) * 1.1;
    const X = (v) => PAD.left + ((v - x0) / (x1 - x0)) * (width - PAD.left - PAD.right);
    const Y = (v) => height - PAD.bottom - ((v - y0) / (y1 - y0)) * (height - PAD.top - PAD.bottom);
    const inside = (v) => Math.min(Math.max(v, y0), y1);

    const grid = add(svg, "g", { class: "grid" });
    for (const t of ticks(x0, x1, phone ? 4 : 10)) {
      add(grid, "line", { x1: X(t), x2: X(t), y1: PAD.top, y2: height - PAD.bottom });
      add(grid, "text", { x: X(t), y: height - PAD.bottom + 15, "text-anchor": "middle" }, t);
    }
    for (const t of ticks(y0, y1, 8)) {
      add(grid, "line", { x1: PAD.left, x2: width - PAD.right, y1: Y(t), y2: Y(t) });
      add(grid, "text", { x: PAD.left - 6, y: Y(t) + 4, "text-anchor": "end" }, t);
    }
    const middle = (PAD.top + height - PAD.bottom) / 2;
    add(grid, "text", { x: (PAD.left + width) / 2, y: height - 6, "text-anchor": "middle" }, "Price, gold");
    add(grid, "text", { x: 12, y: middle, "text-anchor": "middle", transform: `rotate(-90 12 ${middle})` }, "Value, gold");
    const from = Math.max(x0, y0);
    const to = Math.min(x1, y1);
    if (from < to) add(svg, "line", { class: "same", x1: X(from), y1: Y(from), x2: X(to), y2: Y(to) });

    const taken = [];
    for (const item of [...items].sort((a, b) => a.price - b.price)) {
      const mean = Y(item.point);
      const upper = dots ? mean : Y(inside(item.top));
      const lower = dots ? mean : Y(inside(item.bottom));
      const place = (shift) => {
        const x = X(item.price) + shift * (thick + 2);
        const half = thick / 2 + 1;
        return { x, x1: x - half, x2: x + half, y1: upper - 3, y2: lower + 3 };
      };
      // A shift is a small lie about the price, so it stays within a few pixels.
      const spots = (phone ? [0, 1, -1] : [0, 1, -1, 2, -2]).map(place).filter((s) => s.x1 >= PAD.left);
      const box = spots.find((spot) => !taken.some((other) => overlap(spot, other))) || place(0);
      taken.push(box);

      const kind = (item.part ? " part" : "") + (item.found ? "" : " dim");
      const g = add(svg, "g", { class: "mark" + kind });
      const x = box.x;
      if (dots) {
        add(g, "circle", { class: "box", cx: x, cy: mean, r: thick / 2 + 0.5 });
        marks.push({ item, g, x, box, upper: mean, lower: mean, mean });
        continue;
      }
      const highest = Y(inside(item.high));
      const lowest = Y(inside(item.low));
      if (item.high > item.low) add(g, "line", { class: "wick", x1: x, x2: x, y1: highest, y2: lowest });
      if (item.high > y1) add(g, "path", { class: "beyond", d: `M${x - 4} ${highest + 1}h8l-4 -7z` });
      if (item.low < y0) add(g, "path", { class: "beyond", d: `M${x - 4} ${lowest - 1}h8l-4 7z` });
      if (item.top > item.bottom) {
        add(g, "rect", { class: "box", x: x - thick / 2, y: upper, width: thick, height: Math.max(lower - upper, 1) });
      }
      add(g, "line", { class: "mean", x1: x - thick / 2 - 2, x2: x + thick / 2 + 2, y1: mean, y2: mean });
      marks.push({ item, g, x, box, upper: highest, lower: lowest, mean });
    }

    if (names) {
      const busy = marks.filter((m) => m.item.found).map((m) => m.box); // a name may cover a dim candle
      for (const { item, x, mean } of marks) {
        if (!item.found) continue;
        const long = item.name.length * 5.6;
        const sides = [
          { x: x + thick / 2 + 4, anchor: "start", x1: x + thick / 2 + 3, x2: x + thick / 2 + 5 + long },
          { x: x - thick / 2 - 4, anchor: "end", x1: x - thick / 2 - 5 - long, x2: x - thick / 2 - 3 },
        ];
        for (const side of sides) {
          const box = { x1: side.x1, x2: side.x2, y1: mean - 6, y2: mean + 6 };
          if (box.x1 < PAD.left || box.x2 > width || busy.some((other) => overlap(box, other))) continue;
          busy.push(box);
          add(svg, "text", { class: "name", x: side.x, y: mean + 3.5, "text-anchor": side.anchor }, item.name);
          break;
        }
      }
    }
    if (picked) mark(picked);
  }

  // The nearest candle and those that it may hide, the nearest first.
  function near(event) {
    const box = svg.getBoundingClientRect();
    const px = event.clientX - box.left;
    const py = event.clientY - box.top;
    const found = marks
      .filter((m) => m.item.found)
      .map((m) => {
        const beside = Math.max(m.upper - py, py - m.lower, 0);
        // The mean breaks a tie between candles that stand over each other.
        return [m, Math.hypot(px - m.x, beside) + Math.abs(py - m.mean) * 0.02];
      })
      .filter(([, distance]) => distance < REACH)
      .sort((a, b) => a[1] - b[1]);
    return found.filter(([, distance]) => distance <= found[0][1] + SAME).map(([m]) => m);
  }

  function mark(id) {
    for (const m of marks) {
      m.g.classList.toggle("picked", m.item.id === id);
      if (m.item.id === id) svg.append(m.g);
    }
  }

  function show(m, pinned, others) {
    panel.classList.toggle("pinned", pinned);
    panel.replaceChildren(...onPick(m.item, pinned, others.map((other) => other.item.name)));
    panel.hidden = false;
    panel.scrollTop = 0;
    if (innerWidth <= 768) {
      // CSS puts the panel at the bottom of the screen, the chart goes above it.
      if (pinned) svg.scrollIntoView({ block: "start" });
      return;
    }
    const box = svg.getBoundingClientRect();
    const size = panel.getBoundingClientRect();
    const x = box.left + m.x;
    const left = x + 16 + size.width < innerWidth ? x + 16 : x - 16 - size.width;
    const top = Math.min(box.top + m.mean - 20, innerHeight - size.height - 10);
    panel.style.left = Math.max(left, 10) + "px";
    panel.style.top = Math.max(top, 10) + "px";
  }

  function hide() {
    picked = null;
    panel.hidden = true;
    panel.classList.remove("pinned");
    mark(null);
  }

  function pick(id, others = []) {
    const m = marks.find((one) => one.item.id === id);
    if (!m) return false;
    picked = id;
    mark(id);
    show(m, true, others);
    return true;
  }

  svg.addEventListener("pointermove", (event) => {
    if (picked || event.pointerType !== "mouse") return;
    const [m, ...others] = near(event);
    svg.style.cursor = m ? "pointer" : "";
    mark(m && m.item.id);
    if (m) show(m, false, others);
    else panel.hidden = true;
  });
  svg.addEventListener("pointerleave", () => picked || hide());
  svg.addEventListener("click", (event) => {
    event.stopPropagation();
    const here = near(event);
    const next = here.findIndex((m) => m.item.id === picked) + 1; // 0 when another place is picked
    if (next < here.length) pick(here[next].item.id, here.slice(next + 1));
    else hide();
  });
  panel.addEventListener("click", (event) => {
    event.stopPropagation();
    if (event.target.closest(".close")) hide();
  });
  document.addEventListener("click", () => picked && hide());
  document.addEventListener("keydown", (event) => event.key === "Escape" && hide());
  // A pinned panel belongs to a place on the page, so it goes away with it.
  function follow() {
    if (!picked || panel.matches(":hover")) return;
    const box = svg.getBoundingClientRect();
    if (innerWidth > 768 || box.bottom < 0 || box.top > innerHeight) hide();
  }
  addEventListener("scroll", follow, { passive: true });

  return { draw, pick, hide };
}
