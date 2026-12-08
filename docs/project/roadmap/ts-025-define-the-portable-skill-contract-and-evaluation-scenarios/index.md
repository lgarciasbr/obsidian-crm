[< Roadmap](../index.md) · [Delivery Story](../ds-006/index.md)

# TS-025 — Define the portable skill contract and evaluation scenarios

**Status:** 🟩 Done
**Type:** Technical Story

## Story Statement

As a maintainer of a local-first CRM for independent professionals, I want a source-grounded contract and synthetic evaluation scenarios for the meeting-to-CRM skill, so that implementation can be reviewed against explicit authority and data-integrity rules before any user records are changed.

## Outcome

An English-language skill contract and reproducible scenario matrix define one bounded workflow across Pi, Claude Code and Codex. No executable skill or runtime-support claim is delivered by this story.

## Acceptance Behavior

- The contract identifies input selection, CRM authorization, discovery, extraction, preview, approval, scoped writes and precise failure reporting.
- It cites the existing data contract, templates and generated agent guide rather than introducing a second record schema.
- Every inherited DS-006 safety requirement maps to an observable synthetic scenario with expected changes and forbidden effects.
- Installation requirements are separated by runtime, and missing capabilities or unexecuted checks remain explicitly unverified.
- Commercial research contributes source-grounded understanding and explicit unknowns; proposal generation, sharing and sales-stage automation remain out of scope.

## Scope

Author the contract and evaluation matrix linked by the Plan; review consistency with existing plugin behavior and integration boundaries.

## Out Of Scope

Skill implementation, agent execution trials, plugin changes, real CRM access, publication, commits and release.

## Validation

Review the contract and matrix, inspect local links and file diffs, and ask the Navigator to accept the documented behavior. Runtime execution belongs to TS-027.

## Artifacts

- [Plan](plan.md)
- [Test Guide](test-guide.md)
- [Skill contract](../ds-006/skill-contract.md)
- [Evaluation scenarios](../ds-006/evaluation-scenarios.md)
