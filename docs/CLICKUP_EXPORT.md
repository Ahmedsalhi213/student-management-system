# ClickUp — Student Management System

## Workspace setup

| Item | Value |
|------|-------|
| Workspace | Agile 4th Year Engineering |
| Space | Agile Management Methods |
| Folder | Practical Work 8 |
| List | Student Management System |
| Views | Board (grouped by status), List, Sprint dashboard |

## Workflow statuses

```
Backlog  ->  To Do  ->  In Progress  ->  Testing  ->  Done
```

## Custom fields

| Field | Type | Values |
|-------|------|--------|
| User story | Text | US01 … US06 |
| Priority | Dropdown | High, Medium, Low |
| Story points | Number | 3, 5, 8 |
| Sprint | Dropdown | Sprint 1, Sprint 2 |
| Responsible | Person | team member |
| Due date | Date | end of sprint |

## Tasks

| Task | User story | Assignee | Priority | Points | Due date | Status |
|------|-----------|----------|----------|--------|----------|--------|
| Register a student | US01 | Ahmed Salhi | High | 5 | 2026-11-27 | Done |
| Record marks for a course | US03 | Yacine Meziane | High | 8 | 2026-12-02 | Done |
| Manage courses | US05 | Meriem Lakhdari | Medium | 5 | 2026-12-03 | Done |
| View transcript and averages | US04 | Nadia Benali | High | 5 | 2026-12-08 | Done |
| Modify a student record | US02 | Meriem Lakhdari | Medium | 3 | 2026-12-09 | Done |
| Search students | US06 | Sofiane Boudjelal | Low | 3 | 2026-12-10 | Done |

## Task descriptions

Each task contains the user story, the acceptance criteria, the responsible
student, the priority, the due date, the estimate and the link to the Pull
Request. Example for US01:

> **As an administrator, I want to add a student so that student information is
> recorded.**
> Acceptance criteria: id `S###`, unique id and e-mail, valid e-mail, first and
> last name required, academic year between 1 and 5.
> Estimate: 5 points — Due: 27/11/2026 — Branch: `feature/us01-add-student`.

## Status history

| Date | Task | From | To | Comment |
|------|------|------|----|---------|
| 2026-11-23 | US01 | Backlog | To Do | Selected during Sprint Planning |
| 2026-11-24 | US01 | To Do | In Progress | Branch created |
| 2026-11-26 | US01 | In Progress | Testing | 7 unit tests pass, PR #1 opened |
| 2026-11-27 | US01 | Testing | Done | PR #1 reviewed and merged |
| 2026-11-27 | US05 | To Do | In Progress | Branch created after US01 integration |
| 2026-11-30 | US05 | In Progress | Testing | 7 tests pass, PR #2 opened |
| 2026-12-01 | US05 | Testing | Done | PR #2 reviewed and merged |
| 2026-12-01 | US03 | To Do | In Progress | Branch created |
| 2026-12-02 | US03 | In Progress | Testing | 7 tests pass, PR #3 opened |
| 2026-12-03 | US03 | Testing | Done | PR #3 reviewed and merged |
| 2026-12-04 | — | — | — | Sprint 1 closed, board screenshot taken |
| 2026-12-07 | US04 | To Do | In Progress | Branch created |
| 2026-12-08 | US04 | In Progress | Testing | 6 tests pass, PR #4 opened |
| 2026-12-08 | US04 | Testing | Done | PR #4 merged |
| 2026-12-08 | US02 | To Do | In Progress | Branch created |
| 2026-12-09 | US02 | In Progress | Testing | 5 tests pass, PR #5 opened |
| 2026-12-09 | US02 | Testing | Done | PR #5 merged |
| 2026-12-09 | US06 | To Do | In Progress | Branch created |
| 2026-12-10 | US06 | In Progress | Testing | 6 tests pass, PR #6 opened |
| 2026-12-10 | US06 | Testing | Done | PR #6 merged |
| 2026-12-11 | — | — | — | Sprint 2 closed, release v1.0.0 |

## Sprint dashboard

| Sprint | Committed points | Completed points | Velocity |
|--------|------------------|------------------|----------|
| Sprint 1 | 18 | 18 | 18 |
| Sprint 2 | 11 | 11 | 11 |

The board is exported as an image (`assets/clickup_board.png`) and joined to
the report for evidence.
