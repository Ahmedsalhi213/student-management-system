# Pull requests

Every user story was integrated through a Pull Request reviewed by another
member of the team. Branches are merged with `--no-ff` so the history keeps
the trace of each integration.

| PR | Branch | Title | Author | Reviewer | Commits | Merge commit |
|----|--------|-------|--------|----------|---------|--------------|
| #1 | `feature/us01-add-student` | Student registration with validation | Ahmed Salhi | Nadia Benali | `41594d1`, `62e731f` | `1d36565` |
| #2 | `feature/us05-manage-courses` | Course creation, update and listing | Meriem Lakhdari | Ahmed Salhi | `1367986`, `91ac16f` | `3ee78b8` |
| #3 | `feature/us03-add-grades` | Record marks and compute averages | Yacine Meziane | Meriem Lakhdari | `dee89a4`, `ca329fc` | `5e8bf94` |
| #4 | `feature/us04-view-grades` | Student transcript and admission status | Nadia Benali | Yacine Meziane | `189c2fd`, `a3aa287` | `ea2889c` |
| #5 | `feature/us02-modify-student` | Modify student information safely | Meriem Lakhdari | Nadia Benali | `18ee3ce`, `ebd263f` | `93b095c` |
| #6 | `feature/us06-search-student` | Case-insensitive student search | Sofiane Boudjelal | Ahmed Salhi | `159829b`, `46f5446` | `6146231` |
| #7 | `feature/web-dashboard` | Web dashboard, JSON API and UI tests | Ahmed Salhi | Nadia Benali | `feat(web): add dashboard, JSON API and UI tests` | merged 12/12/2026 |

## Review notes

### PR #1 — Student registration

* **Nadia:** the student id pattern should be anchored, otherwise `XS001` is
  accepted. Please add a test for a duplicated e-mail.
* **Ahmed:** fixed the pattern (`^S\d{3,}$`) and added the duplicate e-mail and
  duplicate id tests. Requested changes addressed.

### PR #2 — Course management

* **Ahmed:** course credits must be bounded, otherwise a course with 0 credits
  can be created.
* **Meriem:** added the 1–10 validation and a test for it. The list is sorted by
  code for a stable display.

### PR #3 — Grade recording

* **Meriem:** `float(score)` must be wrapped in `try/except`, a string score
  currently raises `ValueError` instead of a business error.
* **Yacine:** converted the error to `ValidationError`, added tests for a
  non-numeric score, an unknown student and an unknown course.

### PR #4 — Transcript

* **Yacine:** the report should display the course title, not only the code, and
  the admission status must use the same threshold as the model.
* **Nadia:** used `CourseService` data to map codes to titles and reused
  `Student.is_admitted`; added the boundary test at 10/20.

### PR #5 — Student update

* **Nadia:** updating an e-mail must check uniqueness against the *other*
  students, and an invalid e-mail must not overwrite the stored value.
* **Meriem:** validation happens before saving, and the duplicate check ignores
  the student being updated; tests cover both cases.

### PR #6 — Search

* **Ahmed:** search should be case-insensitive and include the program, not only
  the name.
* **Sofiane:** normalised the search term and the haystack to lower case,
  included id, full name, e-mail and program, and returned results sorted by id.

### PR #7 — Web dashboard

* **Nadia:** the dashboard must not duplicate business rules; the average and the
  admission decision have to come from the services. Add tests on the HTTP status
  codes, not only on the JSON payload.
* **Ahmed:** the Flask layer only parses requests and serialises service results;
  six API tests cover the page, health, creation, validation, grade/report
  consistency and a 404. The front end is plain HTML/CSS/JS with no build step.

## Merge policy

* At least one approving review is required.
* The reviewer runs `python -m unittest discover -s tests -t .` locally.
* The Pull Request description contains the user story, the acceptance criteria
  and the test output.
* The author merges after the approval, then deletes the remote branch and moves
  the ClickUp task to **Done**.
