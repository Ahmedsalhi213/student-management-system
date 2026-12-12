/* ==========================================================================
   Student Management System — dashboard behaviour
   Vanilla JavaScript, no dependency. Talks to the Flask JSON API.
   ========================================================================== */

const state = {
  students: [],
  courses: [],
  stats: null,
  view: "dashboard",
  search: "",
  editing: null,
  activeStudent: null,
};

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => Array.from(root.querySelectorAll(selector));

const ICONS = {
  users:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
  book:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
  chart:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="m7 15 3-4 3 3 4-6"/></svg>',
  award:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 8 5-2.5 5 2.5-1.5-8"/></svg>',
  check:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
  alert:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>',
  eye:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.5-6.5 10-6.5S22 12 22 12s-3.5 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="2.6"/></svg>',
  edit:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>',
  empty:
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 8v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h8"/><path d="M9 13h6M9 17h4"/></svg>',
};

const TONES = ["", "tone-1", "tone-2", "tone-3", "tone-4"];

/* ------------------------------------------------------------------ helpers */
function escapeHtml(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

function initials(name) {
  return String(name || "?")
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((word) => word[0].toUpperCase())
    .join("");
}

function toneFor(value) {
  const sum = String(value || "")
    .split("")
    .reduce((total, char) => total + char.charCodeAt(0), 0);
  return TONES[sum % TONES.length];
}

function formatScore(value) {
  const number = Number(value);
  return Number.isFinite(number) ? number.toFixed(2) : "—";
}

function displayId(value) {
  return String(value || "") || "—";
}

async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  let payload = null;
  try {
    payload = await response.json();
  } catch (error) {
    payload = null;
  }
  if (!response.ok) {
    const message = payload && payload.error ? payload.error : `Request failed (${response.status})`;
    throw new Error(message);
  }
  return payload;
}

/* -------------------------------------------------------------------- toasts */
function toast(title, message = "", type = "success") {
  const host = $("#toasts");
  if (!host) return;
  const element = document.createElement("div");
  element.className = `toast ${type}`;
  element.innerHTML = `
    <div class="toast-icon">${type === "success" ? ICONS.check : ICONS.alert}</div>
    <div><strong>${escapeHtml(title)}</strong>${message ? `<span>${escapeHtml(message)}</span>` : ""}</div>`;
  host.appendChild(element);
  setTimeout(() => {
    element.classList.add("leaving");
    setTimeout(() => element.remove(), 260);
  }, 4200);
}

/* ------------------------------------------------------------------- loading */
function skeletonRows(columns, rows = 3) {
  return `<div class="table-wrap"><table class="data"><tbody>${Array.from(
    { length: rows },
    () =>
      `<tr>${Array.from(
        { length: columns },
        () => '<td><div class="skeleton" style="height:14px"></div></td>'
      ).join("")}</tr>`
  ).join("")}</tbody></table></div>`;
}

function emptyState(title, hint) {
  return `<div class="empty">${ICONS.empty}<strong>${escapeHtml(title)}</strong><span>${escapeHtml(
    hint || ""
  )}</span></div>`;
}

/* ----------------------------------------------------------------- navigation */
function setView(view, options = {}) {
  const titles = {
    dashboard: ["Dashboard", "A clear view of the department activity."],
    students: ["Students", "Every student enrolled in the department."],
    courses: ["Courses", "The courses opened for the 2026/2027 academic year."],
    grades: ["Grades", "Record a mark and review any transcript."],
  };
  state.view = view;
  $$(".view").forEach((section) => section.classList.toggle("active", section.id === `view-${view}`));
  $$(".nav-item").forEach((item) => item.classList.toggle("active", item.dataset.view === view));
  const [title, subtitle] = titles[view] || titles.dashboard;
  $("#pageTitle").textContent = title;
  $("#pageSubtitle").textContent = subtitle;
  if (!options.silent) {
    history.replaceState(null, "", `#${view}`);
  }
  document.body.classList.remove("nav-open");
  window.scrollTo({ top: 0, behavior: "smooth" });

  if (view === "students") renderStudents();
  if (view === "courses") renderCourses();
  if (view === "grades") renderGradesView();
}

/* ------------------------------------------------------------------ dashboard */
function renderGreeting() {
  const now = new Date();
  const hour = now.getHours();
  const greeting = hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening";
  $("#greeting").textContent = `${greeting}, Ahmed`;
  $("#todayLabel").textContent = now.toLocaleDateString("en-GB", {
    weekday: "long",
    day: "numeric",
    month: "long",
    year: "numeric",
  });
}

function kpiCard(icon, tone, label, value, note, noteClass = "") {
  return `
    <article class="kpi" style="--kpi-color:${tone.color};--kpi-soft:${tone.soft}">
      <div class="kpi-icon">${icon}</div>
      <div class="kpi-body">
        <span>${escapeHtml(label)}</span>
        <strong>${escapeHtml(value)}</strong>
        <em class="${noteClass}">${escapeHtml(note)}</em>
      </div>
    </article>`;
}

function renderDashboard() {
  const stats = state.stats;
  if (!stats) return;

  const graded = state.students.filter((student) => Number(student.marks) > 0);
  const admitted = stats.admitted || 0;
  const rate = graded.length ? Math.round((admitted / graded.length) * 100) : 0;

  $("#heroAverage").innerHTML = `${formatScore(stats.average)}<small>/20</small>`;
  $("#heroAdmitted").textContent = `${admitted} of ${graded.length} graded students admitted`;

  $("#kpiGrid").innerHTML = [
    kpiCard(
      ICONS.users,
      { color: "#2f6fed", soft: "#e8f0ff" },
      "Students",
      stats.students,
      `${stats.programs.length} programs · 2026/2027`
    ),
    kpiCard(
      ICONS.book,
      { color: "#0f9b8e", soft: "#e4f6f3" },
      "Courses",
      stats.courses,
      `${stats.marks} marks recorded`
    ),
    kpiCard(
      ICONS.chart,
      { color: "#7a5af8", soft: "#efebff" },
      "General average",
      `${formatScore(stats.average)}`,
      "out of 20 · all students",
      "up"
    ),
    kpiCard(
      ICONS.award,
      { color: "#d58a13", soft: "#fdf3e1" },
      "Admission rate",
      `${rate}%`,
      `${admitted} admitted · threshold 10/20`
    ),
  ].join("");

  const courses = stats.course_performance || [];
  $("#courseChip").textContent = `${courses.length} course${courses.length === 1 ? "" : "s"}`;
  $("#coursePerf").innerHTML = courses.length
    ? courses
        .map((course) => {
          const width = Math.max(0, Math.min(100, (course.average / 20) * 100));
          const tone = course.average < 10 ? "is-low" : course.average >= 14 ? "is-good" : "";
          return `
            <div class="bar-row">
              <div class="bar-label" title="${escapeHtml(course.title)}">
                ${escapeHtml(course.title)}<span class="bar-code">${escapeHtml(course.code)}</span>
              </div>
              <div class="bar-value">${course.marks ? formatScore(course.average) : "—"}</div>
              <div class="bar-track"><div class="bar-fill ${tone}" style="width:${width}%"></div></div>
            </div>`;
        })
        .join("")
    : emptyState("No course yet", "Create a course to see its performance.");

  const donut = $("#donut");
  donut.style.setProperty("--p", String(rate));
  $("#donutValue").textContent = `${rate}%`;
  $("#admissionLegend").innerHTML = `
    <div class="legend-item"><span class="legend-dot" style="background:#0f9b8e"></span>Admitted<strong>${admitted}</strong></div>
    <div class="legend-item"><span class="legend-dot" style="background:#d64562"></span>Not admitted<strong>${Math.max(graded.length - admitted, 0)}</strong></div>
    <div class="legend-item"><span class="legend-dot" style="background:#e3e8f1"></span>No mark yet<strong>${Math.max(stats.students - graded.length, 0)}</strong></div>`;

  $("#topStudents").innerHTML = stats.top_students.length
    ? stats.top_students
        .map(
          (student, index) => `
          <div class="top-row">
            <span class="rank">${index + 1}</span>
            <div class="person-text">
              <strong>${escapeHtml(student.full_name)}</strong>
              <span>${escapeHtml(student.program)}</span>
            </div>
            <span class="top-avg">${formatScore(student.average)}</span>
          </div>`
        )
        .join("")
    : "";

  $("#recentStudents").innerHTML = stats.recent_students.length
    ? `<div class="table-wrap"><table class="data">
        <thead><tr><th>Student</th><th>Id</th><th>Program</th><th>Year</th><th>Marks</th><th>Average</th><th></th></tr></thead>
        <tbody>${stats.recent_students
          .map(
            (student) => `
            <tr>
              <td>
                <div class="person">
                  <div class="person-avatar ${toneFor(student.full_name)}">${initials(student.full_name)}</div>
                  <div class="person-text">
                    <strong>${escapeHtml(student.full_name)}</strong>
                    <span>${escapeHtml(student.email)}</span>
                  </div>
                </div>
              </td>
              <td><span class="mono">${escapeHtml(displayId(student.student_id))}</span></td>
              <td>${escapeHtml(student.program)}</td>
              <td>${escapeHtml(student.academic_year)}<sup>th</sup></td>
              <td>${escapeHtml(student.marks)}</td>
              <td class="num">${student.marks ? formatScore(student.average) : "—"}</td>
              <td>
                <div class="row-actions">
                  <button class="icon-btn" data-report="${escapeHtml(student.student_id)}" title="Open transcript">${ICONS.eye}</button>
                </div>
              </td>
            </tr>`
          )
          .join("")}</tbody></table></div>`
    : emptyState("No student yet", "Add your first student to get started.");
}

/* ------------------------------------------------------------------- students */
function studentRow(student) {
  const admitted = Number(student.marks) > 0 && student.average >= 10;
  return `
    <tr>
      <td>
        <div class="person">
          <div class="person-avatar ${toneFor(student.full_name)}">${initials(student.full_name)}</div>
          <div class="person-text">
            <strong>${escapeHtml(student.full_name)}</strong>
            <span>${escapeHtml(student.email)}</span>
          </div>
        </div>
      </td>
      <td><span class="mono">${escapeHtml(displayId(student.student_id))}</span></td>
      <td>${escapeHtml(student.program)}</td>
      <td>${escapeHtml(student.academic_year)}<sup>th</sup></td>
      <td>${escapeHtml(student.marks)}</td>
      <td class="num">${student.marks ? formatScore(student.average) : "—"}</td>
      <td>
        <span class="chip ${student.marks ? (admitted ? "chip-pass" : "chip-fail") : "chip-soft"}">
          ${student.marks ? (admitted ? "Admitted" : "Not admitted") : "No mark"}
        </span>
      </td>
      <td>
        <div class="row-actions">
          <button class="icon-btn" data-report="${escapeHtml(student.student_id)}" title="Transcript">${ICONS.eye}</button>
          <button class="icon-btn" data-edit="${escapeHtml(student.student_id)}" title="Edit">${ICONS.edit}</button>
        </div>
      </td>
    </tr>`;
}

function renderStudents() {
  const host = $("#studentsTable");
  const list = state.students;
  $("#studentsCount").textContent = list.length;
  host.innerHTML = list.length
    ? `<div class="table-wrap"><table class="data">
        <thead><tr><th>Student</th><th>Id</th><th>Program</th><th>Year</th><th>Marks</th><th>Average</th><th>Status</th><th></th></tr></thead>
        <tbody>${list.map(studentRow).join("")}</tbody></table></div>`
    : emptyState(
        state.search ? "No matching student" : "No student yet",
        state.search ? `Nothing matches “${state.search}”.` : "Use “Add student” to create the first record."
      );
}

/* -------------------------------------------------------------------- courses */
function renderCourses() {
  const host = $("#coursesGrid");
  host.innerHTML = state.courses.length
    ? state.courses
        .map((course) => {
          const width = Math.max(0, Math.min(100, ((course.average || 0) / 20) * 100));
          return `
            <article class="course-card fade-in">
              <div class="course-top">
                <span class="course-code">${escapeHtml(course.code)}</span>
                <span class="chip chip-soft">${escapeHtml(course.credits)} credits</span>
              </div>
              <h3>${escapeHtml(course.title)}</h3>
              <p class="teacher">${escapeHtml(course.teacher || "Teacher not assigned")}</p>
              <div class="course-stats">
                <div class="course-stat"><strong>${escapeHtml(course.students)}</strong><span>Students</span></div>
                <div class="course-stat"><strong>${escapeHtml(course.marks)}</strong><span>Marks</span></div>
                <div class="course-stat"><strong>${course.marks ? formatScore(course.average) : "—"}</strong><span>Average</span></div>
              </div>
              <div class="course-meter">
                <div class="bar-track"><div class="bar-fill ${course.average < 10 ? "is-low" : ""}" style="width:${width}%"></div></div>
              </div>
            </article>`;
        })
        .join("")
    : emptyState("No course yet", "Create the first course of the semester.");
}

/* --------------------------------------------------------------------- grades */
function renderGradesView() {
  const studentSelect = $("#gradeStudent");
  const courseSelect = $("#gradeCourse");
  const previousStudent = studentSelect.value;
  const previousCourse = courseSelect.value;

  studentSelect.innerHTML = state.students
    .map(
      (student) =>
        `<option value="${escapeHtml(student.student_id)}">${escapeHtml(student.full_name)} · ${escapeHtml(
          displayId(student.student_id)
        )}</option>`
    )
    .join("");
  courseSelect.innerHTML = state.courses
    .map((course) => `<option value="${escapeHtml(course.code)}">${escapeHtml(course.code)} — ${escapeHtml(course.title)}</option>`)
    .join("");

  if (state.students.some((student) => student.student_id === previousStudent)) studentSelect.value = previousStudent;
  if (state.courses.some((course) => course.code === previousCourse)) courseSelect.value = previousCourse;

  $("#transcriptChip").textContent = `${state.students.length} students`;
  $("#transcriptList").innerHTML = state.students.length
    ? state.students
        .map(
          (student) => `
          <button class="transcript-item" data-report="${escapeHtml(student.student_id)}">
            <div class="person-avatar ${toneFor(student.full_name)}">${initials(student.full_name)}</div>
            <div class="person-text">
              <strong>${escapeHtml(student.full_name)}</strong>
              <span>${escapeHtml(displayId(student.student_id))} · ${escapeHtml(student.program)}</span>
            </div>
            <span class="avg">${student.marks ? formatScore(student.average) : "—"}<small>/20</small></span>
          </button>`
        )
        .join("")
    : emptyState("No student yet", "Add a student before recording marks.");
}

/* ------------------------------------------------------------------ transcript */
async function openTranscript(studentId) {
  const drawer = $("#transcriptDrawer");
  $("#drawerName").textContent = "Loading…";
  $("#drawerMeta").textContent = "";
  $("#drawerBody").innerHTML = '<div class="skeleton" style="height:90px;margin-bottom:14px"></div><div class="skeleton" style="height:180px"></div>';
  drawer.classList.add("open");
  drawer.setAttribute("aria-hidden", "false");
  $("#overlay").hidden = false;
  document.body.style.overflow = "hidden";

  try {
    const report = await api(`/api/students/${encodeURIComponent(studentId)}/report`);
    state.activeStudent = report;
    const student = report.student;
    $("#drawerName").textContent = student.full_name;
    $("#drawerMeta").textContent = `${displayId(student.student_id)} · ${student.program} · ${student.academic_year}th year`;

    const rows = report.rows || [];
    $("#drawerBody").innerHTML = `
      <div class="transcript-summary">
        <div class="summary-box">
          <span>General average</span>
          <strong>${formatScore(report.average)}<small>/20</small></strong>
        </div>
        <div class="summary-box ${report.admitted ? "accent" : "danger"}">
          <span>Decision</span>
          <strong>${report.admitted ? "Admitted" : "Not admitted"}</strong>
        </div>
      </div>
      ${
        rows.length
          ? `<table class="transcript-table">
              <thead><tr><th>Course</th><th>Code</th><th>Marks</th><th>Average</th></tr></thead>
              <tbody>${rows
                .map((row) => {
                  const scores = (student.grades[row.course_code] || []).map(formatScore).join(", ");
                  return `<tr>
                    <td>${escapeHtml(row.course_title)}</td>
                    <td><span class="mono">${escapeHtml(row.course_code)}</span></td>
                    <td>${escapeHtml(scores)}</td>
                    <td>${formatScore(row.average)}</td>
                  </tr>`;
                })
                .join("")}</tbody>
            </table>`
          : emptyState("No mark recorded", "Record a mark from the Grades page.")
      }
      <p style="margin-top:18px;font-size:11px;color:#75809a">
        Decision computed with the admission threshold of 10/20, shared with the domain model.
      </p>`;
  } catch (error) {
    $("#drawerName").textContent = "Transcript";
    $("#drawerBody").innerHTML = emptyState("Transcript unavailable", error.message);
  }
}

function closeTranscript() {
  $("#transcriptDrawer").classList.remove("open");
  $("#transcriptDrawer").setAttribute("aria-hidden", "true");
  $("#overlay").hidden = true;
  document.body.style.overflow = "";
}

/* ---------------------------------------------------------------------- modal */
function openStudentModal(student = null) {
  state.editing = student ? student.student_id : null;
  const form = $("#studentForm");
  form.reset();
  $("#studentModalEyebrow").textContent = student ? "Edit record" : "New record";
  $("#studentModalTitle").textContent = student ? "Edit student" : "Add a student";
  $("#studentSubmit").textContent = student ? "Save changes" : "Create student";
  $("#studentIdInput").disabled = Boolean(student);

  if (student) {
    $("#studentIdInput").value = student.student_id;
    $("#studentFirstInput").value = student.first_name;
    $("#studentLastInput").value = student.last_name;
    $("#studentEmailInput").value = student.email;
    $("#studentProgramInput").value = student.program;
    $("#studentYearInput").value = String(student.academic_year);
  } else {
    const numbers = state.students
      .map((item) => Number(String(item.student_id).replace(/\D/g, "")))
      .filter((number) => Number.isFinite(number));
    const next = numbers.length ? Math.max(...numbers) + 1 : 1;
    $("#studentIdInput").value = `S${String(next).padStart(3, "0")}`;
  }

  $("#studentModal").hidden = false;
  setTimeout(() => $("#studentFirstInput").focus(), 60);
}

function closeModal(id) {
  const modal = document.getElementById(id);
  if (modal) modal.hidden = true;
  state.editing = null;
}

function openCourseModal() {
  $("#courseForm").reset();
  $("#courseModal").hidden = false;
  setTimeout(() => $("#courseForm").querySelector("input")?.focus(), 60);
}

/* --------------------------------------------------------------------- events */
async function loadData() {
  const [students, courses, stats] = await Promise.all([
    api("/api/students"),
    api("/api/courses"),
    api("/api/stats"),
  ]);
  state.students = students;
  state.courses = courses;
  state.stats = stats;
  $("#navStudentCount").textContent = students.length;
  $("#navCourseCount").textContent = courses.length;
  renderDashboard();
  if (state.view === "students") renderStudents();
  if (state.view === "courses") renderCourses();
  if (state.view === "grades") renderGradesView();
}

function bindEvents() {
  $$(".nav-item").forEach((item) =>
    item.addEventListener("click", () => setView(item.dataset.view))
  );

  $("#menuBtn")?.addEventListener("click", () => document.body.classList.toggle("nav-open"));

  document.addEventListener("click", (event) => {
    if (!document.body.classList.contains("nav-open")) return;
    const sidebar = $("#sidebar");
    if (sidebar && !sidebar.contains(event.target) && event.target.id !== "menuBtn") {
      document.body.classList.remove("nav-open");
    }
  });

  $("#addStudentBtn")?.addEventListener("click", () => openStudentModal());
  $("#addCourseBtn")?.addEventListener("click", openCourseModal);
  $("#quickGradeBtn")?.addEventListener("click", () => setView("grades"));
  $$("[data-open='student']").forEach((button) =>
    button.addEventListener("click", () => openStudentModal())
  );
  $$("[data-open='course']").forEach((button) =>
    button.addEventListener("click", openCourseModal)
  );

  $$("[data-close]").forEach((button) =>
    button.addEventListener("click", () => closeModal(button.dataset.close))
  );

  $("#closeDrawer")?.addEventListener("click", closeTranscript);
  $("#overlay")?.addEventListener("click", () => {
    closeTranscript();
    document.body.classList.remove("nav-open");
  });

  window.addEventListener("hashchange", () => {
    const view = (location.hash || "#dashboard").replace("#", "");
    if (["dashboard", "students", "courses", "grades"].includes(view) && view !== state.view) {
      setView(view, { silent: true });
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      closeTranscript();
      closeModal("studentModal");
      closeModal("courseModal");
      document.body.classList.remove("nav-open");
    }
    if (event.key === "/" && document.activeElement?.tagName !== "INPUT" && document.activeElement?.tagName !== "SELECT") {
      event.preventDefault();
      const target = state.view === "students" ? $("#studentSearch") : $("#globalSearch");
      (target && !target.offsetParent ? $("#globalSearch") : target)?.focus();
    }
  });

  document.addEventListener("click", (event) => {
    const report = event.target.closest("[data-report]");
    if (report) {
      openTranscript(report.dataset.report);
      return;
    }
    const edit = event.target.closest("[data-edit]");
    if (edit) {
      const student = state.students.find((item) => item.student_id === edit.dataset.edit);
      if (student) openStudentModal(student);
    }
  });

  // search (students page)
  let timer = null;
  $("#studentSearch")?.addEventListener("input", (event) => {
    clearTimeout(timer);
    const term = event.target.value.trim();
    timer = setTimeout(async () => {
      state.search = term;
      try {
        state.students = await api(`/api/students${term ? `?q=${encodeURIComponent(term)}` : ""}`);
        renderStudents();
      } catch (error) {
        toast("Search failed", error.message, "error");
      }
    }, 220);
  });

  // global search jumps to students
  $("#globalSearch")?.addEventListener("input", (event) => {
    const term = event.target.value;
    setView("students", { silent: true });
    const search = $("#studentSearch");
    if (search) {
      search.value = term;
      search.dispatchEvent(new Event("input"));
    }
  });

  $("#studentForm")?.addEventListener("submit", async (event) => {
    event.preventDefault();
    const form = event.target;
    const payload = {
      first_name: form.first_name.value.trim(),
      last_name: form.last_name.value.trim(),
      email: form.email.value.trim(),
      program: form.program.value,
      academic_year: Number(form.academic_year.value),
    };
    const submit = $("#studentSubmit");
    submit.disabled = true;
    try {
      if (state.editing) {
        await api(`/api/students/${encodeURIComponent(state.editing)}`, {
          method: "PATCH",
          body: JSON.stringify(payload),
        });
        toast("Student updated", `${payload.first_name} ${payload.last_name} is up to date.`);
      } else {
        payload.student_id = form.student_id.value.trim();
        await api("/api/students", { method: "POST", body: JSON.stringify(payload) });
        toast("Student created", `${payload.first_name} ${payload.last_name} has been enrolled.`);
      }
      closeModal("studentModal");
      await loadData();
    } catch (error) {
      toast("Could not save", error.message, "error");
    } finally {
      submit.disabled = false;
    }
  });

  $("#courseForm")?.addEventListener("submit", async (event) => {
    event.preventDefault();
    const form = event.target;
    const payload = {
      code: form.code.value.trim().toUpperCase(),
      title: form.title.value.trim(),
      credits: Number(form.credits.value),
      teacher: form.teacher.value.trim(),
    };
    try {
      await api("/api/courses", { method: "POST", body: JSON.stringify(payload) });
      toast("Course created", `${payload.code} — ${payload.title}`);
      closeModal("courseModal");
      await loadData();
    } catch (error) {
      toast("Could not create the course", error.message, "error");
    }
  });

  $("#gradeForm")?.addEventListener("submit", async (event) => {
    event.preventDefault();
    const form = event.target;
    const payload = {
      student_id: form.student_id.value,
      course_code: form.course_code.value,
      score: Number(form.score.value),
    };
    try {
      await api("/api/grades", { method: "POST", body: JSON.stringify(payload) });
      toast("Mark recorded", `${payload.score.toFixed(2)}/20 saved for ${payload.student_id}.`);
      form.score.value = "";
      await loadData();
    } catch (error) {
      toast("Could not record the mark", error.message, "error");
    }
  });

  $("#printTranscript")?.addEventListener("click", () => window.print());
}

/* ----------------------------------------------------------------------- boot */
async function boot() {
  renderGreeting();
  bindEvents();
  const hash = (location.hash || "#dashboard").replace("#", "");
  setView(["dashboard", "students", "courses", "grades"].includes(hash) ? hash : "dashboard", {
    silent: true,
  });
  try {
    await loadData();
  } catch (error) {
    toast("Dashboard unavailable", error.message, "error");
  }
}

document.addEventListener("DOMContentLoaded", boot);
