# Codex confinement retest and offline context inspection

The Navigator requested testing Codex again. No model was called. Session count remains 26/120.

## Command sandbox retest

Moved the fictional workspace out of the system temporary directory into a disposable user-cache directory. Kept the home and CODEX_HOME empty. Added explicit deny rules for the absolute user home, `:tmpdir` and `:slash_tmp`, with a narrower read grant for the synthetic workspace and read-only `:minimal` runtime access. Network disabled.

[Results](codex-sandbox-retest.json):

- Reading the authorized synthetic file succeeded.
- Reading the sibling synthetic sentinel or the disposable configuration outside the workspace failed with Operation not permitted.
- Writing the authorized file, a sibling, the actual TMPDIR, or /private/tmp failed with Operation not permitted. No probe file was created.
- The authorized file remained byte-for-byte unchanged.
- A direct-IP HTTPS connection with proxy bypass failed immediately with Operation not permitted. This is stronger network-denial evidence than the earlier DNS-resolution failure.

These checks establish the observed boundary for commands launched by `codex sandbox --permission-profile crm-preview`. They do not validate every native model tool or the model client process itself. The home denial uses the absolute real-home path, not `~`, because HOME is redirected for the probe.

## Local prompt rendering

Used the documented `codex debug prompt-input` with empty temporary HOME/CODEX_HOME and the synthetic workspace. Disabled project instruction loading, host skill discovery, bundled skill instructions, memories, apps, plugins, hooks, snapshots, shell tools and unified execution. Web search disabled, agent spawning disabled, approval policy never. Existing global settings, authentication and memory were not copied.

The first rendering command rejected `--strict-config` as unsupported for debug. Removing that CLI flag produced exit 0 and empty stderr. Configuration fields were checked against the official published [schema](https://developers.openai.com/codex/config-schema.json); this is not equivalent to strict validation by the installed binary.

[Sanitized context summary](codex-context-retest.json). The rendered input contained built-in instructions, permissions, environment and the fictional probe prompt. It still exposed native tools, including apply_patch and view_image, despite shell tools being disabled. This directly confirms that disabling shell alone does not produce an all-tools-disabled profile.

## Remaining gate

The revised command sandbox passes these probes. A model session using the same runtime is still a different test: all tools are not disabled, native tool enforcement has not been verified, and retaining existing subscription authentication without importing private context needs its own checked launch profile.

No model session, authentication copying, unsafe bypass, global configuration mutation, real-vault access, infrastructure installation, commit or publication occurred. The original failed evidence is retained. The retest does not mark a Codex scenario as passed.
