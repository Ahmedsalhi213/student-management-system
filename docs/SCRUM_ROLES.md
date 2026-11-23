# Scrum roles

## Team

| Member | Scrum role | Development focus |
|--------|------------|-------------------|
| Ahmed Salhi | Product Owner | Student registration, project vision, backlog prioritisation |
| Nadia Benali | Scrum Master | Facilitation, ClickUp board, transcript feature |
| Yacine Meziane | Developer | Grade management and transcript computation |
| Meriem Lakhdari | Developer | Course management, review of student features |
| Sofiane Boudjelal | Developer | Search feature, review of grade features |

## Responsibilities

### Product Owner — Ahmed Salhi

* Owns the product vision and writes the user stories.
* Orders the product backlog by business value and risk.
* Accepts or rejects the result of each sprint during the Sprint Review.
* Is the only person allowed to change the priority of a backlog item.

### Scrum Master — Nadia Benali

* Facilitates Sprint Planning, Daily Scrum, Sprint Review and Retrospective.
* Removes blockers (environment problems, missing information, review delays).
* Protects the team from scope changes during the sprint.
* Maintains the ClickUp workspace and the Definition of Done.

### Developers — Yacine, Meriem, Sofiane (and Ahmed)

* Estimate backlog items and commit to a sprint goal.
* Implement features on dedicated `feature/*` branches with tests.
* Review each other's Pull Requests and merge them into `main`.
* Update the ClickUp task status every day.

## Ceremonies

| Ceremony | When | Duration | Output |
|----------|------|----------|--------|
| Sprint Planning | First day of the sprint | 45 min | Sprint goal, sprint backlog |
| Daily Scrum | Every working day, 09:00 | 10 min | Progress, plan, blockers |
| Sprint Review | Last day, with the Product Owner | 30 min | Demo, accepted increment |
| Sprint Retrospective | After the review | 25 min | Improvement actions |

## Working agreements

* One user story = one branch = one Pull Request.
* No direct commit on `main`; the branch must be reviewed by another member.
* Commit messages follow the Conventional Commits convention.
* ClickUp is the single source of truth for the sprint status.
* A task is moved to **Testing** only when the unit tests pass locally.
