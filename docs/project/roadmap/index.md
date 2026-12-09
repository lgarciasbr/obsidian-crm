# Obsidian CRM Roadmap

## Source of Truth

This roadmap derives from the MVP contract:

`MVP.md` (private product contract, outside this repository)

Rules:

- Read `MVP.md` before planning or implementation.
- Do not expand v0.1 beyond the MVP contract.
- New ideas become future Change Requests or explicit out-of-scope notes.
- v0.1 remains local-first, no network, no telemetry, no AI, no backend.
- Core loop: register interaction → update relationship → create next action → show it on the dashboard.

## Delivery Stories

| Code | Delivery Story | Outcome | Status |
|------|----------------|---------|--------|
| DS-001 | Bootstrap Obsidian plugin foundation | A loadable Obsidian plugin project exists in this repository, with manifest/build/docs aligned to MVP constraints. | 🟩 Done |
| DS-002 | Data foundation for CRM entities | The plugin can create and read people, companies, and opportunities as Markdown/frontmatter records. | 🟩 Done |
| DS-003 | Interaction loop and follow-up | The plugin can log interactions, update related records when possible, and create Markdown follow-up tasks. | 🟩 Done |
| DS-004 | Value surfaces | The plugin exposes the Opportunity Pipeline as the primary visual surface (Attention Dashboard was built, then rejected and removed). | 🟩 Done |
| DS-005 | Community-ready hardening | The plugin is documented, privacy-safe, manually installable, tested where practical, and ready for release review. | 🟨 Implementation complete; manual validation pending |
| [DS-006](ds-006/index.md) | Portable free CRM skills pilot | A free meeting-to-CRM skill brings users to the existing plugin, with verified Pi, Claude Code and Codex behavior and explicit security/publication gates. | 🟡 Planned |

## Story Index

| Code | Story | Delivery Story | Status |
|------|-------|----------------|--------|
| TS-001 | Create loadable plugin scaffold | DS-001 | 🟩 Done |
| TS-002 | Add settings and CRM folder foundation | DS-002 | 🟩 Done |
| TS-003 | Create person/company/opportunity records | DS-002 | 🟩 Done |
| TS-004 | Modularize data foundation code | DS-002 | 🟩 Done |
| TS-005 | Read CRM records and resolve entity links | DS-002 | 🟩 Done |
| TS-006 | Select or create related entities | DS-002 | 🟩 Done |
| TS-007 | Create interaction notes | DS-003 | 🟩 Done |
| TS-008 | Update related entity follow-up metadata | DS-003 | 🟩 Done |
| TS-009 | Generate Markdown follow-up tasks | DS-003 | 🟩 Done |
| TS-010 | Build Attention Dashboard (later removed by TS-014) | DS-004 | 🟩 Done |
| TS-011 | Build simple Opportunity Pipeline | DS-004 | 🟩 Done |
| TS-012 | Polish CRM creation modals | DS-004 | 🟩 Done |
| TS-013 | Kanban-style pipeline editing | DS-004 | 🟩 Done |
| TS-014 | Remove dashboard and implement Set next action | DS-004 | 🟩 Done (closed without manual validation) |
| TS-015 | Pipeline creation flow and formatting defaults | DS-004 | 🟩 Done |
| TS-016 | Markdown body relationship sync | DS-003 | 🟩 Done |
| TS-017 | CRM Home with tabs | DS-004 | 🟩 Done (baseline) |
| TS-018 | English UI and "CRM" display name | — (post-baseline) | 🟩 Done |
| TS-019 | Clean slate: plugin id `crm`, no compatibility layer | — (post-baseline) | 🟩 Done |
| TS-020 | Reliable relationship references | — (post-baseline) | 🟩 Done |
| TS-021 | Commands, settings and test coverage review | — (post-baseline) | 🟩 Done |
| TS-022 | Agent guide in the CRM folder | — (post-baseline) | 🟩 Done |
| TS-023 | Manual card order in the pipeline | — (post-baseline) | 🟩 Done |
| TS-024 | Opportunity name follows the file name | — (post-baseline) | 🟩 Done |
| TS-025 | Define the portable skill contract and evaluation scenarios | [DS-006](ds-006/index.md) | 🟩 Done |
| TS-026 | Implement the meeting-to-CRM pilot skill | [DS-006](ds-006/index.md) | 🟩 Done |
| TS-027 | Validate installation and behavior in Pi, Claude Code and Codex | [DS-006](ds-006/index.md) | ✅ Done — preview-only scope accepted |
| TS-028 | Review security, usability, writing and maintainability | [DS-006](ds-006/index.md) | ✅ Done — preview-only release review accepted |
| TS-029 | Prepare the free distribution package and Agensi handoff | [DS-006](ds-006/index.md) | ✅ Done — package ready; publication pending approvals |

## Optional Agent Skills Delivery

DS-006 is an explicit extension outside the original v0.1 plugin scope: it adds optional external skills, not AI functionality inside the plugin. The current [data contract](../../data-contract.md), generated agent guide and documented post-baseline product decisions govern the records these skills may propose or change. The private MVP's original UI examples are historical and must not revive features later rejected in this roadmap.

Its five candidate child codes are reserved here. [TS-025](ts-025-define-the-portable-skill-contract-and-evaluation-scenarios/index.md) has an approved Plan and validated contract/scenario deliverables and is closed without commit by Navigator decision; TS-026 has a validated local instruction-only candidate and is closed without commit, while runtime evaluation remains unexecuted. Start with a bounded meeting-to-CRM workflow, then use evidence to decide whether additional standalone skills are warranted. Existing DS-005 validation and deferred debt are unchanged. Agensi publication is a separate, privacy-gated action requiring Navigator approval.

## Baseline — 2026-10-05

Everything above was closed by Navigator decision as the v0.1 baseline. New work starts from here as new stories; DS-005 is the next Delivery Story. Known open items carried forward:

- TD-001 (deferred debt): next action comes only from opportunity frontmatter.
- TS-014 and TS-017 were closed without manual Navigator validation.

## Hardening — 0.3.0 candidate

See [the audit remediation record](hardening-0.3.0.md) for implemented phases, automated checks, deliberate exclusions and release gates. No tag or release is authorized before Navigator validation.

## v0.1 Non-goals

- AI features.
- Network calls.
- Telemetry or analytics.
- Backend, login, or sync service.
- Email, WhatsApp, or calendar integrations.
- CSV import.
- Custom fields.
- Multiple pipelines.
- Financial reports or sales forecasting.
- Required drag-and-drop pipeline behavior.
