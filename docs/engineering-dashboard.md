# Engineering dashboard

![Repository growth and primary language composition](../assets/brand/repository-dashboard.svg)

Observed December 22, 2026. [Source snapshot](metrics/snapshot-2026-12-22.json) · [Renderer](../scripts/render_repository_dashboard.py).

## Repository growth

| Creation year | Repositories created | Cumulative currently public repositories |
| --- | ---: | ---: |
| 2020 | 1 | 1 |
| 2021 | 2 | 3 |
| 2026 | 13 | 16 |

This is a reconstruction of creation dates for repositories that are currently public, not a historical account count. It excludes deleted and private repositories. Creation does not establish completion or production use.

## 2026 engineering recap

Thirteen of the currently public repositories were created in 2026: twelve engineering projects and the separate portfolio. Their subject areas span security investigations, endpoint automation, infrastructure models, service management, analytics and governance-related training exercises.

Read the [project catalog](project-catalog.md), [evidence index](evidence.md) and [repository inventory](repository-inventory.md) to find the specific code and limitations. The website remains separate.

## Primary-language analytics

| GitHub primary language | Active project repositories |
| --- | ---: |
| JavaScript | 9 |
| Python | 2 |
| HTML | 1 |

This counts projects by GitHub's primary language label, not bytes, lines, skill or effort. Multi-language projects will appear under a single primary label.

## Release and milestone timeline

All sixteen public repositories returned zero published GitHub Releases at capture time. This does not mean there are no commits, tags, deployment history or changelog entries. Milestone data was unavailable through the connected endpoint; no milestone count is asserted.

For ongoing development see [contribution activity](https://github.com/Vivekp088#contribution-activity) and [recently updated repositories](https://github.com/Vivekp088?tab=repositories&sort=updated).

## Reproduction

From the profile repository root, run `python scripts/render_repository_dashboard.py`. The script reads only the checked-in snapshot and never manufactures activity records. To update it, collect a fresh public metadata snapshot with provenance and review it before publication.
