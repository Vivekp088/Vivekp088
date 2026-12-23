# Engineering maintenance

The profile repository coordinates read-only public engineering repository health, dependency audits, documentation link validation, selected native regression suites and changelog artifacts. The quality matrix includes the 12 active engineering projects, not the standalone portfolio website or archived repositories.

Each tracked Python requirements file is audited independently on Ubuntu, with a CycloneDX dependency report when the scanner succeeds in resolving dependencies. The macOS Intel lock is explicitly deferred to a compatible runner. A failed resolution or vulnerability finding still fails the audit; no advisory is suppressed. The npm audit retains its existing root-lockfile scope. Python AST parsing is a syntax check, not a comprehensive static security analysis. Selected project tests execute even if the earlier dependency scan failed.

Reports are available under Actions. A passing inventory is not evidence that every project passes its tests. Network runtime is a test-suite measurement, not a production performance benchmark. JSONL validation checks syntax, not dataset provenance or correctness. Dataset refresh requires a project-specific authorized source and schema; no external data is imported automatically.

No private repository data, backdated commits or artificial professional activity is generated. Automated activity is not personal engineering experience. Workflow dependencies should be reviewed and pinned to verified upstream commit SHAs before production use.

## Merge gate

PR #5 remains blocked until the dependency failures are resolved and the complete revised matrix has been verified. The previous run (51107264420) reported Pillow CVE-2026-137940 in F1 Race Intelligence and Power BI Service Desk. The advisory identifies no published patched version as of December 22, 2026. See [security advisories](security-advisories.md). Successful regression execution does not waive a failed security audit.
