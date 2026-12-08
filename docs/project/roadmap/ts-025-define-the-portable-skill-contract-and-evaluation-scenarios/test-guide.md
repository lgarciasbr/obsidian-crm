[< Story](index.md)

# Test Guide — TS-025

## Automated Validation

After the contract and matrix are authored:
- Run `git diff --check`.
- Check local Markdown links, excluding documented template placeholders and pre-existing broken historical links.
- Compare the scenario matrix with DS-006 acceptance behaviors and verify unique scenario IDs.
- Inspect changed files for personal filesystem paths, real contact details, credentials and temporary download links. This is a targeted review, not proof that Git history is free of personal data.
- Runtime evidence must remain not run until actual trials occur in TS-027.

## E2E Decision

Not required for documentation-only TS-025. Three-runtime installation and behavioral trials remain required in TS-027; this decision does not waive them.

## Navigator Validation

Read `../ds-006/skill-contract.md` and `../ds-006/evaluation-scenarios.md` after they are authored. Walk through normal meeting extraction, conflicting identities, a rejected preview and changed files after approval.

Expected observation: concrete approved changes are distinguished from unknowns, unsafe inputs and denied actions; all scenarios are synthetic and independently evaluable.

Pass condition: accept the documented workflow and safety boundaries as the basis for TS-026.

Fail condition: missing guard, vague expected result, invented data, unverified support claim or scope expansion. Request correction rather than accepting the story.

## Validation Evidence

The approved Plan was implemented as [skill-contract.md](../ds-006/skill-contract.md) and [evaluation-scenarios.md](../ds-006/evaluation-scenarios.md). The matrix contains 31 scenarios with separate runtime evidence slots, all Not run. Data contract, generated guide, templates, integrity checks and interaction writer were inspected. Official skill-discovery documentation was checked for Pi, Claude Code and Codex; no installation or behavior trial was executed. Documentation checks are recorded at the Validation checkpoint. Navigator acceptance was recorded at the Validation checkpoint; Debt Review concluded no additional action, and the Navigator authorized closure without commit.
