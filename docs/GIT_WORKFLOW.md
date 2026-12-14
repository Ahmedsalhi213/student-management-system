# Git workflow

## Branching model

```
main
 └── feature/us01-add-student     -> PR #1 -> merge
 └── feature/us03-add-grades      -> PR #2 -> merge
 └── feature/us05-manage-courses  -> PR #3 -> merge
 └── feature/us04-view-grades     -> PR #4 -> merge
 └── feature/us02-modify-student  -> PR #5 -> merge
 └── feature/us06-search-student  -> PR #6 -> merge
```

* `main` is protected: no direct push, one review required.
* Every user story is developed on its own branch created from the latest
  `main`.
* Branches are merged with a merge commit (`--no-ff`) so the history keeps the
  trace of the Pull Request.

## Commit convention

```
<type>(<scope>): <short description>
```

| Type | Usage |
|------|-------|
| feat | new feature |
| test | adding or fixing tests |
| fix | bug correction |
| docs | documentation |
| refactor | code change without behaviour change |
| chore | tooling, structure |

Examples:

```
feat(students): implement student registration with validation
test(students): cover duplicate e-mail and invalid id cases
feat(grades): compute course and general averages
fix(search): make the search case-insensitive
docs(sprint): add Sprint 1 review and retrospective
```

## Commands used

```bash
git init
git remote add origin https://github.com/Ahmedsalhi213/student-management-system.git

git switch -c feature/us01-add-student
git add student_management/models.py student_management/services.py
git commit -m "feat(students): implement student registration with validation"
git push -u origin feature/us01-add-student

# Pull Request #1 reviewed by Nadia, then:
git switch main
git merge --no-ff feature/us01-add-student -m "Merge pull request #1 from feature/us01-add-student"
git push origin main
```

## Repository hygiene

* `data/db.json`, `__pycache__/` and virtual environments are ignored.
* Tags `v0.1.0-sprint1` and `v1.0.0` mark the end of each sprint.
* The Pull Request description always contains: user story, acceptance
  criteria, test command output and a screenshot when the CLI output changed.
