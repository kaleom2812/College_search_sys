const API_BASE = "http://localhost:8000/api";

/* ----------------------------------
   LOAD COMPARISON DATA
---------------------------------- */
function loadComparison() {
  const params = new URLSearchParams(window.location.search);
  const ids = params.get("ids");

  if (!ids) {
    document.getElementById("comparisonSummary").innerText =
      "No colleges selected for comparison.";
    return;
  }

  const idList = ids.split(",");

  Promise.all(
    idList.map(id =>
      fetch(`${API_BASE}/colleges/${id}/`).then(res => res.json())
    )
  )
    .then(colleges => {
      renderSummary(colleges);
      renderTable(colleges);
    })
    .catch(err => {
      console.error("Comparison error:", err);
      document.getElementById("comparisonSummary").innerText =
        "Failed to load comparison data.";
    });
}

/* ----------------------------------
   SUMMARY TEXT
---------------------------------- */
function renderSummary(colleges) {
  const summary = document.getElementById("comparisonSummary");

  const types = [...new Set(colleges.map(c => c.institution_type))];
  const states = [...new Set(colleges.map(c => c.state))];

  summary.innerHTML = `
    <strong>${colleges.length}</strong> colleges compared —
    Institution Types: <strong>${types.join(", ")}</strong>,
    States: <strong>${states.join(", ")}</strong>
  `;
}

/* ----------------------------------
   COMPARISON TABLE
---------------------------------- */
function renderTable(colleges) {
  const table = document.getElementById("compareTable");
  table.innerHTML = "";

  const headers = [
    "Parameter",
    ...colleges.map(c => c.name)
  ];

  const rows = [
    {
      label: "Location",
      values: colleges.map(c => `${c.district}, ${c.state}`)
    },
    {
      label: "Institution Type",
      values: colleges.map(c => c.institution_type)
    },
    {
      label: "AICTE ID",
      values: colleges.map(c => c.aicte_id || "N/A")
    },
    {
      label: "University",
      values: colleges.map(c => c.university || "N/A")
    },
    {
      label: "Women Only",
      values: colleges.map(c => c.is_women ? "Yes" : "No")
    },
    {
      label: "Minority",
      values: colleges.map(c => c.is_minority ? "Yes" : "No")
    },
    {
      label: "Total Courses",
      values: colleges.map(c => c.courses ? c.courses.length : 0)
    }
  ];

  // HEADER
  let thead = "<tr>";
  headers.forEach(h => {
    thead += `<th>${h}</th>`;
  });
  thead += "</tr>";
  table.innerHTML += thead;

  // BODY
  rows.forEach(row => {
    let tr = `<tr><th>${row.label}</th>`;
    row.values.forEach(v => {
      tr += `<td>${v}</td>`;
    });
    tr += "</tr>";
    table.innerHTML += tr;
  });
}

/* ----------------------------------
   AUTO LOAD
---------------------------------- */
loadComparison();
