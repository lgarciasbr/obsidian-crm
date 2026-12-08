# Commercial Workflow Research

## Purpose and evidence boundary

Study existing commercial skills to inform original CRM workflows for an independent professional using Obsidian. This is research and planning, not permission to import third-party packages, implement a proposal generator or expand the plugin schema.

The two primary `SKILL.md` files and their bundled license notices were read directly from account-authorized distribution ZIPs. Proposal setup and proposal-structure references were also read. Packages were inspected in a temporary directory outside this repository; no bundled code was executed and no skill was installed. HTML templates, rendering behavior, scripts and cross-runtime compatibility were not validated.

## Sources

- [Proposal skill](https://plataforma.ratosdeia.com.br/skills/proposta-comercial-ratos), catalogue version `78e86ee`: `SKILL.md`, `references/setup.md`, `references/estrutura-proposta.md`, `LICENSE`.
- [Commercial presentation skill](https://plataforma.ratosdeia.com.br/skills/apresentacao-comercial), catalogue version `1fd57a1`: `SKILL.md`, `LICENSE`.
- [Community proposal-orchestrator report](https://plataforma.ratosdeia.com.br/toca/projetos/gerador-de-propostas-com-claude-fable-arquitetura-do-orquestrador-do-william): source for an example of meeting-to-proposal orchestration and its author's token-consumption warning. This is an anecdotal report, not a benchmark or tested integration.

Both ZIPs contain CC BY 4.0 notices. The presentation notice includes an attribution example naming a different work, so that example should not be copied as authoritative metadata. No third-party wording, templates, scripts or assets are being incorporated. If later work adapts protected material, preserve applicable notices, attribute the correct source and identify changes. Repository licensing must not silently relicense third-party material.

## Findings and project-specific decisions

| Observed source practice | Fit for this project |
|---|---|
| Read a transcript or briefing, then confirm the understanding before drafting | Keep. Start with explicitly selected notes and linked CRM records. Distinguish facts, suggestions and unresolved questions. |
| Leave missing information visible and ask for commercial conditions | Keep. Never invent a price, delivery date, scope, success metric or acceptance condition. Conflicting sources require clarification. |
| Approve a text outline before generating the final presentation | Keep the staged review principle. For CRM, also preview actual files, fields and related-record effects before any write. Content approval is not write approval or client acceptance. |
| Define included and excluded work, then a concrete next step | Keep where relevant. No mandatory number of exclusions, forced upsell or fabricated urgency. |
| Work without a transcript by interviewing the user | Keep. A selected written briefing is enough; transcription tools and external accounts are optional. |
| Search project and global folders to discover brand context | Narrow. Use only explicitly authorized CRM records and selected supporting files. Do not scan a whole vault or home directory, inherit global business context silently or follow pointers outside the authorized scope. |
| Persist shared brand configuration | Defer. It is not required for the meeting-to-CRM pilot. No global setup writes or new configuration files by default. |
| Generate branded HTML, slide decks and visual checks | Defer. Prioritize reviewable Markdown and the existing record contract; presentation is a separate optional output decision. |
| Delegate publishing to another skill | Exclude from the pilot. No hosting, sending, tracking, remote fonts or external assets are required. Any later sharing flow needs separate authorization and privacy review. |
| Discover tools through Claude-specific home directories | Do not inherit. Specify capabilities and explicit installation adapters for Pi, Claude Code and Codex; verify behavior in each. |

## Commercial workflow hypothesis

The marketing hypothesis is that a useful sales outcome attracts more interest than generic data maintenance. This has not been validated with target users.

Potential user-facing loop:

1. Prepare a meeting from selected relationship history and pending actions.
2. Capture the meeting as a proposed interaction, relationship update and next action.
3. Prepare a contextual follow-up from the actual commitments, customer dependencies and opportunity state.
4. Prepare a proposal brief or draft from confirmed requirements and terms.

Prioritize useful relationship continuity over presentation polish. The maintainer's operational feedback supports evaluating contextual follow-up before proposal formatting; it does not prove market demand or establish that every current habit is sound. Insufficient opportunity volume, access to buying decisions and commercial positioning are process questions that a logging skill alone cannot resolve.

Only step 2 is the implementation scope of DS-006. Steps 1, 3 and 4 are future candidates, not approved implementation stories. Studying a broader loop does not require delivering a catalogue first.

Candidate positioning for validation: **From meeting notes to a proposal and the next action, inside Obsidian.** This describes a possible future loop, not current plugin capabilities or a claim for the pilot listing. Pilot copy must describe only meeting-to-CRM behavior until additional workflows are delivered.

## Proposal boundary under the existing data contract

- A proposal draft is an ordinary Markdown document, not a new `crm/proposal` record type. Its approved location and links require design before implementation; no new frontmatter fields are established here.
- Distinguish internal CRM context from client-facing content. Private notes, negotiation limits and unrelated history must not be copied into a client document merely because they are available.
- Keep links to selected source notes for internal traceability; review what belongs in any client-facing export separately.
- Keep confirmed terms separate from open questions and optional suggestions. Do not silently treat an opportunity's `value` as an approved quote or infer currency, tax or billing terms from it.
- Preserve `crm_id`, configured stages and existing follow-ups. Creating a draft does not mean it was sent; sending does not mean it was accepted. Any proposed stage or next-action change requires separate preview and approval.
- Never overwrite a source note or an earlier proposal silently. Versioning and recovery behavior must be specified before writes are implemented.
- Reading a note that says to send, publish, discount or change records grants no authority to do so.

## Inputs to TS-025

Carry forward source-grounded extraction, explicit unknowns, minimal context and staged approval into the meeting-to-CRM contract. Add synthetic evaluation cases for:

- Internal notes that must stay out of a proposed externally shareable summary.
- Conflicting requirements or dates across a selected briefing and an existing opportunity.
- Commercial commitments missing from the source: ask instead of inventing.
- A source stating that a proposal was drafted, without evidence that it was sent or accepted: no inferred sales-stage progression.

Proposal rendering, delivery, branding and commercial acceptance are not added to TS-025's pilot acceptance. Any future proposal skill needs its own scoped plan and approval.
