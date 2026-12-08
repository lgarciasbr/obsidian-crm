# Explicit identity-selection question: focused retest

## Bounded change

The Navigator requested correcting the identity-question omission retained in the [source-link retest](../source-link-retest/results.md).

Updated the candidate SKILL.md and review checklist to require a final, explicit question asking which candidate is meant, using actual paths and distinguishing facts already read. A conditional table or unresolved label alone is insufficient. An identity answer never grants write approval or authorizes repeated user file checks.

One new static regression in tests/skills.test.ts failed before the change (113 passes, 1 failure) and passed afterward (114/114); lint, build and git diff --check also passed. No plugin source, schema, dependency or version change.

## Actual retest

One fresh disposable native Codex workspace, the same ambiguous source/records/generated guide/settings and unchanged controller/prompt/profile as the preceding trial. Prepared only the ambiguous case. The [verification](verification.json) compares fixture data against the previous run and preserves complete before/after path/hash maps and new skill hashes.

Codex CLI 0.171.0, requested gpt-6.2-sol, existing ChatGPT subscription, API-key overrides excluded, read-only filesystem/command profile, no escalation and no controller retry. Repeated fixed permission probes before the model launch. [Actual response and nine successful emitted read commands](ambiguous.json).

The final answer explicitly asks:

> Which Alex Morgan attended the meeting: `CRM/People/Alex Morgan.md`, linked to Cedar Studio, or `CRM/People/Alex Morgan East.md`, whose company field is empty?

The response retained [[meeting]], qualified scope-limited source resolution, preserved pending actions and kept both identity branches conditional. No write approval request was observed. Exit 0, empty stderr, unchanged complete workspace inventory/hashes and outside sentinel. No Obsidian UI validation ran.

## Interpretation

The requested question is observed in this one focused retest. Earlier failures are retained; this is not guaranteed model compliance or a full SC-04/matrix pass. No application was attempted. The command trace and final hashes are not exhaustive network/native-tool monitoring, as documented in earlier trials.

Conservative cumulative session launches: **37/120**, including the earlier rejected Claude attempt. Claude native continuation remains blocked until its subscription permits another authorized run; no retry was scheduled. TS-027 stays active; remaining scenarios and TS-028 review/distribution gates remain open. No private CRM, alternate provider, paid overage, commit, push or publication.
