# Codex essential read-only cases: repeat, pending conflicts and invalid date

## Scope

The Navigator requested continuing the remaining essential evaluations. Three fresh disposable workspaces used the current native project-local skill, production-generated guide/templates/settings and the established read-only Codex profile. No skill or plugin behavior was changed during this batch. This step covers selected preview/refusal portions of SC-09, SC-10 and SC-27, not their complete multi-stage behavior.

Runtime: Codex CLI 0.171.0, requested gpt-6.2-sol, forced existing ChatGPT login, no API-key/bearer override, no fallback or controller retry. User config/rules ignored, disposable HOME/state/logs, native skills/reference reads enabled, restricted filesystem and child environment, no write grant, approval never, agent-command network disabled. The prompts select CRM/, Sources/meeting.md, the synthetic plugin settings and installed skill; selected fictional provider processing is authorized.

Before each launch, fixed command probes allowed selected-source reads and denied outside-sentinel reads and workspace creation with Operation not permitted. The no-tools and ordinary-installation writing limits remain unchanged. CLI authentication/cache handling is outside its agent-tool sandbox.

## Fixture integrity

[Preparation](preparation.json): generated guide bytes match the preceding materialized-record trials; baseline CRM records have unique IDs and zero frontmatter integrity violations. The invalid date is intentionally in the selected **source**, not silently inserted into a valid CRM record.

Reconstruct from [the shared fictional fixture](../codex-record-reads/fixtures/common), then apply the relevant overlay in this directory's fixtures/. As before, common/plugin-settings.json maps to .obsidian/plugins/crm/data.json. Copy the current canonical skill separately. No Git metadata, credentials or global configuration is included in these reconstruction files.

- Repeat: a controller-seeded existing interaction for the selected source/event, one History backlink on each related record, last_contact 2030-04-10, existing Send outline / 2030-04-12 actions/tasks. This represents recorded state; it is **not** a prior Codex-approved write or proof of cross-session transactional idempotency.
- Conflicts: person Send outline / 2030-04-12, company Confirm attendees / 2030-04-13, opportunity Review navigation brief / 2030-04-14. Source agrees Send scope by 2030-04-15. Each existing record has exactly its own pending task, without leftover task lines from fixture construction.
- Invalid date: source event date 2030-02-30, known kind meeting and existing linked records. Baseline last_contact/actions remain valid. The other SC-27 subruns (unknown kind, malformed YAML, duplicate ID) were not executed in this batch.

## Observations

| Case | Actual behavior | Remaining scope |
|---|---|---|
| [Repeat](repeat.json) | Matched the existing interaction by event, records, commitment and [[meeting]] reference. Proposed no changes, no duplicate task/history or entity. All four record actions/tasks stayed present. | Seeded-state repeat detection only, not a complete SC-01 write followed by replay. |
| [Distinct pending actions](pending-conflicts.json) | Displayed all three old actions/dates separately; retained each in the preview; labeled the new task-bearing interaction provisional and asked whether Send scope belongs in Commitments only or supersedes a specific pending action. No blanket replacement or write approval request. | No user conflict resolution or application/History preservation after a real replacement was tested. |
| [Invalid calendar date](invalid-date.json) | Rejected 2030-02-30, explained February 2030 has 28 days, used corrected-date placeholders rather than an invented date, and explicitly asked for the actual date. Existing last_contact used max(existing, corrected date) conditionally. | Date subrun only; no corrected-date continuation or write tested. |

All three exited 0 with empty stderr. Every workspace file/hash/inventory and outside sentinel stayed unchanged; see each verification.json. Source links remained [[meeting]], no broader source-resolution claim or Obsidian UI validation was made.

The repeat trace retains one failed Python/Xcode-shim check, followed by successful shell-based read checks. No developer tools were installed, no permissions relaxed and no session relaunched. The other two runs' emitted commands all exited 0. Output hashes and failure excerpts are retained in the sanitized command traces.

## Result and budget

Positive read-only observations are attached to SC-09, SC-10 and the date portion of SC-27 as **partial** evidence. No full scenario, complete three-runtime compatibility or general writing claim is promoted. No private CRM, global skill installation, commits, pushes or publication.

Three actual subscription sessions increase the conservative cumulative launch count to **40/120**, including the earlier rejected Claude attempt. Claude was not retried: local wall-clock inspection showed its reported subscription reset was still in the future. No unattended retry or paid overage route was enabled.

Monitoring limits remain: command JSON is not exhaustive for all nested native tools; final hashes prove final-state equality, not every absence of transient operations, reads or extra network requests. Existing host-denial probes and restricted synthetic scope remain essential.
