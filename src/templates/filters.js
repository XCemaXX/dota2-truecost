// Filters above the chart and the table. rows: elements with the data-* of an item.
function filters(rows, render) {
  const $ = (id) => document.getElementById(id);
  const view = () => $("view").value;
  const value = (row, name) => row.getAttribute(`data-${view()}-${name}`);
  const inRange = (row) => {
    const [least, most] = $("price").value.split("-").map(Number);
    return row.dataset.price > least && row.dataset.price <= most;
  };
  const found = (row) => row.dataset.name.toLowerCase().includes($("search").value.trim().toLowerCase());

  for (const id of ["view", "price"]) $(id).addEventListener("change", render);
  $("search").addEventListener("input", render);
  return { view, value, inRange, found };
}
