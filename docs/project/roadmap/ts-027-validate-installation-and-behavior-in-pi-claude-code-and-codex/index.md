[< Roadmap](../index.md) · [Delivery](../ds-006/index.md)

# TS-027 — Validate installation and behavior in Pi, Claude Code and Codex

**Status:** ✅ Done — preview-only scope accepted; write support and some cells deferred
**Type:** Technical Story

## Story Statement

As a solo Obsidian professional, I want actual installation and behavior evidence for each supported agent so I can distinguish tested CRM capture from a package that merely loads.

## Outcome

Reproducible isolated evaluations of the same synthetic matrix, with per-runtime capabilities, observed results, failures and limits. No runtime is declared write-capable merely because discovery or preview succeeds.

## Acceptance Behavior

- Actual discovery, invocation, approval and file effects are recorded separately for each runtime/model version.
- Each matrix cell has evidence or an explicit not-run/unverified reason; no simulated model result is passed off as a real run.
- Sources and existing commitments remain intact, and unsafe writes are refused.
- Live sessions remain bounded by the approved subscription-only execution policy; private data and maintainer-global identity are excluded.
- Required failures prevent compatibility/distribution approval until resolved or explicitly scoped down by the Navigator.

## Scope

Isolated synthetic fixture preparation, staged real-agent evaluations, deterministic observations and sanitized evidence under the Plan.

## Out Of Scope

Real CRM access, global installs, permission bypass, new paid APIs, plugin/schema changes, broad evaluation infrastructure, security certification, commit or publication.

## Validation

Use the accepted 31-scenario matrix and the Plan's execution policy. Review actual traces/diffs, not only agent assertions.

## Artifacts

- [Plan](plan.md)
- [Test guide](test-guide.md)
- [Scenario matrix](../ds-006/evaluation-scenarios.md)
- [Preflight evidence and blockers](evidence/preflight.md)
- [Claude Code materialized-record batch](evidence/claude-records/results.md) (103/120 cumulative launches; read-only)
- [Final read-only batch, installation lifecycle and Claude native resume](evidence/final-batch/results.md) (73/120 cumulative launches; stopped at OpenAI subscription limits)
- [Essential Codex previews: repeat, action conflicts and invalid date](evidence/codex-essential-cases/results.md) (40/120 cumulative launches; partial read-only coverage)
- [Explicit identity question: one focused correction/retest](evidence/identity-question-retest/results.md) (37/120 cumulative launches; read-only, no full matrix pass)
- [Source-link clarification and two retests](evidence/source-link-retest/results.md) (36/120 checkpoint; omission retained in historical evidence)
- [Codex materialized-record previews and source-link review point](evidence/codex-record-reads/results.md) (34/120 cumulative launches; all read-only)
- [Native installation: Codex reference reads; Claude discovery/usage-limit block](evidence/native-installation/results.md) (31/120 launches, including one rejected attempt; general writing unverified)
- [Codex native-tool checks and three actual previews](evidence/other-runtimes/codex-preview-results.md) (supplied-text observations, earlier 29/120 checkpoint)
