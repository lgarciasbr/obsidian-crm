# Plan — TS-029

## Objective

Produce a reproducible free package of the preview-only skill and truthful listing and onboarding material for GitHub and Agensi, with publication left behind explicit Navigator approval.

## Scope

- **Package script.** A small Node script (scripts/package-skill.mjs) that builds dist-skills/crm-capture-conversation-<plugin version>.zip from skills/crm-capture-conversation/ plus LICENSE, with fixed file order and timestamps so the same sources give the same bytes. dist-skills/ is ignored by Git.
- **Package test.** tests/skills.test.ts checks the archive contents: SKILL.md, both references and LICENSE only; no paths outside the folder, no dotfiles, no evidence or test files.
- **Listing text.** docs/project/roadmap/ts-029-.../listing.md with a short and a long description, the supported-scope statement, install steps per runtime, privacy note and the limits from the TS-028 review. Written for an Agensi listing and the GitHub release notes.
- **Handoff draft.** handoff.md: an English draft reply to the existing Agensi contact proposing the free, non-exclusive listing that links to the repository, with the listing text attached. Draft only; the Navigator sends it if approved.
- **Prerequisite check.** Record the decision on review finding SEC-05 (integrations/whatsapp-local/PLAN.md) before any public promotion: remove, generalize, or accept. This story only records the decision unless the Navigator asks for the change.

## Non-Goals

No push, tag, GitHub release, release-workflow change, Agensi upload, message sending, marketplace account setup, payment or pricing. No plugin source change, no new skill behavior, no new model evaluation.

## Acceptance Behavior

- Running the script twice gives identical ZIP hashes.
- The archive test passes and fails if an extra file is added to the skill folder.
- Listing and handoff text match the TS-028 statement and residual limits; no "supports writing", "secure" or "compatible with all agents" style claims.
- The current Agensi terms and any upload requirements are checked from the existing thread before the handoff is finalized; unknown requirements are listed as questions, not guessed.

## Validation Route

- Automated: npm test (including the archive test), npm run lint, npm run build, git diff --check, reproducibility check (two builds, same SHA-256).
- Manual: unzip into a disposable folder and confirm the three-file skill plus LICENSE; compare listing text against review.md.
- E2E: not required; the package bytes equal the evaluated skill files, which the test confirms by hash.
- Navigator: read listing.md and handoff.md, inspect the ZIP file list.

## Implementation Contract

- Red/green: write the archive test first, then the script.
- Use only Node built-ins (zlib) for the ZIP; no new dependency.
- Read the Agensi thread through the existing connector read-only; do not reply, label or mark as read.
- Commit locally only after Navigator acceptance; never git add .

## Stop Conditions

A new dependency would be needed, Agensi requires terms or data the Navigator has not approved, a claim cannot be supported by evidence, or any outward action would be required to continue.

## Approval Gate

Implementation stays blocked until the Navigator approves this Plan.
