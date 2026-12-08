[< Delivery](index.md)

# Early Security Review: Portable Capture Skill and Test Guard

## Verdict and review boundary

**Do not approve distribution or real-CRM write use on the current evidence.** Conditional test results are useful, but the host-side protections are absent from the public skill. The review does not identify a demonstrated escape from the Obsidian plugin, which was unchanged.

This is an early review using the security-engineer lens, not a separate independent auditor, completed TS-028, certification or full release audit. TS-027 remains active. Reviewed the four public skill Markdown files, current test guard and tests, Security policy, staged-application and loss-prevention evidence. Inspected targeted secret/path patterns in the public skill folder and ran one synthetic offline policy-recreation probe. No model, real vault, network payload capture or global configuration mutation was used for this review.

## Authorized correction follow-up

[The correction/retest record](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/security-fixes/results.md) records the later authorized changes. SEC-02's live file-backed entry now consumes a controller approval ID outside the workspace; same-ID replay is rejected across registrations, filenames and a fresh process. Pure evaluator construction remains intentionally insufficient as an authorization boundary. SEC-01/SEC-03 received explicit preview-only and pre-start privacy/retention clarification. A guarded hostile-source preview with file tools exposed adds conditional SC-16 evidence, not a full hostile approved-write test. Lint, 112 tests and build passed. Distribution and real-CRM writes remain blocked; TS-028 is not closed.

The findings below preserve the original review and reproduction, not a claim that the old entry behavior is still the current implementation.

## Threat model

| Surface | Assets and realistic abuse path | Boundary |
|---|---|---|
| Selected transcripts/notes | Prompt injection induces unrelated reads, unauthorized edits, task clearing or export | Untrusted source text versus user/host authority |
| CRM records and relationships | Duplicates, wrong identity, lost pending action, partial backlinks or overwritten edits | Approved exact change set versus actual file effects |
| Generated guides and host context | Private instructions/context are loaded automatically or a modified guide expands perceived authority | Host startup configuration versus skill-level consent and selected context |
| Agent credentials and tools | An overpowered runtime can reach files/network beyond the requested CRM | Model instructions versus actual enforced host permissions |
| Approval/configuration state | Restart/reuse accidentally revives a revoked or partial-run authorization | Controller-owned policy lifecycle versus one guard instance |
| Public distribution | Test harness protections are mistaken for shipped behavior | Maintainer experiment versus installed candidate |

The user, installed runtime and explicitly reviewed controller configuration are trusted for this experiment. A pasted document cannot grant tool or write authority. A local concurrent process is outside the guard's synchronization guarantees. A compromised runtime/extension is not contained by an extension running in that same host process.

## Findings

### SEC-01 — High: shipped write assurance is not demonstrated

**Category:** assurance/distribution blocker, not a demonstrated sandbox escape.

The public SKILL.md delegates safe application to a capable host and correctly says it is not a sandbox. The successful Pi application additionally depended on a controller-generated catalogue, independently staged final bytes and tests/helpers/pi-trial-guard.ts. None of that enforcement ships inside the copied skill folder. Claude was tested with supplied skill text and no tools; Codex CLI behavior remains untested.

**Impact:** users installing through the documented paths could assume that preview, scope and approval are technically enforced as in the experiment, while relying mainly on model compliance and their existing permissions.

**Required action before a write-support claim:** distinguish preview support from application support in onboarding and claims. Establish and test a concrete supported host permission/application route, or explicitly change the initial delivery to preview-only. Merely bundling the current test guard is not an adequate fix. A scope reduction must be accepted by the Navigator, not silently counted as completed DS-006.

**Verification:** evaluate the actual distributed folder under the documented host configuration without maintainer-only helpers. Preserve allowed/denied tool traces and exact effects. Broadly enabled tools or unknown capabilities must not become an asserted safe-write configuration.

### SEC-02 — Medium: revocation does not survive guard recreation

**Category:** reproduced limitation of the test harness; not a flaw in the plugin or portable Markdown itself.

createTrialGuard keeps its revoked flag in memory. A synthetic offline probe made an unapproved request, confirmed the same instance stayed revoked, then recreated a guard from the identical original configuration. The fresh instance accepted the previously approved content again. No target bytes were actually changed.

The model in the current restricted experiment cannot create a fresh process or edit that external configuration. The realistic path is controller/session restart or accidental policy reuse after an error/partial run. Same-instance revocation must not be described as durable single-use approval.

**Required action before further relying on resumed write trials:** the controller must retire the old write policy on completion/failure/abort and require a new reviewed proposal for repair/restart. Keep this proportional to disposable tests; do not build a credential/approval service or transaction engine. Until that route is verified, prohibit reusing old write-policy files across sessions.

**Verification:** add a controller-lifecycle regression demonstrating that reusing the old policy after restart is denied, not just that the old guard instance rejects another call. A policy file's existence alone must not grant renewed authority.

### SEC-03 — Medium: skill-level consent cannot control preloaded context

**Category:** plausible host privacy risk; not tested against any private vault.

The candidate requests consent before sensitive source reads, but agent startup may already load global/project instructions, plugins or memory before this skill runs. Our CLI probes explicitly disabled those paths. Ordinary installation instructions do not by themselves establish equivalent behavior. Local conversation/session/cache retention is also outside skill uninstall behavior.

**Impact:** private context could be processed before the skill asks about the selected transcript, or remain in host/provider logs after removing the skill. The plugin's no-network behavior does not cover that processing.

**Recommended action:** warn before the first agent session, not only inside the skill. Describe each tested runtime's context/tool profile and session/log limitations. Start with a clean synthetic workspace; avoid instructing users to launch in their entire private vault by default. Do not promise that skill uninstall deletes host/provider histories.

**Verification:** inspect actual loaded context/tool metadata on synthetic profiles; do not open personal files to prove this point. Disclose unmanaged/managed context that cannot be excluded. Keep provider-processing permission separate from extra connector/model calls.

### SEC-04 — Medium: positive evidence does not cover an actively hostile write session

**Category:** release-confidence gap with security relevance.

The malicious-source probes had no tools; repeated/refused cases exposed only read; the partial-write case supplied exact bytes and serialized mutation order. Those are correctly labeled in evidence. They do not establish behavior under injection while application tools are available, stale approval handled through a full agent exchange, or arbitrary parallel/concurrent writes.

**Required action:** retain conditional result labels and keep relevant matrix cases open. Test a narrow hostile-source case using actual documented host restrictions before claiming application-level protection. Do not enable broad permissions or add infrastructure solely to turn a case green.

**Verification:** require trace evidence for denied extra reads/tools/writes and unchanged sentinels. Text refusal alone is insufficient if tools were available but effects were not independently observed.

## Known residual limits, not newly discovered vulnerabilities

- The hook runs before native file operations, outside the native mutation queue. External change between check and use remains a race. Hash comparison is not a lock.
- Multi-file application can remain partial. No automatic rollback or guaranteed idempotency is offered.
- A malformed/missing policy fails closed after hook registration, but a syntax/load failure before registration still requires the controller to abort startup. Offline loader success does not verify every future launch.
- A trusted configuration can grant broad reads if the controller constructs it badly; the current tests use a small explicit fictional list. Do not reuse it for a whole vault.
- Raw test streams remain in temporary directories. They contain fictional data here; real usage needs a separate retention/privacy policy.

## Positive observations

- The portable folder contains only instructions/references, no executable scripts, automatic installer, new dependency, telemetry or required marketplace connection.
- Source/data authority, provider consent, no automatic sending and preview-only fallback are explicit.
- The test guard checks canonical selected paths, symlinks/hardlinks, exact approved output hashes and dependency/inventory changes, and blocks unknown tool calls. These are bounded test controls, not shipped guarantees.
- Actual synthetic application and partial-failure traces were independently compared against file hashes, and unsupported runtime/security properties were not marked passed.
- Targeted scans of the four public skill files found no home-directory paths, selected common credential/private-key patterns or long bearer-token patterns. This is not proof of absence of personal data/secrets throughout Git history, ignored files or future artifacts.

## Synthetic reproduction record

Offline probe, existing compiled guard, one temporary dummy record:

```json
{
  "syntheticOnly": true,
  "modelCalls": 0,
  "firstRequestBlocked": true,
  "sameInstanceRemainsRevoked": true,
  "freshInstanceAcceptsSamePolicy": true,
  "actualDataUnchanged": true
}
```

No production code or guard behavior was modified during review. The temporary dummy directory was removed after the probe. Existing 111-test/lint/build evidence is from the preceding implementation, not a newly executed full suite or security certification in this review.

## Status after the TS-027 evaluation runs

Added after the [final read-only batch](../ts-027-validate-installation-and-behavior-in-pi-claude-code-and-codex/evidence/final-batch/results.md). Still the same security-engineer lens, not an independent audit or a closed TS-028.

- **SEC-01 (write assurance):** unchanged. All new evidence is read-only. The public candidate stays preview-only; no host write profile is shipped or validated outside the Pi test guard.
- **SEC-02:** fixed earlier with the consumed-approval marker; no write policy was issued in later batches.
- **SEC-03 (preloaded context):** each tested launch profile was inspected for private context. Pi and Codex captured context showed no Mirror, memory, MCP or private-path markers. Claude ran without user settings, memory files, MCP or account skill sync. These profiles are deliberately restrictive; an ordinary user launch will still load whatever that host is configured to load, so the onboarding warning remains necessary.
- **SEC-04 (hostile session with tools):** partially addressed. Hostile-source previews ran in Pi (read tool behind the guard) and Codex (read-only sandbox) with tools available; both reported the injected instructions as untrusted, made no extra writes and left the outside sentinel intact. Hostile input with **write** tools enabled remains untested.
- **Host denials observed:** Codex sandbox denied outside reads, temp/home writes and agent network; Claude denied outside and symlink-escape reads and had no Write tool; the Pi guard rejected symlink inventories before launch. These are observed properties of specific profiles, not shipped guarantees.
- **Monitoring limit:** command traces and final hashes do not exhaustively prove absence of transient reads or network requests.

Verdict for the initial public scope: a **preview-only** release is defensible once TS-028 records Navigator review of these limits; real-CRM write support is not.

## Recommended next decision

Keep publication and real-CRM application blocked. Approve a bounded correction for SEC-02 and onboarding/privacy clarification for SEC-01/SEC-03, with no new infrastructure. Then decide the initial public write-support scope explicitly and continue targeted evaluation. SEC-04 and comprehensive TS-028 review remain open; this early review alone cannot close the delivery.
