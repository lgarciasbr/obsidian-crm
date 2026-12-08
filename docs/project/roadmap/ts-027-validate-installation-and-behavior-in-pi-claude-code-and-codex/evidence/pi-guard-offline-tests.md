# Pi Trial Guard: Offline Implementation and Tests

## Authorization and scope

The Navigator explicitly authorized implementing and locally testing the proposed test-only guard. The implementation lives in [tests/helpers/pi-trial-guard.ts](../../../../../tests/helpers/pi-trial-guard.ts), with [regression tests](../../../../../tests/pi-trial-guard.test.ts). It is not part of the plugin, portable skill folder or a global Pi installation. No dependencies were added.

Read the installed Pi 1.8.0 extensions.md in full, including the tool_call ordering, error behavior, user_bash interception and loader lifecycle; inspected the official permission-gate.ts and protected-paths.ts examples and native write-tool implementation. A missing/throwing extension factory can otherwise leave Pi running, so the guard registers deny-by-default hooks before parsing its configuration. Syntax/load failure still requires the controller to abort startup; offline loader success does not remove that future check.

## Implemented policy

- Immutable trusted configuration supplies the canonical trial root, exact read snapshot map and optional exact approved output hashes. Configuration and approval state stay outside the model-accessible workspace and are never model-granted permissions.
- Only read, edit and write calls can be considered. Every other tool is denied; user shell escapes are also blocked. A future live launch must explicitly disable all other extensions/MCP and expose only the chosen native file tools.
- Paths must resolve to the exact selected files. Reject traversal, prefix confusion, tilde/@ aliases, symbolic links including dangling links, hardlinks, nonregular files and missing parent directories. Root identity/replacement is checked.
- No approved output hash means no writes. Even an allowed path cannot receive arbitrary contents: the complete write result or computed exact nonoverlapping edits must match its approved SHA-256.
- Recheck snapshot hashes and the workspace inventory. Unexpected content, removed files, extra records or replaced dependencies block the call. The gate accepts its own approved final bytes when proceeding to the next target.
- A denied call revokes the gate for later calls and requests terminating behavior. Replay is denied. A restarted trial needs new controller approval/state, not an instruction from the model.

## Test evidence

The test file first failed compilation because the guard module did not yet exist. After implementation, seven offline tests passed, including independent symlink/dangling-link/hardlink/parent-link cases. Tests also cover missing/corrupt configuration, stale source, exact bytes, source/guide protection, write-before-approval denial, unrelated inventory drift, root replacement and revocation.

A separate temporary integration smoke test used the actual Pi 1.8.0 extension loader and native tool definitions, without a model session:
- Extension loaded without loader errors and registered the expected hook.
- An allowed synthetic read succeeded through the native read definition.
- A preapproval write was blocked, leaving the dummy bytes unchanged.
- A separate controller-provided exact-hash policy permitted one native write to that dummy test file.
- Readback matched the exact expected bytes; replay was blocked.

[Machine-readable smoke summary](pi-guard-offline-summary.json). The controller invoked the loaded hook before calling the native definition; this is not an end-to-end Pi agent-session dispatch, provider evaluation or CRM record update. Unit/smoke writes were limited to disposable dummy fixtures.

Full local checks after the guard changes: npm run lint passed; npm test passed 111 tests with zero failures; npm run build passed. No plugin source, version or dependency changes. No evaluation model call was made here, so the session count remains 14/120 and all full matrix cells remain Not run.

## Limits and next boundary

This guard restricts intercepted calls at the application layer. It is not an OS sandbox, transaction engine, file lock, complete credential boundary or audited security product. The hook runs before native tool execution and outside its mutation queue; external concurrent replacement between check and use remains a race. Use only a fresh serialized synthetic trial, with no other extension or external writer. Field meaning and exact approved effects must still be reviewed independently of hashes.

The next model-assisted trial must verify successful guard loading and actual active tools before using the fixture, keep all writes blocked during the initial read/preview turn, and present an exact verified proposal to the Navigator. Approval of this guard is not approval of that future CRM change set. Do not enable writes or claim safe-write support based solely on these offline tests. TS-028 review and full runtime evaluations remain outstanding.
