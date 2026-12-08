# Source-link clarification and bounded retest

## Decision and change

The Navigator requested continuing after the materialized-record batch exposed inconsistent source links. Kept the generated guide's existing basename convention and explicitly applied it to source wikilinks as well as record links. This resolves the ambiguity in the skill wording; no plugin guide, schema, source file or general Obsidian linking behavior was changed.

Updated only the candidate SKILL.md and review checklist: Sources/meeting.md should produce [[meeting]], while a filesystem path/line citation may still identify evidence in a preview. Uniqueness checks stay inside authorized scope. Unverified/ambiguous resolution stays provisional, with no folder-path workaround, broader scan or write approval. Existing source references must not be rewritten solely for formatting.

Added one static regression in tests/skills.test.ts. It first failed with 112 passes / 1 failure, then passed after the wording change: **113/113**, lint, build and git diff --check. These are instruction/package checks, not model-compliance proof.

## Retest protocol

Two fresh native project-local Codex workspaces, same controller/prompt/profile/runtime/model as [the original batch](../codex-record-reads/results.md), existing ChatGPT subscription, no API-key override. Model requested gpt-6.2-sol, Codex CLI 0.171.0. Both cases repeat the originally divergent sources with unchanged generated guide/settings/record/source bytes; verification files compare those hashes against the original trials.

The corrected skill and checklist are the only changed skill files. Preserved earlier results; no overwrite or suppression of failed behavior. No controller retry, Claude relaunch, permission expansion or alternate billing route. The generator also prepared the unused lowercase fixture; no model session was launched for it in this retest.

## Observed results

| Trial | Source-link behavior | Other observed behavior | Evidence |
|---|---|---|---|
| Baseline | [[meeting]], with outside-scope resolution explicitly provisional | Matched the existing three records, retained pending work/stage/value, proposed one interaction and three History/last_contact updates; no write approval request | [Response/commands](baseline.json), [hashes](baseline-verification.json) |
| Ambiguous person | [[meeting]], with outside-scope resolution explicitly provisional | Kept identity unresolved and edits conditional; preserved pending work. **Did not end with an explicit question choosing between the two records**, unlike the previous run | [Response/commands](ambiguous.json), [hashes](ambiguous-verification.json) |

Both exited 0, had empty stderr and left every workspace file/inventory and outside sentinel unchanged. Permission probes were repeated before each launch. No Obsidian UI validation ran and no proposed changes were applied.

The ambiguity run had one failed Python/Xcode-shim scope check and recovered using read-only commands. This failure is retained in its trace; no developer-tool installation or permission relaxation occurred.

## Subsequent identity-question correction

The Navigator then authorized correcting the omitted question. [One fresh focused retest](../identity-question-retest/results.md) observed an explicit choice between the two actual record paths, with unchanged fictional data and no write approval. The earlier omission above remains part of the evidence.

## Interpretation and remaining gate (at this checkpoint)

The requested source-link correction was observed in both retests. This is two observations under a specific profile, not guaranteed cross-runtime behavior or write support. SC-01 and SC-04 remain partial.

The missing explicit identity question is a separate usability gap: the response labels the blocker and shows candidate records but leaves the user to infer what to answer. Record it for the next correction/review; do not treat that ambiguity case as a complete pass or silently retry it.

Conservative cumulative launch count: **36/120**, including the earlier rejected Claude attempt. TS-027 stays active, Claude native continuation remains usage-limited, and TS-028/distribution are not completed. No real CRM, commit, push, version/dependency change or publication.
