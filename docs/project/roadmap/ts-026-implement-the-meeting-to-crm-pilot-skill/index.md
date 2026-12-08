[< Roadmap](../index.md) · [Delivery](../ds-006/index.md)

# TS-026 — Implement the meeting-to-CRM pilot skill

**Status:** 🟩 Done
**Type:** Technical Story

## Story Statement

As an independent professional using Obsidian, I want an optional conversation-capture skill that prepares an evidence-based CRM update and applies only approved changes when the host can do so safely, so I can retain commitments without repeatedly entering the same information.

## Outcome

A canonical English-language skill folder, installation guidance, review examples and local structural/fixture tests implement the accepted TS-025 contract. No plugin runtime change or three-agent compatibility certification is included.

## Acceptance Behavior

- The skill uses the selected CRM guide and selected source rather than the maintainer's global context.
- It distinguishes relationships from opportunities and commitments from suggestions; preserves pending work and sources.
- A consolidated file/field preview precedes approval; relevant changes invalidate approval.
- Unsafe or insufficient write capabilities produce preview-only behavior, not permission bypass.
- Relative bundled references resolve after copying the complete skill folder.
- Synthetic examples follow current templates; structural tests do not claim to prove agent behavior.

## Scope

Canonical skill, minimal supporting references, installation/uninstall documentation and local package/fixture tests under the approved Plan.

## Out Of Scope

Plugin/schema changes, new transaction engine, live provider evaluations, real CRM access, external messaging, proposals, publication and commits.

## Validation

Run lint, unit tests, build and package checks; review a synthetic source and proposed update. Real runtime trials remain TS-027.

## Artifacts

- [Plan](plan.md)
- [Test guide](test-guide.md)
- [Accepted contract](../ds-006/skill-contract.md)
- [Evaluation matrix](../ds-006/evaluation-scenarios.md)
- [Skill](../../../../skills/crm-capture-conversation/SKILL.md)
- [Installation](../../../../skills/README.md)
