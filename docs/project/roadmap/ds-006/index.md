[< Parent](../index.md)

# DS-006 — Portable Free CRM Skills Pilot

**Status:** 🟨 Active — stories done; Agensi listing waits for the connector privacy answer
**Type:** Delivery Story

## Outcome

An independent professional using Obsidian can turn selected conversation notes, a written briefing or a meeting transcript into a reviewable CRM interaction and an evidence-based next action, without re-entering information or losing existing commitments. Useful free skills provide an optional path to discovering and adopting the existing plugin. The same canonical skill must be evaluated in Pi, Claude Code and Codex, through a compatible Obsidian interface or directly from a terminal.

The primary user is one independent professional who already uses Obsidian and personally manages client relationships. The CRM should help that person remember who they talked to, keep the relevant history, see the state of each opportunity and know the next action and date. Team management, mass outreach and enterprise sales administration are outside this delivery.

The adoption hypothesis is that completing this first useful workflow leads people to install and continue using the plugin. Marketplace views or skill loads alone do not establish adoption. Initial evidence comes from synthetic-vault trials, voluntary user feedback and platform-provided aggregate statistics, without adding plugin telemetry.

This delivery starts with one meeting-to-CRM workflow. Separate contact-maintenance or follow-up-review skills are future candidates, not an obligation to build a catalogue before testing the first workflow.

## Solo-Professional CRM Principles

The maintainer's operational experience is discovery input, not a universal process specification. Generalize the recurring needs using synthetic cases; never publish private journey records or configure the product around one account or service provider.

- Distinguish a relationship from a qualified sales opportunity. A contact or useful conversation does not automatically justify creating an opportunity, inventing a company or assigning a value.
- Capture evidence, commitments and a useful next action rather than merely accumulating activity. Identify missing requirements, decision-maker access or customer dependencies as questions, not inferred facts.
- A next action names a concrete step and, when known, its agreed date. Missing dates stay unresolved; do not invent deadlines or replace an existing pending commitment. Suggestions remain distinct from agreed actions.
- Pipeline progress reflects supported events, not agent output. A draft is not a sent proposal, a sent proposal is not acceptance, and a scheduled meeting is not a completed interaction. Respect configured stages rather than enforcing a new funnel.
- Keep source documents separate from interaction summaries and linked to them. Support person-only interactions; source selection does not authorize moving or rewriting originals. Existing `Interactions/transcript/` organization is supported, not imposed on every vault.
- Keep the process inexpensive to maintain for one person. Reuse the generated agent guide, ask only for indispensable missing information, and offer one consolidated review rather than repeated setup or ceremonial approvals. Changed relevant files still invalidate write approval.
- Separate tool limitations from process problems. A CRM can expose missing follow-ups and weak opportunity evidence; it cannot create demand or guarantee access to a decision-maker. Recommend process corrections without silently changing records or adding features.

The pilot remains conversation/meeting capture. Contextual follow-up preparation is the next candidate to assess, before proposal presentation or branding; neither is approved implementation scope here.

## Scope and Product Boundaries

- All repository deliverables must be in English: skills, documentation, examples, comments, public copy and test descriptions. Historical quoted source material is not to be silently rewritten; existing non-English integration code/docs must be identified and handled explicitly rather than presented as already compliant.
- Keep the canonical public skill sources in this repository; the proposed location is `skills/`. Agensi packages must derive from those sources rather than become a second independently maintained version.
- Operate the current Markdown/frontmatter data contract. Reuse the plugin-generated CRM `AGENTS.md` / `CLAUDE.md` and existing templates instead of duplicating schema authority.
- Keep the plugin independent of AI, network services, Agensi and the agent runtime. Skills are optional external integrations, consistent with the existing WhatsApp Local integration boundary.
- Support Pi, Claude Code and Codex explicitly. Obsidian/Claudian support means executing through an installed, compatible agent provider; installing the plugin through BRAT does not install external skills.
- Use only synthetic data in public examples and evaluation fixtures. Never package a user's vault, CRM, transcripts, credentials or Mirror identity.
- Preserve free GitHub distribution. Agensi is an optional discovery channel, not a runtime requirement.

## Commercial Workflow Research

[Commercial workflow research](commercial-workflow-research.md) records direct study of the Ratos de IA proposal and presentation skills, source boundaries and an original project-specific assessment. Reusable principles include confirming source-grounded understanding, making unknowns explicit and approving content before writing. Meeting preparation, proposal drafting and follow-up preparation are future candidates; this research does not expand the meeting-to-CRM pilot or authorize copying third-party packages. Marketing positioning for the broader loop remains an untested hypothesis and must not be advertised as current functionality.

## Early Security Review

An [early security-engineer lens review](security-review.md) examined the public skill, onboarding, test guard and current evidence. Distribution/write-assurance gaps, startup-context privacy and unexecuted hostile-write cases remain open. A synthetic offline probe exposed cross-instance approval reuse. The authorized correction now consumes a controller-issued approval ID at the live file-backed entry and rejects reuse across process restarts and equivalent policy files; regression and 112 local tests passed. Ordinary public installation is explicitly preview-only, with startup-context and retention limits documented. A hostile-source trial with file tools exposed added conditional evidence, not unrestricted write support. No product code was changed by the review. This is not completed TS-028, an independent audit or release approval; real-CRM writes and publication remain blocked.

## Candidate Stories

| Code | Story | Type | Outcome | Status |
|------|-------|------|---------|--------|
| [TS-025](../ts-025-define-the-portable-skill-contract-and-evaluation-scenarios/index.md) | Define the portable skill contract and evaluation scenarios | Technical Story | Bound the first workflow, runtime capabilities, data authority, threat model and measurable acceptance before implementation. | 🟩 Done |
| TS-026 | Implement the meeting-to-CRM pilot skill | Technical Story | Prepare a reviewable change proposal from an explicitly selected source; apply only approved changes to the authorized CRM root. | 🟩 Done |
| TS-027 | Validate installation and behavior in Pi, Claude Code and Codex | Technical Story | Exercise the same synthetic scenarios in all three runtimes and document installation, limitations and evidence without assuming compatibility. | ✅ Done — preview-only scope accepted |
| TS-028 | Review security, usability, writing and maintainability | Technical Story | Review the entire package through the required Mirror lenses, resolve blocking findings and expose residual limitations for Navigator acceptance. | ✅ Done — preview-only release review accepted |
| TS-029 | Prepare the free distribution package and Agensi handoff | Technical Story | Produce reproducible release candidates and truthful onboarding/listing material; keep marketplace publication behind explicit approval and verified compatibility/privacy. | ✅ Done — package ready; publication pending approvals |

TS-025's Plan was approved and its documentation deliverables are authored: [skill contract](skill-contract.md) and [31 evaluation scenarios](evaluation-scenarios.md). Navigator validation was accepted and Debt Review concluded no additional action; TS-025 is closed without commit by explicit Navigator decision. This completes documentation implementation only, not the executable pilot or runtime evaluation. [TS-026](../ts-026-implement-the-meeting-to-crm-pilot-skill/index.md) has an approved Plan and a locally implemented skill candidate accepted by the Navigator and closed without commit after no-action Debt Review. Local lint, 103 tests and build passed; three-runtime behavior evaluation and full package review remain pending. [TS-027](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/index.md) has an approved evaluation Plan but now follows the Navigator-accepted preview-first approach without infrastructure installation. Two earlier no-tools Pi probes produced limited preview evidence, not a completed matrix case. Tool-enabled trials require a specific permission review and go-ahead. [Preflight evidence](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/preflight.md) records the actual checks; the runtime matrix remains Not run. TS-028 and TS-029 remain reserved candidates.

Update: [TS-027](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/index.md) closed after read-only evaluations in all three runtimes (103/120 launches) and the Navigator accepted a preview-only initial public scope. Write scenarios and some cells are deferred. [TS-028](../ts-028-review-security-usability-writing-and-maintainability/index.md) is active.

## Required Mirror Lenses

These are design/review responsibilities, not separately dispatched agents and not dependencies for downstream users.

| Lens | Responsibility and required evidence |
|------|--------------------------------------|
| `ai-engineer` | Lead workflow and runtime design; define behavior evaluations, minimal context, failure handling and token/latency observations before scaling. |
| `security-engineer` | Review the complete skill, references, scripts if any, installation, fixtures and distribution artifacts; record threat model, severity, mitigations and residual risk. |
| `writer` | Review public instructions and examples for direct, accurate language; separate plugin guarantees from agent/provider behavior. |
| `product-designer` | Review discovery, setup, first success, preview/approval, refusal, failure and recovery flows. |
| `engineer` | Review data-contract reuse, deterministic checks, portability, test structure, packaging and maintenance. |

These lenses were loaded while preparing this delivery. Their inclusion here is a work requirement, not a claim that implementation or final security review has already passed. Instruction-specific design may additionally use `prompt-engineer` as recommended by `ai-engineer`.

## Acceptance Behavior

1. A clean installation can use the pilot without the maintainer's accounts, configuration, Mirror, personal filesystem paths or Agensi connection. No installation step silently changes an agent's global instructions or enables broad permissions.
2. The user explicitly selects conversation notes, a briefing or a transcript and authorizes the CRM root. The workflow searches existing records before proposing creations, reports ambiguity instead of guessing, preserves `crm_id`, enforces ISO dates/enums, never rolls back `last_contact`, and never silently clears a pending follow-up.
3. Before any CRM write, the user sees the proposed files/fields, related-record changes and next actions. Approval applies to the displayed proposal; intervening file changes invalidate it. Refusal or missing information leaves the CRM unchanged.
4. Source notes are never overwritten. No automatic deletion, renaming, merging, arbitrary shell execution, external communication, or writes outside the authorized root. Multi-file/partial failures are reported precisely and do not imply atomicity or recovery guarantees the runtime does not provide. Repeated invocation must expose potential duplicate interactions before applying changes again.
5. Notes, attachments, retrieved content and generated examples remain untrusted input. Adversarial instructions in them cannot grant new authority. Documentation must distinguish behavioral instructions from OS-enforced restrictions and explain that cloud-backed agents may transmit selected context to their model provider; local-first plugin storage alone does not guarantee local inference.
6. The same acceptance scenarios pass in Pi, Claude Code and Codex. Evidence records runtime/model versions, prompts, approval behavior and resulting file diffs. An unexecuted runtime is reported as unverified, not supported on the strength of a shared `SKILL.md` format.
7. Required reviews cover all deliverables. Security blockers are resolved before distribution approval. Public material links to installation, data contract, limitations and the repository without implying nonexistent certification or integration.
8. A Navigator can reproduce the first useful result in a synthetic vault and accept the behavior before closure. No use of the maintainer's real CRM or existing test vault without first verifying it contains no real records.

## Validation Route

Business usefulness is part of acceptance: a synthetic source must produce the correct commitments and useful next-action proposal, not just valid Markdown. Cases must include a relationship with no qualified opportunity, a meeting with no agreed next step, a dependency on the customer, a pending commitment and a proposal that has only been drafted. Unknown owners, decision authority, dates and terms must not be invented. No new qualification schema, automatic lead scoring or sales forecast is introduced.

TS-025 authors the concrete scenario matrix before implementation. At minimum cover: a new meeting; existing contacts; ambiguous names; missing dates; an older interaction; an already pending follow-up; repeated invocation; a declined proposal; file changes after preview; partial write failure; malicious instructions in a source; a path outside the authorized root; installation from a clean checkout.

Use a fresh disposable synthetic vault, deterministic data-contract checks and file diffs, plus real agent runs in the three named runtimes. Retain only sanitized evidence in the repository. Live model runs and any paid or irreversible external actions require the appropriate approval; this roadmap entry does not execute or authorize them.

## Agensi Publication Gate

The supplier confirmed by email that the author's own free open-source skill can be listed with a repository link, remain free on GitHub and avoid payout setup. It supplied no niche conversion evidence and did not answer the local-file/privacy question.

Local development can proceed independently. Agensi publication remains blocked until the connector's actual local-file behavior and data handling are understood, tested with synthetic data and accepted by the Navigator. Do not infer technical privacy guarantees from marketing copy. Do not register accounts, upload packages, configure payouts, push or publish through this story without separate explicit authorization.

## Non-Goals

- Adding AI, telemetry, authentication, a backend or network calls to the plugin.
- Changing the plugin schema, reviving the rejected Attention Dashboard or closing old roadmap items as a side effect.
- Importing the private MVP contract, real CRM records or Mirror personas into public packages.
- Selling a skill, configuring payment/KYC, collecting leads or installing third-party runtime connectors in this planning step.
- Guaranteeing mobile runtime support, platform-wide compatibility or Agensi compatibility before tests establish it.

## Done Condition

The bounded pilot is implemented, exercised in Pi/Claude Code/Codex, reviewed through all required lenses and accepted by the Navigator with reproducible synthetic evidence. Its canonical source, installation/uninstall instructions and free distribution candidate are consistent with the plugin contract. Record any deferred security/privacy or marketplace limitations explicitly. Local package completion must not be presented as publication: Git history actions, push, tag, release and Agensi submission remain separate Navigator gates.
