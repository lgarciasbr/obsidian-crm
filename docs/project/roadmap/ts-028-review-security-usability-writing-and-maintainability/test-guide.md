[< Story](index.md)

# Test Guide — TS-028

## Automated Validation

- npm test, npm run lint, npm run build and git diff --check pass.
- Any changed skill instruction has a static regression that failed before the change.
- Relative links in changed Markdown resolve.
- Targeted scan of tracked files finds no home paths, private names or credential patterns outside documented license/metadata.

## E2E Decision

Not required for documentation-only fixes. Required (bounded read-only retest) only if skill behavior instructions change materially.

## Navigator Validation

- **Route:** read review.md, then the skill README and SKILL.md.
- **Expected observation:** each finding has severity, evidence and disposition; public text says preview-only and matches TS-027 evidence.
- **Pass:** the Navigator accepts the findings, residual limits and supported-scope statement.
- **Fail:** an unresolved blocking finding, a claim stronger than the evidence, or an unrecorded limit.

## Validation Evidence

Review recorded in [review.md](review.md). The new onboarding regression failed before the README change (114 pass, 1 fail) and passed afterward: npm test 115/115, npm run lint, npm run build and git diff --check passed. Relative links in changed documents resolve. No model sessions; E2E not required because no skill behavior instruction changed. Navigator accepted the review.
