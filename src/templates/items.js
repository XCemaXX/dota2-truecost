(function () {
  const table = document.getElementById("items");
  const rows = [...table.querySelectorAll("tr.item")];
  const heads = [...table.querySelectorAll("th[data-sort]")];
  // The details of an item follow its row wherever it goes.
  const more = new Map(rows.map((row) => [row, row.nextElementSibling]));
  const filter = filters(rows, render);
  let sort = { key: "middle", down: true };

  function number(row, key) {
    const price = Number(row.dataset.price);
    const stats = filter.view() === "stats";
    const percent = (name) => Number(filter.value(row, name));
    if (key === "price") return price;
    if (key === "value") return percent("middle") * price;
    if (key === "difference") return (percent("middle") - 100) * price;
    if (key === "stats") return Number(stats ? row.dataset.left : row.getAttribute("data-stats-middle"));
    return percent(key);
  }

  function render() {
    const { key, down } = sort;
    table.className = "view-" + filter.view();
    const byName = (a, b) => a.dataset.name.localeCompare(b.dataset.name);
    const byKey = (a, b) => (key === "name" ? byName(a, b) : number(a, key) - number(b, key));
    const ranked = (a, b) => (down ? byKey(b, a) : byKey(a, b)) || byName(a, b);

    let total = 0;
    for (const body of table.tBodies) {
      const members = rows.filter((row) => filter.value(row, "group") === body.id);
      // Only the ranking can be sorted, the other lists stay in the order of names.
      members.sort(body.id === "ranked" ? ranked : byName);
      let shown = 0;
      for (const row of members) {
        row.hidden = !(filter.inRange(row) && filter.found(row));
        more.get(row).hidden = row.hidden || !row.classList.contains("open");
        shown += !row.hidden;
      }
      body.append(...members.flatMap((row) => [row, more.get(row)]));
      body.hidden = shown === 0;
      total += shown;
    }
    document.getElementById("empty").hidden = total > 0;
    for (const head of heads) {
      head.classList.toggle("sorted-desc", head.dataset.sort === key && down);
      head.classList.toggle("sorted-asc", head.dataset.sort === key && !down);
    }
  }

  function toggle(row) {
    more.get(row).hidden = !row.classList.toggle("open");
  }

  table.addEventListener("click", (event) => {
    const head = event.target.closest("th[data-sort]");
    const row = event.target.closest("tr.item");
    if (head) {
      const key = head.dataset.sort;
      sort = { key, down: key === sort.key ? !sort.down : key !== "name" };
      render();
    } else if (row && !event.target.closest("a")) toggle(row);
  });
  table.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && event.target.matches("tr.item")) toggle(event.target);
  });
  render();

  const wanted = new URLSearchParams(location.search).get("item");
  const row = rows.find((one) => one.dataset.id === wanted);
  if (row) {
    toggle(row);
    row.classList.add("wanted");
    row.scrollIntoView({ block: "start" });
  }
})();
