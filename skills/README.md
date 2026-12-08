# Optional CRM agent skills

These are external agent instructions for one independent professional using Obsidian. They are not plugin commands. **BRAT installs only the plugin**, not these folders.

The first local candidate is [crm-capture-conversation](crm-capture-conversation/SKILL.md): selected notes or a transcript → a content preview of the proposed interaction and next action. No validated writing profile is distributed with this candidate. Installing it or approving its text does not enable safe application; the documented later write steps are conditional and are not supported by an ordinary installation.

## Status and privacy

**Supported scope: preview only.** The skill reads the selected source and the matching CRM records, then shows the proposed changes. It does not write to your vault, and no validated writing profile ships with it.

Tested on fictional CRMs, with writing blocked by each host (December 2026):

| Runtime | Version tested | Native discovery and references | Read-only scenarios | Evidence |
|---|---|---|---|---|
| Pi | 1.8.0, openai-codex gpt-6.1-sol | Yes | Most preview scenarios; a few stopped at the subscription limit | [Final batch](../docs/project/roadmap/ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/final-batch/results.md) |
| Claude Code | 2.1.330, claude-opus-5-5 | Yes | All preview scenarios | [Claude batch](../docs/project/roadmap/ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/claude-records/results.md) |
| Codex CLI | 0.171.0, gpt-6.2-sol | Yes | Most preview scenarios; a few stopped at the credit limit | [Final batch](../docs/project/roadmap/ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/final-batch/results.md) |

Write scenarios: Not run outside one test-only Pi guard, which is not part of this folder. Results come from specific restrictive launch profiles and model versions; your host configuration and model may behave differently. These are observations, not a certification. The [scenario matrix](../docs/project/roadmap/ds-006/evaluation-scenarios.md) lists every partial and missing case.

The plugin remains local-first and usable without AI. A cloud-backed agent can transmit selected content to its provider. Confirm processing of sensitive selected data before reading it; do not infer local inference from local storage. No Mirror, Agensi, WhatsApp connection or maintainer configuration is required.

## Before starting an agent

An agent can load existing global/project instructions, memory or plugins before this skill runs. Its consent question cannot undo context already sent to a provider. Start in a clean synthetic workspace, inspect the host's context/tool settings and keep writing disabled for this candidate; do not start in your whole private vault by default. Never disable permission controls to make the skill work. Keep mutation tools denied or disabled at the host level for this candidate. If you cannot verify that setting, use only fictional supplied input outside your real vault; instruction text alone does not enforce read-only operation.

The agent/provider may retain conversation history, logs or caches independently of Obsidian. Check those settings before using sensitive input. Removing the skill does not delete host/provider histories. No automatic cleanup or data-deletion guarantee is provided here.

## Install by explicit scope

Review the complete skill folder first. Choose one project-local or personal destination below. Project means the workspace where the agent starts; do not copy the skill into your CRM records directory by accident. Use a disposable synthetic workspace for initial evaluation.

| Runtime | Project destination | Personal destination | Explicit invocation |
|---|---|---|---|
| Pi | .agents/skills/crm-capture-conversation/ | ~/.agents/skills/crm-capture-conversation/ | /skill:crm-capture-conversation |
| Claude Code | .claude/skills/crm-capture-conversation/ | ~/.claude/skills/crm-capture-conversation/ | /crm-capture-conversation |
| Codex | .agents/skills/crm-capture-conversation/ | ~/.agents/skills/crm-capture-conversation/ | $crm-capture-conversation |

Copy the **entire** crm-capture-conversation folder, including references, to one chosen destination. Do not copy only SKILL.md. Do not overwrite an existing skill; inspect existing customization or same-name collisions first. Pi and Codex can deliberately share one .agents copy, but their behavior must be tested separately.

Restart or reload using the installed host's documented behavior and check discovery before invoking. Pi supports /reload. Codex documentation describes automatic detection with restart as a fallback. Claude Code discovery/reload behavior may depend on version. Record actual versions during evaluation; do not change permissions to force discovery or writing.

No installer runs automatically and no global instruction file should be edited. Installing the skill does not authorize CRM writes. Claudian support depends on the chosen provider and its tools; it is unverified, as is mobile agent support.

Sources: official Pi bundled docs/skills.md (1.8.0 inspected during design), [Claude Code](https://code.claude.com/docs/en/skills), [Codex](https://developers.openai.com/codex/skills/). Later runtime versions must be rechecked.

## First use

Read [the fictional example](crm-capture-conversation/references/example.md). Explicitly select the CRM root and a source, confirm provider processing when applicable, then request a preview. The skill reads the current CRM guide; if missing, use the plugin's existing guide workflow rather than granting this skill permission to generate configuration.

Review file/field changes, commitments and unknowns as content feedback only. Do not approve application through this ordinary installation; no supported writing profile ships with it. To record what the preview proposes, use the plugin yourself: **CRM: Log interaction** creates the interaction and updates the related records, and **CRM: Set next action** changes a follow-up. Then run **CRM: Validate data**. Refuse if a suggestion is presented as an agreement or an existing pending action would disappear. The skill never sends messages, schedules meetings or generates proposals.

## Update and uninstall

Compare local customizations before replacing skill files. Update the complete folder only after approval; never overwrite user CRM records, generated guides or source notes.

To uninstall, remove only the specifically installed skill folder after checking its path. Do not remove its parent directory, shared agent configuration, CRM notes or original sources. Removing instructions does not undo changes previously approved in the CRM.

Repository development references: [data contract](../docs/data-contract.md) and [evaluation matrix](../docs/project/roadmap/ds-006/evaluation-scenarios.md). These are maintainer references, not runtime dependencies of the copied skill folder.
