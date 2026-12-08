[< Story](index.md)

# Test Guide — TS-026

## Automated Validation

Write structural/fixture tests first and show that they fail before skill files exist. Check portable metadata, bundled references after clean-folder copy and fictional notes with existing template/integrity functions. Then run targeted tests, npm run lint, npm test, npm run build and git diff --check. Do not add dependencies or modify plugin behavior to make tests pass.

## E2E Decision

Live-agent E2E is deferred to mandatory TS-027, not waived for the delivery. Local package tests cannot establish model compliance, prompt-injection resistance, concurrency safety or runtime compatibility.

## Navigator Validation

Review the bundled fictional source-to-preview example. Confirm person-only history without a deal, preserved pending work and sources, explicit file/field approval and preview-only behavior when write capabilities are insufficient. Inspect the exact package and installation limitations.

Pass: the candidate and limitations are suitable for TS-027 evaluation.
Fail: missing safeguards, invented commitments, broken bundled references, false runtime claims, private data or unapproved scope.

## Validation Evidence

The Navigator approved the Plan. Implemented the canonical instruction-only skill, two bundled references, installation guidance, README/changelog entries and five structural/template tests. The five new tests failed first because the package files were absent, then passed after implementation. npm run lint, npm test (103 passed, zero failures) and npm run build passed. Package tests include a clean temporary copy with local reference containment checks and template-exact fictional person/interaction notes. No new runtime dependencies, plugin source changes, global installation or real-vault access occurred. These are local checks, not agent behavior evidence or a completed security review. Navigator validation was accepted. Debt Review proposes no additional action for this story, retaining TS-027/TS-028 evaluation and review gates; the Navigator accepted no additional debt action and closure without commit.
