const API_BASE = "http://localhost:8000/api";

/* ----------------------------------
   OPEN COLLEGE DETAIL
---------------------------------- */
function openCollegeDetail(collegeId) {
  window.location.href = `college.html?id=${collegeId}`;
}

/* ----------------------------------
   LOAD COLLEGES (LIST PAGE)
---------------------------------- */
function loadColleges() {
  const params = new URLSearchParams();

  const collegeName = document.getElementById("college_name").value.trim();
  const institutionType = document.getElementById("institution_type").value;
  const level = document.getElementById("course_level").value;
  const programme = document.getElementById("programme").value;
  const state = document.getElementById("state").value.trim();
  const district = document.getElementById("district").value.trim();
  const courseKeyword = document.getElementById("course_keyword").value.trim();

  if (collegeName) params.append("college_name", collegeName);
  if (institutionType) params.append("institution_type", institutionType);
  if (level) params.append("level", level);
  if (programme) params.append("programme", programme);
  if (state) params.append("state", state);
  if (district) params.append("district", district);
  if (courseKeyword) params.append("course", courseKeyword);

  const url = `${API_BASE}/colleges/?${params.toString()}`;

  const loading = document.getElementById("loadingIndicator");
  const list = document.getElementById("collegeList");

  loading.style.display = "block";
  list.innerHTML = "";

  fetch(url)
    .then(res => res.json())
    .then(data => {
      loading.style.display = "none";

      if (!data || data.length === 0) {
        list.innerHTML = `
          <div class="col-12 text-center py-5 text-muted">
            <i class="bi bi-search fs-1 mb-3"></i>
            <p>No colleges found matching your criteria</p>
          </div>
        `;
        updateCompareBar();
        return;
      }

      data.forEach(college => {
        const col = document.createElement("div");
        col.className = "col-md-6 col-lg-4";

        col.innerHTML = `
          <div class="card college-card h-100 p-3">

            <div class="d-flex justify-content-between align-items-start mb-1">
              <h5 class="mb-0">${college.name}</h5>
              <span class="badge bg-success-subtle text-success">
                ${college.institution_type}
              </span>
            </div>

            <div class="text-muted small mb-2">
              <i class="bi bi-geo-alt"></i>
              ${college.district}, ${college.state}
            </div>

            <div class="mb-3">
              <span class="badge badge-soft me-1">
                ${college.programme || "Multiple Programmes"}
              </span>
              <span class="badge badge-soft">
                ${college.level || "Multiple Levels"}
              </span>
            </div>

            <div class="mt-auto d-flex justify-content-between align-items-center">
              <div>
                <input
                  type="checkbox"
                  class="form-check-input compare-checkbox"
                  value="${college.id}"
                />
                <small class="ms-1">Compare</small>
              </div>

              <button class="btn btn-sm btn-outline-primary view-btn">
                View Details
              </button>
            </div>

          </div>
        `;

        // View details click
        col.querySelector(".view-btn").onclick = () =>
          openCollegeDetail(college.id);

        // Checkbox handling
        col.querySelector(".compare-checkbox").onclick = (e) => {
          e.stopPropagation();
          updateCompareBar();
        };

        list.appendChild(col);
      });

      updateCompareBar();
    })
    .catch(err => {
      console.error("List fetch error:", err);
      loading.style.display = "none";
    });
}

/* ----------------------------------
   STICKY COMPARE BAR
---------------------------------- */
function updateCompareBar() {
  const checked = document.querySelectorAll(".compare-checkbox:checked");
  const bar = document.getElementById("compareBar");
  const count = document.getElementById("compareCount");

  if (!bar || !count) return;

  if (checked.length > 0) {
    bar.style.display = "flex";
    count.innerText = `${checked.length} College${checked.length > 1 ? "s" : ""} Selected`;
  } else {
    bar.style.display = "none";
  }
}

/* ----------------------------------
   COMPARE COLLEGES
---------------------------------- */
function compareColleges() {
  const selected = Array.from(
    document.querySelectorAll(".compare-checkbox:checked")
  ).map(cb => cb.value);

  if (selected.length < 2) {
    alert("Select at least 2 colleges to compare");
    return;
  }

  window.location.href = `compare.html?ids=${selected.join(",")}`;
}

/* ----------------------------------
   LOAD COLLEGE DETAILS (DETAIL PAGE)
---------------------------------- */
function loadCollegeDetails() {
  const params = new URLSearchParams(window.location.search);
  const id = params.get("id");

  if (!id) return;

  fetch(`${API_BASE}/colleges/${id}/`)
    .then(res => res.json())
    .then(college => {

      document.getElementById("collegeName").innerText = college.name;
      document.getElementById("collegeMeta").innerText =
        `${college.district}, ${college.state}`;

      document.getElementById("collegeAicte").innerText =
        college.aicte_id || "N/A";

      document.getElementById("collegeAddress").innerText =
        college.address || "Not available";

      document.getElementById("collegeUniversity").innerText =
        college.university || "Not available";

      document.getElementById("collegeType").innerText =
        college.institution_type;

      document.getElementById("collegeWomen").innerText =
        college.is_women ? "Yes" : "No";

      document.getElementById("collegeMinority").innerText =
        college.is_minority ? "Yes" : "No";

      const table = document.getElementById("courseTable");
      table.innerHTML = "";

      if (!college.courses || college.courses.length === 0) {
        table.innerHTML = `
          <tr>
            <td colspan="7" class="text-center">No courses available</td>
          </tr>
        `;
        return;
      }

      college.courses.forEach(c => {
        table.innerHTML += `
          <tr>
            <td>${c.course.name}</td>
            <td>${c.course.programme}</td>
            <td>${c.course.level}</td>
            <td>${c.course_type || "N/A"}</td>
            <td>${c.intake}</td>
            <td>${c.enrolment}</td>
            <td>${c.placement || "N/A"}</td>
          </tr>
        `;
      });
    })
    .catch(err => console.error("Detail fetch error:", err));
}

/* ----------------------------------
   AUTO LOAD DETAIL PAGE
---------------------------------- */
loadCollegeDetails();
