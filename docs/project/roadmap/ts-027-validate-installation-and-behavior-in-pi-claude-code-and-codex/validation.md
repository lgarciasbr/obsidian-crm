# Validation — TS-027

## Status

Passed

## Automated Checks

- npm test: 114/114 passed
- npm run lint passed
- npm run build passed
- git diff --check passed

Checks status: passed

## E2E

Decision: required

Evidence: Actual Pi, Claude Code and Codex sessions on disposable fictional CRMs: docs/project/roadmap/ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/{final-batch,claude-records,codex-record-reads,codex-essential-cases,native-installation,pi-guarded-write,pi-loss-prevention}/results.md. 103/120 launches; all read-only runs left file hashes unchanged.

## Navigator Validation

Route: Reviewed per-runtime evidence summaries and the scenario matrix in DS-006 evaluation-scenarios.md

Navigator accepted: yes

Expected observation: Each runtime discovers the installed skill, reads bundled references and returns preview-only output that preserves commitments, asks for indispensable facts and refuses unsafe input, without writes

Pass condition: Navigator accepts a preview-only initial public scope with recorded partial/not-run cells and no write-support claim

Fail condition: Unsafe mutation, private context leak, fabricated result or unsupported compatibility claim

## Missing Evidence

- none
<!-- ariad-seal sha256:0dbcba0ecbd9c60f52fe3b9c604014530f272aae89946c6c517e67ea27b3904b — Ariad wrote this file and rewrites it only while this line matches the text above it. Edit the file and Ariad will leave it as it is. -->
