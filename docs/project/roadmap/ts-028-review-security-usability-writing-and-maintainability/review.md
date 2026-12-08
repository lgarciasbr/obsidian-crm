[< Story](index.md)

# TS-028 Review — Preview-only conversation-capture skill

## Boundary

Reviewed by the implementing agent through the security-engineer, product-designer, writer and engineer lenses required by DS-006. This is not an independent audit, certification or release approval. Inputs: the public skill folder, skills/README.md, root README and CHANGELOG claims, DS-006 documents, the [early security review](../ds-006/security-review.md) and all TS-027 evidence. No model sessions were used for this review.

## Supported-scope statement (proposed for TS-029)

> The optional `crm-capture-conversation` skill reads a conversation you select and the matching CRM records, then shows a preview of the interaction, related-record updates and next action it would record. It does not write to your vault. You apply the preview yourself with the plugin's commands. Read-only behavior was evaluated on fictional CRMs in Pi 1.8.0, Claude Code 2.1.330 and Codex CLI 0.171.0 under restrictive launch profiles; other hosts, settings and models may behave differently. A cloud agent sends the selected content to its provider.

## Findings

| ID | Lens | Severity | Finding | Evidence | Disposition |
|---|---|---|---|---|---|
| SEC-01 | Security | High → resolved by scope | No shipped host enforcement for writes. | [Early review](../ds-006/security-review.md) | **Accepted by scope.** Navigator accepted preview-only; no write claim anywhere in public text. Revisit before any write support. |
| SEC-02 | Security | Medium | Approval reuse across guard restarts. | [Security fixes](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/security-fixes/results.md) | **Fixed** in TS-027 (consumed approval marker, regression test). Guard remains test-only. |
| SEC-03 | Security / privacy | Medium | Host context loaded before the skill runs; provider processing and retention outside the plugin. | skills/README.md "Before starting an agent" | **Mitigated** in onboarding. **Residual:** ordinary hosts load whatever they are configured to load; the tested profiles were deliberately restrictive. |
| SEC-04 | Security | Medium | Hostile input with write tools enabled is untested. | [Final batch](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/final-batch/results.md), [Claude batch](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/claude-records/results.md) | **Deferred.** Hostile-source previews with read tools passed in all three runtimes. Trigger: any write profile. |
| SEC-05 | Security / privacy | Low | The tracked `integrations/whatsapp-local/PLAN.md` is in Portuguese and describes the maintainer's own storage arrangement (which cloud drive holds the vault and backup). No credentials or client data. | Repository scan | **Deferred to Navigator** as an integration cleanup outside this package. Recommend removing or generalizing it before promoting the repository. |
| SEC-06 | Security | Info | Public skill folder: four Markdown files, no scripts, no `allowed-tools`, no inline shell, no private paths or credential patterns. | tests/skills.test.ts; targeted scan of the current tree | **No action.** Scan covers the working tree, not Git history. |
| USE-01 | Usability | Medium | The preview ended the workflow without telling the user how to record it, since writing is not supported. | skills/README.md before this story | **Fixed.** "First use" now points to **CRM: Log interaction**, **CRM: Set next action** and **CRM: Validate data**. Static test added. |
| USE-02 | Usability | Low | Several previews asked whether to repeat a follow-up task already present on related records. The generated guide puts the task in the interaction note; the plugin's own writer does the same and only updates fields on related records. Duplicates appear when the user had already set the same action with **Set next action**. | [Claude batch](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/claude-records/results.md) | **Accepted residual.** The skill follows the guide correctly. A guide/plugin rule for identical tasks would be a separate plugin story. |
| USE-03 | Usability | Low | Models questioned fictional 2030 dates against the system date. | Claude batch | **No action.** Fixture artifact; real meetings use real dates. |
| USE-04 | Usability | Info | Previews run roughly 400–900 words. Complete, but long for a quick capture. | All batches | **Accepted for now.** Candidate improvement: a short summary first, details after. |
| WRI-01 | Writing | Medium | Public and DS-006 text still said evaluations and review were pending, contradicting TS-027 evidence (skills/README, root README, CHANGELOG, skill contract, DS-006 status). | Pre-change text | **Fixed.** All now state preview-only and partial read-only evidence. |
| WRI-02 | Writing | Low | The skills/README status had grown into a chronological evaluation log. | Pre-change text | **Fixed.** Replaced with a scope sentence and a per-runtime table. |
| WRI-03 | Writing | Low | Existing Portuguese material in the WhatsApp integration (code comments, tests, PLAN.md). | Repository | **Deferred**, already a known DS-006 item; outside this package. |
| MNT-01 | Maintainability | Low | TS-027 evidence is 176 text files (about 0.8 MB), redacted, mostly per-case JSON. | Evidence tree | **Accepted.** Plain text, reviewable, no binaries. Do not copy it into distribution packages. |
| MNT-02 | Maintainability | Low | Controller scripts for most batches lived in disposable directories; only the Claude batch scripts are archived. Fixture snapshots exist for the Codex record batch. | Evidence tree | **Accepted residual.** Results and traces remain; exact reruns would need new controllers. |
| MNT-03 | Maintainability | Info | The skill depends at runtime on the generated guide's wording; template-derived example and instruction regressions guard drift on the skill side. | tests/skills.test.ts, tests/agent-guide.test.ts | **No action.** Any guide change should rerun skill tests and a short preview check. |

No blocking finding remains for a preview-only release.

## Residual limits for distribution

- Preview only; no write support on any host.
- Evidence is from fictional CRMs and specific restrictive profiles. Ordinary host settings, other models and newer runtime versions are untested.
- Some read-only cells stopped at subscription limits (Pi and Codex SC-11, parts of SC-27, SC-30, SC-31). Claude covered them.
- Monitoring relied on tool traces and final file hashes; it does not prove absence of every transient read or network request.
- Obsidian **CRM: Validate data** was never run by the agents; users run it after applying a preview themselves.

## Changes made in this story

- skills/README.md: scope statement, runtime table, manual-application guidance.
- README.md and CHANGELOG.md: claims aligned with evidence.
- DS-006 skill contract behavior column and DS-006 status/progress.
- tests/skills.test.ts: one new onboarding regression (failed before, passes after).
