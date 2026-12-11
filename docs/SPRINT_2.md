# Sprint 2 — Consultation and search

**Dates:** 7 December 2026 → 11 December 2026 (one-week simulation of a
two-week sprint, shortened because of the exam period)
**Sprint goal:** A student can consult a complete transcript and any staff
member can find a record in a few seconds.

## Sprint planning

| Item | Story points | Assignee |
|------|--------------|----------|
| US04 — View transcript and averages | 5 | Nadia Benali |
| US02 — Modify a student record | 3 | Meriem Lakhdari |
| US06 — Search students | 3 | Sofiane Boudjelal |
| **Total** | **11** | |

## Task breakdown

| Task | Branch | Estimate (h) |
|------|--------|--------------|
| Transcript computation (course + general average) | `feature/us04-view-grades` | 3 |
| CLI `report` with admission status | `feature/us04-view-grades` | 3 |
| Tests for averages and admission threshold | `feature/us04-view-grades` | 2 |
| `update_student` with partial changes | `feature/us02-modify-student` | 2 |
| CLI `update-student` | `feature/us02-modify-student` | 1 |
| Duplicate e-mail check on update + tests | `feature/us02-modify-student` | 2 |
| `search` on id, name, e-mail, program | `feature/us06-search-student` | 2 |
| CLI `search` + tests | `feature/us06-search-student` | 2 |

## Daily Scrum

| Day | What I did | What I will do | Blockers |
|-----|------------|----------------|----------|
| Mon 07/12 | Sprint Planning, transcript design | Implement `get_report` | None |
| Tue 08/12 | Transcript + tests done, PR #4 opened | Review US02 branch | None |
| Wed 09/12 | PR #4 merged, update feature done | Search implementation | Need demo data |
| Thu 10/12 | Search done, PR #6 opened | Seed script, final review | None |
| Fri 11/12 | Seed data, all PRs merged | Sprint Review and Retrospective | None |

## Sprint Review

Demonstrated to the Product Owner:

1. `python main.py report --student S001` prints the transcript, the general
   average and the admission status.
2. `python main.py update-student --id S001 --program "Data Science"` updates
   the record and rejects an e-mail already used by another student.
3. `python main.py search nadia` returns the matching student whatever the
   case; `python main.py search "data science"` filters by program.

The Product Owner accepted the three stories: **11/11 points completed**.

## Sprint Retrospective

### What went well

* Review pairing defined at the beginning of the sprint: no Pull Request waited
  more than a few hours.
* The seed script made the demo reproducible.
* The final test suite (38 tests) runs in about one second.

### Problems

* The sprint was compressed to one week, which left no room for refactoring.
* The search story was estimated at 3 points but took slightly longer because
  of the CLI formatting.
* Documentation was updated at the end of the sprint instead of continuously.

### Improvements

* Reserve 10% of the sprint capacity for refactoring and documentation.
* Add a `docs/` update item to the Definition of Done checklist.
* Estimate CLI work explicitly to avoid underestimating user-facing stories.
