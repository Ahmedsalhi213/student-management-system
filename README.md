# Student Management System

Small academic project developed for **Practical Work No. 8 — Integrated Agile
Project Management with Git, GitHub, Scrum and ClickUp** (Mohamed Khider
University, Biskra — Agile Management Methods, 2026/2027).

The application lets the administrative staff of the Computer Science
department register students, manage courses, record marks and search for a
student. The project is organised as a two-sprint Scrum project tracked in
ClickUp and versioned with Git/GitHub.

## Features

| User story | Feature | Sprint |
|------------|---------|--------|
| US01 | Register a student (unique id and e-mail, validated data) | 1 |
| US03 | Record marks out of 20 for a course | 1 |
| US05 | Create and update courses | 1 |
| US04 | View a transcript with averages and admission status | 2 |
| US02 | Modify student information | 2 |
| US06 | Search students by id, name, e-mail or program | 2 |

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
│   └── commands/                # one module per CLI command
├── tests/                       # 38 unit tests (unittest)
├── scripts/seed_demo.py         # demo data generator
├── docs/                        # Scrum artefacts, backlog, PR log
└── data/                        # JSON database (ignored by Git)
```

## Requirements

* Python 3.10 or newer
* No third-party dependency (standard library only)

## Usage

```bash
python main.py add-course --code GL301 --title "Software Architecture" --credits 4 --teacher "Ouaar Hanane"
python main.py add-student --id S001 --first-name Ahmed --last-name Salhi --email ahmed.salhi@univ-biskra.dz
python main.py add-grade --student S001 --course GL301 --score 15.5
python main.py report --student S001
python main.py search ahmed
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

The 38 tests cover the six user stories: validation rules, duplicate
detection, mark recording, averages, transcript and search.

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

## Tags

* `v0.1.0-sprint1` — end of Sprint 1
* `v1.0.0` — end of Sprint 2
