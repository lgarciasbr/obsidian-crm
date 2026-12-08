# Plan — TS-028

## Objective

Review the preview-only skill package across security, usability, writing and maintainability; resolve blocking findings within scope and record residual limits for Navigator acceptance.

## Scope

Review inputs:

- Public package: skills/README.md and skills/crm-capture-conversation/ (SKILL.md and two references).
- Claims elsewhere: root README, CHANGELOG Unreleased, DS-006 index, skill contract and evaluation matrix.
- [Early security review](../ds-006/security-review.md) with its post-evaluation status.
- TS-027 evidence, including the usability observations already recorded (duplicate follow-up task lines suggested by the generated guide; questions about fictional 2030 dates).
- Test-only guard (tests/helpers/pi-trial-guard.ts) and skill tests.

## Review lenses and checks

1. **Security and privacy (security-engineer lens).** Re-check SEC-01–SEC-04 against final evidence. Confirm the public folder has no executable code, tool pre-approval, shell injection, private paths or credential patterns. Confirm onboarding warns about preloaded host context, provider processing and retention. Confirm the guard stays test-only and is not referenced as shipped protection. Targeted scan of the current tracked tree for private names, home paths and secrets (not Git history).
2. **Usability (product/designer lens).** Can a solo professional install, invoke, read the preview and understand why nothing is written? Is the first-use path short? Assess the duplicate-task ambiguity and whether it belongs to the skill or the plugin guide.
3. **Writing (writer lens).** English, consistent terminology, no overstated claims, no stale "Not run" statements that contradict evidence, no AI-style filler. Check that the skill stays compact (existing test: under 200 lines).
4. **Maintainability (engineer lens).** Size and structure of committed evidence (raw JSON volume, redaction, reproducibility), test coverage of instruction packaging, any drift risk between skill text, data contract and generated guide.

## Implementation Contract

Allowed changes:

- Wording fixes in the public package and DS-006/TS-027 documents, each with a static regression in tests/skills.test.ts when it changes skill instructions.
- Evidence hygiene that does not rewrite observations (for example, an index or pruning duplicated raw output, with hashes preserved).
- No plugin source change. A finding that needs one is recorded with a proposed follow-up story for the Navigator.

## Live sessions

None planned. If a skill instruction changes materially, at most three bounded read-only retests within the remaining TS-027 budget (17 launches), same profiles and stop rules. Otherwise static checks only.

## Acceptance Behavior

Deliverables:

- review.md in this story: findings table (ID, lens, severity, evidence, disposition), residual limits, and the supported-scope statement proposed for distribution.
- Applied in-scope fixes with passing checks.
- Updated status lines in DS-006 and the roadmap.

## Validation Route

- Automated: npm test, npm run lint, npm run build, git diff --check, relative-link check over changed docs, targeted privacy scan.
- E2E: not required unless a skill instruction changes materially; then the bounded retest above.
- Navigator: read review.md and the proposed supported-scope statement.

## Non-Goals

Plugin source changes, new write profiles, new evaluation campaigns, TS-029 marketplace or Agensi work, independent audit or certification, commit, push or publication.

## Stop Conditions

Need for a plugin change, new write capability, new paid route, real CRM access, publication or a scope change; any finding that makes a preview-only release unsafe.

## Approval Gate

Implementation stays blocked until the Navigator approves this Plan. No commit, push or publication.
