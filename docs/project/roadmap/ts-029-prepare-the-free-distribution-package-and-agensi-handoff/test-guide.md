[< Story](index.md)

# Test Guide — TS-029

## Automated Validation

npm test with the archive test, npm run lint, npm run build, git diff --check, and two package builds with identical SHA-256.

## E2E Decision

Not required. The archive test compares packaged files with the evaluated skill files by hash.

## Navigator Validation

- **Route:** read listing.md and handoff.md; list the ZIP contents.
- **Expected observation:** three skill files plus LICENSE; text states preview-only scope and limits.
- **Pass:** Navigator accepts package and text as ready for a separate publication decision.
- **Fail:** private or extra files in the archive, non-reproducible build, or a claim beyond the TS-028 statement.

## Validation Evidence

The archive test failed before the script existed (115 pass, 1 fail) and passed afterward. npm test 116/116, npm run lint, npm run build and git diff --check passed. Two builds produced the same SHA-256 (caf9d8a0…944ab3 for version 0.3.0). Unzipped archive: crm-capture-conversation/LICENSE, SKILL.md and the two references only. Listing and handoff text written against the TS-028 statement; the Agensi thread was read without replying or changing labels. Navigator accepted the package and text.
