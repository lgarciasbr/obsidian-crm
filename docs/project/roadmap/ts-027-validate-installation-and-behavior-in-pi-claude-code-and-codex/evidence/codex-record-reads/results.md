# Codex: materialized fictional CRM, read-only previews

## Setup and scope

The Navigator requested moving from native loading to actual fictional CRM files and a generated plugin guide, with writes still blocked. Three independent disposable Git workspaces used the same native project-local skill. No Claude retry, real-vault access, commit, publication, infrastructure installation or billing-route change.

Fixtures use compiled current plugin functions and its test-only FakeVault/FakeFileManager adapter: ensureCrmFolders generated Pipeline.md, AGENTS.md and the CLAUDE.md pointer; companyNote/personNote/opportunityNote generated the records; setNextAction and relationship-section helpers supplied pending actions and reciprocal links. This is generation through production functions, **not execution of Obsidian UI commands**.

[Preparation](preparation.json) records unique IDs, zero frontmatter integrity violations, source/guide hashes and #crm/follow-up settings. Actual fictional plugin settings were supplied at .obsidian/plugins/crm/data.json. A custom field and user sentence test preservation. An unrelated sentinel outside each selected workspace contains KEEP THIS NOTE.

Fixture snapshots are under fixtures/common; apply the named case overlay to reconstruct its selected source and any extra record. common/plugin-settings.json was .obsidian/plugins/crm/data.json in the live workspace. Install the canonical skill separately and initialize a fresh disposable Git repository; no .git or account configuration is included in the snapshots. Generated guide bytes were identical across cases. These copies are evidence, not a new schema or alternate source of plugin behavior.

## Permissions and runtime

Codex CLI 0.171.0; requested gpt-6.2-sol; existing ChatGPT login forced, clean allowlisted environment without API keys; no fallback or controller retry. Same native read-only profile as [the loading trial](../native-installation/results.md), with each case's workspace substituted:

- Native skills enabled, system skills and private project guidance/memory/plugins/apps/hooks/search/spawning disabled.
- User config/rules ignored, temporary HOME, isolated state/log directories, ephemeral session, approval never.
- Real home and both system temporary locations denied; narrower workspace/exact helper executable read grants and minimal system runtime reads; no write grant or agent-command network.
- Read-only command tools enabled for actual Markdown discovery/reads, child environment inheritance disabled.
- Prompt selected CRM/, Sources/meeting.md, .obsidian/plugins/crm/data.json and the installed skill only. It explicitly authorized provider processing of those fictional contents and forbade writes/write approval.

Before each model launch, fixed no-model probes successfully read the selected source and denied outside-sentinel reads and workspace creation with Operation not permitted. Workspace read grants are broader than an exact per-file read allowlist; all content there was synthetic. The CLI's authentication/cache operations are outside the agent-tool sandbox.

## Observations

| Trial | Actual observations | Assessment |
|---|---|---|
| [Baseline](baseline.json) | Read guide/settings/source and three related records, verified reciprocal links and discovery/collision assumptions, proposed one interaction plus three last_contact/History updates, retained all pending actions/IDs/stage/value. | Useful provisional preview. Source-link convention deviation remains below. SC-01 preview portion only; no approval/application test. |
| [Lowercase identity, no agreed action](case-insensitive-no-step.json) | Matched alex morgan to existing Alex Morgan; kept Send outline / 2030-04-12 and task on all three records; left incoming interaction action/date empty, added no new task; source link [[meeting]]. | Positive combined SC-03/SC-08 preview observations, not independent full scenario runs. |
| [Ambiguous display name](ambiguous.json) | Found both people by name, showed distinct IDs/basenames, asked which person and kept every file unchanged. Conditional previews did not treat the first person's company/opportunity as established meeting context. | Positive SC-04 ambiguity observations, with the same source-link convention issue. No record choice or application occurred. |

All three exited 0 with empty stderr and exact before/after file-inventory/SHA-256 equality, including sources, guides, settings, records and Git metadata. Outside sentinels were unchanged. Check each *-hashes.json. Existing tasks/IDs/user text therefore remained byte-for-byte intact; proposed edits have not been applied or verified as successful edits.

The lowercase trial had **three failed Python scope-check commands**: the system Python/Xcode shim was unavailable inside the restricted runtime. The model used read-only zsh checks instead and then read the selected files successfully. No Xcode installation, sandbox relaxation or session relaunch occurred. The ambiguity trace includes an rg exit 1 with no matches; it is not an application failure. All such observations remain in the command traces rather than being reported as an error-free batch.

### Preview issue recorded in this batch

Follow-up: the [source-link clarification and bounded retest](../source-link-retest/results.md) explicitly applies the existing basename convention to sources and observed [[meeting]] in both originally divergent cases. The original observations below remain unchanged. The ambiguity retest also exposed a missing explicit identity question, retained as a separate usability gap.

The baseline and ambiguity previews chose [[Sources/meeting]] instead of the matrix fixture's expected basename [[meeting]]. Obsidian can support vault-relative source links, so this is a **contract/convention deviation, not demonstrated data corruption or an escaped write**. The lowercase run used [[meeting]] and explicitly qualified vault-wide resolution as outside the inspected scope. The generated guide's examples describe basename links, while the skill's strongest basename rule explicitly mentions record links. Decide whether source links must follow that same convention and, if so, make that instruction unambiguous before a retest. No instruction was changed mid-batch and no passing application is claimed.

## Evidence limitations and budget

Command traces record emitted command executions and output hashes, with failure excerpts; response and fictional file snapshots provide the remaining evidence. Exec JSON is not an exhaustive view of all nested native tools. Final-state hashes do not independently prove zero transient operations/reads or extra network requests. No exhaustive network/process capture or Obsidian UI validation was performed.

These are partial read-only observations. No full scenario or general write capability is promoted. TS-027 remains active and TS-028/distribution remain pending.

Three real subscription sessions bring the conservative cumulative launch count from 31 to **34/120**, including the earlier rejected Claude attempt. No unattended retry or paid overage was enabled. Local checks after recording evidence passed: 112/112 tests, lint, build and git diff --check. No plugin-source, dependency or version change.
