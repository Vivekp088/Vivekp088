# Open dependency security findings

## CVE-2026-137940 / GHSA-rr9w-vmjp-9cg9

Reviewed 2026-12-22. The F1 Race Intelligence and Power BI Service Desk dependency audits resolve Pillow 13.0.0 and report this moderate-severity denial-of-service vulnerability. The upstream advisory lists versions through 13.0.0 as affected and no published patched package. The CVE record identifies 13.1.0 as the target fixed version.

- Advisory: https://github.com/advisories/GHSA-rr9w-vmjp-9cg9
- Status: open; no exception or scanner suppression approved.
- Remediation: confirm a released fixed package, check compatibility with each project's dependency graph, update constraints, run regression tests and rerun dependency audits.
- Exposure: not yet established; avoid processing untrusted images with ImageMath integer division or modulo until assessed.

Do not downgrade to another affected version or report this finding as resolved before verification.
