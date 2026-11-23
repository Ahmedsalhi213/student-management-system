# Product Backlog — Student Management System

## Product vision

> Develop a simple and user-friendly Student Management System that allows
> university staff to efficiently manage students, courses and grades.

The system targets the administrative staff and the teachers of the Computer
Science department. It must be usable from a terminal, store its data locally,
validate every input and stay easy to extend during the next semesters.

## Personas

| Persona | Needs |
|---------|-------|
| Administrator | Register students, keep records up to date, organise courses, find a record quickly |
| Teacher | Record marks for the students of a course |
| Student | Consult marks and the general average |

## User stories

| ID | User story | Priority | Acceptance criteria |
|----|-----------|----------|---------------------|
| US01 | As an administrator, I want to add a student so that student information is recorded. | High | Id `S###`, valid e-mail, unique id and e-mail, all fields validated |
| US02 | As an administrator, I want to modify student information so that records remain up to date. | Medium | E-mail, program and academic year can be changed; invalid data is rejected |
| US03 | As a teacher, I want to add grades so that student results can be managed. | High | Mark between 0 and 20, student and course must exist, several marks per course allowed |
| US04 | As a student, I want to view my grades so that I can monitor my results. | High | Transcript shows each course average, the general average and the admission status |
| US05 | As an administrator, I want to manage courses so that courses remain organised. | Medium | Course code `GL###`, title, credits 1–10 and teacher; update supported |
| US06 | As a user, I want to search for a student so that I can quickly find information. | Low | Search by id, name, e-mail or program, case-insensitive |

## Product backlog

| Rank | ID | Backlog item | Priority | Story points | Sprint |
|------|----|--------------|----------|--------------|--------|
| 1 | US01 | Register a student | High | 5 | Sprint 1 |
| 2 | US03 | Record marks | High | 8 | Sprint 1 |
| 3 | US05 | Manage courses | Medium | 5 | Sprint 1 |
| 4 | US04 | View transcript and averages | High | 5 | Sprint 2 |
| 5 | US02 | Modify a student record | Medium | 3 | Sprint 2 |
| 6 | US06 | Search students | Low | 3 | Sprint 2 |

**Total:** 29 story points — Sprint 1: 18 points, Sprint 2: 11 points.

Sprint 1 is heavier because the domain model, the JSON repository and the
validation layer are shared foundations for the second sprint.

## Definition of Ready

* The user story follows the `As a … I want … so that …` format.
* Acceptance criteria are written and understood by the team.
* The story is estimated in story points.
* Dependencies are identified.

## Definition of Done

* Code implemented on a `feature/*` branch.
* Unit tests written and the whole suite passes (`python -m unittest`).
* Another team member reviewed the Pull Request.
* The Pull Request is merged into `main` and the ClickUp task is moved to **Done**.
* Documentation (`README.md`, sprint notes) updated when behaviour changes.
