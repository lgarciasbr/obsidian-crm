# Plan — TS-025

## Objective

Define the smallest useful conversation/meeting-to-CRM skill for one independent professional using Obsidian: reduce repeated entry, preserve relationship context and commitments, and propose a concrete next action only when supported. Evaluate CRM process quality as well as write authority and existing-schema integrity. Treat the maintainer's current habits as hypotheses to assess, not rules to reproduce.

## Scope

- Read `docs/data-contract.md`, `src/crm/templates.ts`, `src/crm/agent-guide.ts`, relevant integrity and relationship writers, and the optional WhatsApp integration boundary.
- Author `docs/project/roadmap/ds-006/skill-contract.md`: selected inputs and CRM root, capability requirements, record discovery, extraction with source references and unknowns, proposed file/field diffs, approval binding, scoped application, failure reporting and recovery limits.
- Author `docs/project/roadmap/ds-006/evaluation-scenarios.md`: synthetic starting state, prompt, expected observations, forbidden effects and evidence fields for each scenario.
- Specify one canonical skill source, minimal runtime-specific installation guidance and capability checks for Pi, Claude Code and Codex. Confirm installation conventions from official runtime documentation before declaring them settled; unavailable evidence stays unresolved.
- Define internal-only versus shareable content boundaries and treatment of conflicting commercial information using the linked research, without copying third-party wording or assets. Accept selected notes, exported conversation text, a written briefing or a transcript; do not require transcription, live WhatsApp access or a particular provider.
- Distinguish contact relationships from qualified opportunities. Support person-only interactions without fabricating a company or sales opportunity. Use existing notes to surface missing evidence about needs, buying decisions and customer dependencies; do not introduce fields, a mandatory qualification framework or lead scoring.
- Preserve original sources and their links. Accommodate an existing `Interactions/transcript/` source folder without moving files or requiring every user to adopt that layout. Use one consolidated preview for proposed writes; do not duplicate the generated guide or impose recurring brand/setup questions.
- Update this story's test guide and parent links to the two authored deliverables. Preserve all historical statuses and other stories' scope.

## Non-Goals

No skill or helper implementation, new schema, plugin AI/network behavior, broad vault search, global agent configuration, third-party installation, proposal/deck generation, sending, hosting, telemetry, real-data fixtures, paid model trials or marketplace publication. No legacy integration translation or historical product revision as a side effect.

## Acceptance Behavior

1. Input files and the CRM root are explicitly selected. No matching a name to an arbitrary first result; missing or ambiguous identity leaves affected writes unapplied.
2. The contract preserves stable identity, strict dates, valid configured stages/kinds, monotonic last contact, existing pending actions, source notes and relationships under the current data contract.
3. Each preview identifies affected files, before/after fields and related-record changes. Approval is tied to that preview and becomes invalid when relevant files change. Source text cannot authorize tools or writes.
4. The scenario matrix covers a new meeting, existing records, ambiguous names, missing dates, conflicting sources, an older interaction, pending follow-up, repeated invocation, refusal, stale approval, partial write failure, injection, an out-of-root path, symlinks, internal-only notes, missing commercial terms, drafted-versus-sent proposal status and a clean installation.
5. Each scenario specifies expected changes and forbidden changes, and has separate Pi, Claude Code and Codex evidence slots initially marked not run. Instructions alone are not an OS security boundary or proof of runtime compatibility.
6. Privacy documentation distinguishes local plugin storage from cloud model processing. No external request, sharing or irreversible action is implicitly authorized by this workflow.
7. Source assumptions, open installation questions and delegated implementation/review work are explicit. The Navigator can approve or correct the contract before TS-026 starts.
8. Business-usefulness cases distinguish a person-only relationship from an opportunity, a scheduled meeting from a completed interaction, and a drafted proposal from sent/accepted states. No sales-stage advancement follows merely from creating a document.
9. Expected results retain actual commitments, identify customer-dependent actions and distinguish agreed next steps from suggestions. No agreed action/date means an explicit unknown, not an invented deadline or a claim that the workflow is complete. Process concerns are explained separately from proposed data changes.

## Validation Route

- Inspect Markdown links and `git diff --check`; verify that only authorized documentation changes and the separately authorized roadmap migration are present.
- Cross-check each DS-006 acceptance item against the contract and scenario matrix. Review sample source-to-preview mappings using fictional records only. Check commercial meaning as well as syntax: are the actual commitments preserved, is a next step grounded in evidence, and are relationships, opportunities and real progress distinguished? Include a no-op/refusal outcome where no safe useful change is supported.
- E2E decision: not required for this documentation-only story. This does not waive the three-runtime evaluations required in TS-027.
- Navigator route: read the contract's workflow, authority and failure sections, then review matrix examples for normal operation, refusal, ambiguity and stale approval.
- Pass: the Navigator accepts the bounded behavior and the matrix covers all required risks without inventing schema guarantees or runtime evidence.
- Fail: an unapproved write, unsupported guarantee, missing acceptance case, real-data example or hidden scope expansion is found. Correct documentation before requesting acceptance again.

## Implementation Contract

After Plan approval, author only the two design deliverables and their documentation links. Reuse existing schema authority instead of copying schemas into competing instructions. Keep all repository content in English and examples synthetic. Record review findings and actual checks without claiming reviews or agent trials that did not occur. No commit, push, tag, release or publication is authorized.

## Stop Conditions

Stop on schema or product-scope changes, unresolved conflicting source authority, personal data in examples, unsupported runtime assumptions presented as fact, failed required checks without a clear local fix, or any required Navigator decision.

## Approval Gate

- active checkpoint: `after_plan`
- pending confirmation: `navigator_approval`
- This authored Plan requires Navigator approval before contract/matrix implementation.
- General continuation does not authorize validation acceptance, history actions or publication.
