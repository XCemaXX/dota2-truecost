(function () {
  const rows = [...document.querySelectorAll("tr.item")];
  const search = document.getElementById("search");

  const toggle = (row) => { row.nextElementSibling.hidden = !row.classList.toggle("open"); };
  document.addEventListener("click", (event) => {
    const row = event.target.closest("tr.item");
    if (row) toggle(row);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && event.target.matches("tr.item")) toggle(event.target);
  });

  search.addEventListener("input", () => {
    const wanted = search.value.trim().toLowerCase();
    for (const row of rows) {
      row.hidden = !row.dataset.name.toLowerCase().includes(wanted);
      row.nextElementSibling.hidden = row.hidden || !row.classList.contains("open");
    }
    const hide = (part, own) => { part.hidden = !part.querySelector(own); };
    for (const body of document.querySelectorAll("table.neutral > tbody")) hide(body, "tr.item:not([hidden])");
    for (const table of document.querySelectorAll("table.neutral")) {
      hide(table, "tbody:not([hidden])");
      table.previousElementSibling.hidden = table.hidden;
    }
    for (const section of document.querySelectorAll("section")) hide(section, "table.neutral:not([hidden])");
    document.getElementById("empty").hidden = rows.some((row) => !row.hidden);
  });
})();
