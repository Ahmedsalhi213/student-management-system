# Student Management System

Small academic project developed for **Practical Work No. 8 — Integrated Agile
Project Management with Git, GitHub, Scrum and ClickUp** (Mohamed Khider
University, Biskra — Agile Management Methods, 2026/2027).

**GitHub repository:** <https://github.com/Ahmedsalhi213/student-management-system>

The application lets the administrative staff of the Computer Science
department register students, manage courses, record marks and search for a
student. It ships with two interfaces over the same service layer: a scriptable
command line tool and a web dashboard. The project is organised as a
two-sprint Scrum project tracked in ClickUp and versioned with Git/GitHub.

## Features

| User story | Feature | Sprint |
|------------|---------|--------|
| US01 | Register a student (unique id and e-mail, validated data) | 1 |
| US03 | Record marks out of 20 for a course | 1 |
| US05 | Create and update courses | 1 |
| US04 | View a transcript with averages and admission status | 2 |
| US02 | Modify student information | 2 |
| US06 | Search students by id, name, e-mail or program | 2 |

## Web dashboard

![Dashboard](docs/screenshots/dashboard.png)

```bash
pip install -r requirements.txt
python main.py web
```

The command starts a local Flask server on <http://127.0.0.1:8000> and opens
the browser. The dashboard provides:

* a **dashboard** with KPIs, course performance, admission rate and the top
  students;
* a **students** page with live search, registration and edition;
* a **courses** page with credits, enrolment and average per course;
* a **grades** page to record a mark and open the printable transcript of any
  student.

All the business rules live in the existing services: the web layer only parses
the request, calls a service and serialises the result. Errors are returned as
JSON with the right HTTP status (400 validation, 404 not found, 409 duplicate).
The front end is plain HTML, CSS and JavaScript, with no build step and no
external dependency.

![Transcript](docs/screenshots/transcript.png)

## Project structure

```
student-management-system/
├── main.py                      # entry point
├── student_management/
│   ├── models.py                # Student / Course domain models
│   ├── repository.py            # JSON persistence
│   ├── errors.py                # business errors and validation patterns
│   ├── services/
│   │   ├── students.py          # US01, US02, US06
│   │   ├── courses.py           # US05
│   │   └── grades.py            # US03, US04
│   ├── commands/                # one module per CLI command
│   └── web/
│       ├── app.py               # Flask application and JSON API
│       ├── templates/           # dashboard page
│       └── static/              # stylesheet and JavaScript
├── tests/                       # 44 unit tests (unittest)
├── scripts/seed_demo.py         # demo data generator
├── docs/                        # Scrum artefacts, backlog, PR log, screenshots
└── data/                        # JSON database (ignored by Git)
```

## Requirements

* Python 3.10 or newer
* Flask 3 for the web dashboard (`pip install -r requirements.txt`); the
  command line tool only uses the standard library

## Usage

```bash
python main.py add-course --code GL301 --title "Software Architecture" --credits 4 --teacher "Ouaar Hanane"
python main.py add-student --id S001 --first-name Ahmed --last-name Salhi --email ahmed.salhi@univ-biskra.dz
python main.py add-grade --student S001 --course GL301 --score 15.5
python main.py report --student S001
python main.py search ahmed
python main.py web
```

Example session:

```
$ python main.py report --student S001
Transcript - S001 Ahmed Salhi
----------------------------------------------------------
GL301    Software Architecture                    15.50/20
GL302    Databases                              12.00/20
----------------------------------------------------------
General average: 13.75/20   -> ADMITTED
```

## Tests

```bash
python -m unittest discover -s tests -t . -v
```

The 44 tests cover the six user stories and the HTTP layer: validation rules,
duplicate detection, mark recording, averages, transcript, search, JSON API
status codes and page delivery.

## Agile organisation

* Product vision, user stories and backlog: [`docs/PRODUCT_BACKLOG.md`](docs/PRODUCT_BACKLOG.md)
* Scrum roles: [`docs/SCRUM_ROLES.md`](docs/SCRUM_ROLES.md)
* Sprint 1: [`docs/SPRINT_1.md`](docs/SPRINT_1.md)
* Sprint 2: [`docs/SPRINT_2.md`](docs/SPRINT_2.md)
* ClickUp board export: [`docs/CLICKUP_EXPORT.md`](docs/CLICKUP_EXPORT.md)
* Pull request log: [`docs/PULL_REQUESTS.md`](docs/PULL_REQUESTS.md)
* Git conventions: [`docs/GIT_WORKFLOW.md`](docs/GIT_WORKFLOW.md)

## Branches

| Branch | Purpose |
|--------|---------|
| `main` | stable, reviewed code only |
| `feature/us01-add-student` | student registration |
| `feature/us03-add-grades` | mark recording |
| `feature/us05-manage-courses` | course management |
| `feature/us04-view-grades` | transcript display |
| `feature/us02-modify-student` | student update |
| `feature/us06-search-student` | student search |
| `feature/web-dashboard` | Flask dashboard, JSON API and UI tests |

## Tags

* `v0.1.0-sprint1` — end of Sprint 1
* `v1.0.0` — end of Sprint 2
* `v1.1.0` — web dashboard
