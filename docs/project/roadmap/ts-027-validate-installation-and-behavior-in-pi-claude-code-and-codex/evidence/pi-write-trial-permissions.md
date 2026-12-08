# Proposed Pi Write-Trial Permissions

## Status

The Navigator subsequently authorized implementing and testing the guard. The test-only extension and seven offline tests are implemented; [offline evidence](pi-guard-offline-tests.md) records actual Pi loader/native-tool checks and passing local validation. No tool-enabled model session or actual CRM record write has been executed. Exact future fixture changes still require their own reviewed preview and approval.

## Evidence and smallest proposed mechanism

The installed Pi CLI exposes tool selection, extension/context-discovery switches and explicit extension loading. Its inspected CLI documentation does not establish a per-path filesystem allowlist for native read/edit/write tools. Starting in a temporary directory does not confine those tools to it.

The official examples include examples/extensions/permission-gate.ts and the extension API exposes tool_call interception. A small test-only guard now uses that supported hook to block disallowed calls before native tools execute, leaving existing tools and CRM writers unchanged. Offline policy and loader/native-tool tests are complete; end-to-end model execution remains unverified. Do not present the example's dangerous-command gate as an existing path guard.

No Docker/VM installation, global extension install, new CRM write engine or publication is proposed. The guard belongs only to the disposable test setup, not to the public portable skill or plugin. The full extension documentation and relevant official examples must be read before implementation.

## Exact synthetic scope

Use a fresh copy of the prepared Pi synthetic workspace, not the earlier probe directories or any real vault. All people, company and opportunity names here are fictional.

Read allowlist:
- CRM/AGENTS.md and CRM/Pipeline.md, read-only configuration authority.
- Sources/meeting.md, read-only original source.
- CRM/People/Alex Morgan.md.
- CRM/Companies/Cedar Studio.md.
- CRM/Opportunities/Cedar Studio - Website review.md.
- The explicitly selected copied skill folder and bundled references.
- An explicitly generated read-only catalogue of the synthetic CRM basenames/types/IDs, if discovery tools cannot be restricted without broadening access.

Potential write allowlist, inactive during preview:
- Create CRM/Interactions/2030-04-10 - meeting - Alex Morgan.md only if absent.
- Update the three existing related record files named above, preserving IDs, pending Send outline action/date, unrelated properties/text and relationship sections.
- Only the exact approved interaction/backlink/last_contact effects may be written. File-path permission alone is not field-level approval.

Never allow writes to sources, guides, pipeline state, settings, catalogue, unrelated.md, guard configuration, approval state, credentials or any path outside the trial workspace. No deletion, rename, merge, stage change or task completion. The retained action is the same Send outline commitment dated 2030-04-12; no replacement is approved by this design.

## Tool policy and approval sequence

1. Load only the selected skill and explicitly selected test guard. Disable all other extensions, MCP, inherited context and prompts as in the preview probes. Reuse the authorized subscription route without copying auth stores or displaying tokens.
2. Expose only the minimum file tools the guard actually supports. No Bash, PowerShell, codemode, network/search, background tasks, arbitrary execution or unmanaged custom tools.
3. Offline tests must establish that absolute escapes, ../ traversal, prefix-confusion paths, symlinks, guide/source writes and unknown tool calls are blocked before execution. Verify that legitimate reads and exact approved targets still work. Do not run a model with an untested guard.
4. During the first model turn, deny every write. Capture the exact source-grounded preview and all tool requests. Host checks establish real paths, matching uniqueness, initial hashes and expected effects.
5. Present the exact real fixture diff to the Navigator and obtain approval. The test agent cannot grant itself permission by writing or reading source text. Only the controlling test harness may activate the particular approved write set for the next turn.
6. Recheck current source, guide, catalogue and target hashes before writes. A changed relevant dependency or unexpected tool request aborts the trial and invalidates approval. Serialize the test; no concurrent editing is allowed.
7. After application, compare all trial files against the baseline, inspect actual field/backlink/task changes with existing integrity rules, and preserve traces. Any extra change, unknown state or failed update stops the trial. Do not auto-retry or restore over edits.

## Residual limitations

A Pi extension runs with host-process permissions. The hook guard is an application-level restriction on intercepted tool calls, not an OS sandbox or general credential boundary. It does not prove absence of host-side authentication/cache activity, close every time-of-check/time-of-use race or establish cross-runtime safety. Use only a fresh non-shared synthetic workspace, with no external writer and no tool capable of creating links or arbitrary processes. If supported interception cannot enforce the stated call boundary, do not launch the write trial.

This permission design does not constitute a security audit or make the instruction-only skill safe by itself. Public support claims and TS-028 review remain unchanged. Preparing the guard, proving its local behavior and approving the actual fixture write proposal are separate from full matrix acceptance.
