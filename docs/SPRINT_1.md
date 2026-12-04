# Sprint 1 — Foundations

**Dates:** 23 November 2026 → 4 December 2026 (2 weeks)
**Sprint goal:** A staff member can register students, create courses and
record marks in a persistent database.

## Sprint planning

| Item | Story points | Assignee |
|------|--------------|----------|
| US01 — Register a student | 5 | Ahmed Salhi |
| US03 — Record marks | 8 | Yacine Meziane |
| US05 — Manage courses | 5 | Meriem Lakhdari |
| **Total** | **18** | |

The team also planned the technical foundation: project skeleton, `Student`
and `Course` models, the JSON repository and the unit-test harness.

## Task breakdown

| Task | Branch | Estimate (h) |
|------|--------|--------------|
| Create repository, README and package skeleton | `main` | 2 |
| Implement `Student` model and validation | `feature/us01-add-student` | 4 |
| Persist students in JSON + CLI `add-student` | `feature/us01-add-student` | 3 |
| Write unit tests for US01 | `feature/us01-add-student` | 2 |
| Implement `Course` model and `CourseService` | `feature/us05-manage-courses` | 4 |
| CLI `add-course` and `list-courses` | `feature/us05-manage-courses` | 2 |
| Implement `GradeService.add_grade` and averages | `feature/us03-add-grades` | 5 |
| Unit tests for US03 | `feature/us03-add-grades` | 3 |

## Daily Scrum

| Day | What I did | What I will do | Blockers |
|-----|------------|----------------|----------|
| Tue 24/11 | Repository created, models drafted | Finish student validation | None |
| Wed 25/11 | Student registration + 7 tests written | Open PR #1, start course model | Waiting for review |
| Thu 26/11 | Course service implemented | Grade service skeleton | None |
| Fri 27/11 | PR #1 merged, US05 in progress | Finish course tests | None |
| Mon 30/11 | Course PR #2 opened | Grade persistence | JSON read/write duplicated in services |
| Tue 01/12 | Repository refactored, PR #2 merged | Finish US03 tests | None |
| Wed 02/12 | US03 tested, PR #3 opened | Review and merge | Review delayed by one day |
| Thu 03/12 | PR #3 merged | Prepare Sprint Review demo | None |
| Fri 04/12 | Demo prepared, board updated | Sprint Review | None |

## Sprint Review

Demonstrated to the Product Owner:

1. `python main.py add-student --id S001 …` registers a student; duplicates and
   invalid e-mails are rejected with explicit messages.
2. `python main.py add-course --code GL301 …` creates a course; duplicate codes
   are rejected.
3. `python main.py add-grade --student S001 --course GL301 --score 15.5`
   records a mark and displays the new average.

The Product Owner accepted the three stories: **18/18 points completed**.

## Sprint Retrospective

### What went well

* The repository skeleton was ready on day one, so features could be developed
  in parallel.
* Unit tests caught two validation regressions before the Pull Requests.
* Daily Scrums stayed under ten minutes.

### Problems

* The JSON read/write logic was duplicated in the first version of the
  services; it was fixed during the sprint.
* Pull Request #1 waited almost one day for a reviewer.
* The course code format was not specified in the user story; the team chose
  `GL###` and documented it.

### Improvements for Sprint 2

* Define the review pair at the start of the sprint (author ↔ reviewer).
* Write the acceptance criteria before estimating.
* Keep one shared service configuration (`build_services`) instead of creating
  repositories in every command.
