# Student Management System

Academic project for **Practical Work No. 8 — Integrated Agile Project
Management with Git, GitHub, Scrum and ClickUp** (Mohamed Khider University,
Biskra — Agile Management Methods, 2026/2027).

## Goal

Develop a simple Student Management System that allows the administrative staff
of the Computer Science department to manage students, courses and grades.

## Planned features

| ID | Feature | Sprint |
|----|---------|--------|
| US01 | Register a student | 1 |
| US03 | Record marks | 1 |
| US05 | Manage courses | 1 |
| US04 | View transcript and averages | 2 |
| US02 | Modify student information | 2 |
| US06 | Search students | 2 |

## Structure

```
student-management-system/
├── main.py
├── student_management/
│   ├── models.py          # Student and Course
│   ├── repository.py      # JSON persistence
│   ├── errors.py          # validation errors
│   ├── services/          # business services
│   └── commands/          # one module per CLI command
├── tests/                 # unit tests
└── docs/                  # Scrum artefacts and Git workflow
```

## Agile documentation

* [Product backlog](docs/PRODUCT_BACKLOG.md)
* [Scrum roles](docs/SCRUM_ROLES.md)
* [ClickUp export](docs/CLICKUP_EXPORT.md)
* [Git workflow](docs/GIT_WORKFLOW.md)
