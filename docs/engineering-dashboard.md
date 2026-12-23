# Engineering dashboard

<picture><source media="(prefers-color-scheme: light)" srcset="../assets/generated/engineering-constellation-light.svg"><img src="../assets/generated/engineering-constellation-dark.svg" alt="Engineering constellation with public project groupings and recent push counts"></picture>

The constellation maps reviewed public engineering projects into their domains. It intentionally excludes archived projects, the profile repository, the portfolio website, private repositories, popularity counters and inferred skill levels. The seven-day push count is a repository activity signal, including automated updates; it is not a measure of individual contributions or code quality.

[Explore the projects](project-catalog.md) · [Evidence library](evidence.md) · [Activity data](../assets/generated/project-activity.json)

## Repository growth

| Creation year | Repositories created | Cumulative currently public repositories |
| --- | ---: | ---: |
| 2020 | 1 | 1 |
| 2021 | 2 | 3 |
| 2026 | 13 | 16 |

Source: [December 22, 2026 snapshot](metrics/snapshot-2026-12-22.json). This reconstructs creation dates for repositories that are currently public, excluding deleted and private repositories. It is not a historical account count.

## 2026 engineering recap

Thirteen of the currently public repositories were created in 2026: twelve engineering projects and the separate portfolio. Their subject areas span security investigations, endpoint automation, infrastructure models, service management, analytics and governance-related training exercises.

[Project catalog](project-catalog.md) · [Repository inventory](repository-inventory.md) · [Native GitHub contributions](https://github.com/Vivekp088#contribution-activity)

## Reproduction

Run `python scripts/render_repository_dashboard.py` from the repository root to regenerate both themes deterministically. The scheduled graphics workflow refreshes scoped public project metadata using the GitHub API; the previous graphic remains published if refresh fails. No token, private activity or invented contribution data is persisted.
