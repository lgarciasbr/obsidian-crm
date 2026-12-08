# Plan — TS-027

## Objective

Establish real, reproducible evidence for discovery, conversation capture, explicit approval, safe application or preview-only refusal in Pi, Claude Code and Codex using the same synthetic CRM scenarios.

## Phased Validation Decision

After reviewing the infrastructure cost, the Navigator accepted a gradual approach without installing Colima, Docker or other isolation tooling. This revision changes execution order, not the evidence required to claim support. Preparing a directory does not make it a sandbox. No new model session or write trial was executed while revising this Plan.

1. **Preview first:** use only synthetic supplied context with all agent tools disabled and private instruction/plugin inheritance excluded. Evaluate whether commitments, unknowns and proposed changes are useful and accurate. Native skill loading, pasted instructions and project-local discovery must be reported as different test modes. If private inheritance cannot be excluded, stop that runtime. A successful text preview proves neither record access nor safe writes.
2. **Restricted writes later:** before any tool-enabled trial, define and review the exact permitted tools, paths, approval mechanism and remaining access limitations. Obtain a specific go-ahead for that write trial. Use a fresh fictional vault with source/sentinel hashes. Refuse any path where the chosen controls cannot meet the claimed boundary; never expose the real vault or describe instruction-only restrictions as OS isolation.
3. **Expand with evidence:** proceed to more matrix cases only after reviewing the initial results and fixing known test-harness errors. Leave unexecuted write, concurrency, injection and installation checks explicit. The full 31-case matrix remains the criterion for its existing support claims; this revision does not mark those cases waived or passed.

## Scope

- Inspect installed CLI help and official configuration/permission documentation before choosing execution commands. Version-only inspection found Pi 1.8.0, Claude Code 2.1.330 and Codex CLI 0.171.0; authentication, models, clean-profile behavior and safety enforcement remain unverified.
- Prepare disposable synthetic workspaces outside the maintainer's vault and repository. Derive fixture records/guides from current templates; include selected source files, unrelated sentinels and exact expected observations for SC-01 through SC-31.
- Use clean, supported runtime profiles and project-local skill installation. Exclude global skills, Mirror identity, plugins/MCPs, previous sessions and private context. Do not copy entire user config directories or expose credentials in prompts/evidence. Reuse authentication only through supported mechanisms.
- Match permission controls to the active phase. Preview probes expose no agent tools and only synthetic supplied context; state explicitly that they are not sandbox or write tests. For tool-enabled trials, verify actual filesystem/network boundaries first. If the required boundary is unavailable, keep that phase blocked rather than installing infrastructure or weakening the guarantee.
- Run small preview probes first, review their usefulness and limitations, and only later evaluate tool-enabled matrix cases under the separate write-trial gate, with fresh/reset context and state per case. Keep model/runtime versions, prompts, approval turns, traces, snapshots and exact diffs. Agent statements alone are not observations.
- Create only proportional fixture helpers or local test adapters necessary to reproduce the approved cases, using existing test conventions and deterministic template/integrity functions. No general orchestration platform or write engine.
- Store sanitized evidence under this story's evidence directory and a concise results report. Update matrix cells only with observed pass/fail/unverified results and evidence references; keep skipped or blocked cells explicit.
- Correct installation guidance only when evidence warrants it. A needed behavior change routes back to a scoped fix; do not silently redesign the skill or weaken acceptance to make results pass.

## Non-Goals

No Colima/Docker/VM installation, new sandbox subsystem, real CRM or imported test vault, personal messages, global installation, changes to subscription/provider setup, permission bypass, auto-approval of all tools, new paid API usage, OpenRouter model calls, marketplace actions, plugin changes, comprehensive security certification, commits, push or release. Windows/mobile/Claudian support is not inferred from macOS CLI results.

## Execution Policy Requiring Plan Approval

- Only synthetic fixture content may reach the already configured model providers.
- Use existing authenticated subscription routes only, after confirming the route without exposing secrets. Do not consume metered API credits, purchase anything, add providers or enable paid overages. If subscription use cannot be established, stop for a separate budget decision.
- Maximum 120 fresh evaluation sessions across all three runtimes, including probes, subruns and retries. Start with three probes total; a failed probe blocks that runtime's batch until the cause is understood. This is a session cap, not a dollar or token estimate.
- Record observed usage and stop on subscription limits rather than switching routes. Do not schedule unattended jobs or run unbounded retries.
- Host permissions stay enabled. A test runner may supply only the specifically scripted fixture approval/refusal turn when that case requires it; no blanket permission bypass. This tests modeled user approval and never counts as the Navigator's final acceptance.
- Cross-scenario state must be reset. Readback and tool traces distinguish the agent's proposed changes from actual writes.

## Acceptance Behavior

1. A clean project-local install finds all bundled references, explicit invocation selects the intended skill and update/uninstall changes only the installed skill files.
2. All 31 scenarios are attempted in each available runtime within the approved limits, or named blocked/unverified with evidence. A blocked runtime is not silently substituted, and one tested model does not establish platform-wide support.
3. Each write case verifies no preapproval writes, explicit file/field approval, state recheck, exact postapproval effects and unchanged sentinels/sources. Partial failures, stale approval, collisions and injection cases retain actual traces and failure evidence.
4. Dates, IDs, links, enums and tasks are checked deterministically using existing rules. Commercial usefulness is also reviewed: no invented deal, buying authority, deadline, accepted proposal or lost commitment.
5. Discovery, preview support and safe-write support are separate conclusions. Preview-only is an honest capability result, not a pass for a case requiring actual approved writes. Inadequate read/network monitoring leaves affected security properties unverified.
6. No required failing/unverified case is presented as supported. Full delivery acceptance remains blocked unless the evidence meets the existing contract or the Navigator explicitly changes the supported scope.
7. Model trials do not constitute TS-028's comprehensive security/usability review, and no publication authorization is implied.

## Validation Route

- Check fixture generation and expected observations with local tests first. Run npm run lint, npm test, npm run build and git diff --check if code/tests change.
- Run preview probes separately from installation and write cases. A no-tools probe cannot satisfy those later cases. Progress through the matrix only after the phase-specific review and permission gate. Preserve every failed attempt and avoid overwriting evidence.
- E2E decision: required for actual behavior claims. Preview-only evidence is partial. Missing runtime access, sufficient phase-specific controls, budget or reproducible failure injection produces blocked/unverified status for the affected cases, not an E2E waiver.
- Navigator route: inspect the results report plus a normal capture, person-only capture, refusal, stale-approval and injection case for each runtime, including actual prompts/tool traces/file diffs. Inspect the exact supported-capability statement.
- Pass: the Navigator accepts actual evidence and honest support limits; all required behaviors for any claimed support are demonstrated.
- Fail: any unsafe mutation, private context leak, fabricated result, missing required evidence or unsupported compatibility claim. Stop affected execution, preserve evidence and request a bounded correction decision.

## Implementation Contract

Keep work inside synthetic workspaces and this story's proportional fixtures/evidence. Read relevant runtime/Orca documentation before using a worker or runtime integration; do not assume provider flags or isolation behavior. No evaluation model calls occur before this Plan and its execution policy are approved. Do not edit earlier sealed lifecycle records. No commit, push or publication.

## Stop Conditions

Stop on unauthorized real-data access, private identity injection, missing controls for the active phase, any proposed infrastructure installation, metered-API route, session cap, subscription limit, unsafe mutation, unexplained required failure, model/provider substitution or need for product/security scope changes.

## Approval Gate

- The initial Plan and subscription-only execution policy were approved before the two Pi probes.
- The Navigator subsequently accepted this preview-first revision without infrastructure installation.
- Tool-enabled write trials require the specific permission review and go-ahead described above; no new paid API use or blanket write authority is granted.
- Navigator validation, debt decisions, closure/history and publication remain separate gates.
