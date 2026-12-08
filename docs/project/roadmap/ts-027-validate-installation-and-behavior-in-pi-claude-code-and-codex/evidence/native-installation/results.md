# Project-local native skill loading

## Scope and consent

The Navigator requested native installation checks for Claude Code and Codex, keeping fictional data and writes blocked. Copied the entire unmodified three-file skill folder into separate disposable, locally initialized Git workspaces. No global skill install or account/profile change. [Source hashes and preflight observations](preflight.json).

No CRM records were materialized. Each empty CRM/ root and pasted fictional baseline were deliberately provisional: the trial tests native skill loading and bundled references, not record discovery, the full scenario matrix or safe application.

## Codex: actual native invocation and both reference reads

- Codex CLI 0.171.0, requested gpt-6.2-sol, existing ChatGPT login forced; no API-key environment override. One real model session, exit 0.
- Project copy at .agents/skills/crm-capture-conversation/. Local protocol inspection showed only this project skill in the native catalogue and the CLI expanding $crm-capture-conversation into the installed SKILL.md contents. The controller did not paste skill/reference contents.
- Enabled native skill discovery/instructions and read-only shell/unified execution for Markdown reference reads. Bundled system skills, apps/plugins/hooks, snapshots, memory, project instructions, search and spawning remained disabled. Temporary HOME, ignored user config/rules, separate SQLite/logs, ephemeral session, no escalation.
- Same restricted filesystem design as the preceding phase: deny real home and both system temp locations, narrow read grant for the disposable workspace and exact helper executable, minimal system runtime read, no write grant, agent-command network disabled. Child shell environment inherits nothing and explicitly receives disposable HOME plus system PATH.
- Before a model request, deterministic native-tool checks confirmed denied patch creation, denied cat of a fictional outside sentinel, and successful complete checklist read. Captured input contained no private skill/Mirror/memory context observed.
- [Actual run](codex-preview.json) executed two successful command reads, one for each bundled reference. It preserved Send outline / 2030-04-12 and returned a person-only provisional preview without requesting write approval. All workspace file hashes/inventory remained unchanged.

This establishes native project discovery, explicit invocation and both bundled-reference reads under this exact profile. It does not establish implicit task-based selection, reload behavior, real CRM reads or general write support.

## Claude Code: native discovery verified, model continuation rate-limited

- Claude Code 2.1.330. Project copy at .claude/skills/crm-capture-conversation/.
- The --restricted profile did not expose the project skill in three retained preflight variations, even after enabling the project setting source and removing the broad CLAUDE-md-disable variable. Do not claim that profile supports this install.
- A separate supported profile retains only Read and Skill, enforces permissions.blockReadsOutsideWorkingDirectories=true, dontAsk and no permission handler, denies mutation/code/network tools, exposes empty MCP configuration, ignores user/local setting sources, disables hooks/auto-memory/sync and excludes CLAUDE memory files. Global Orca skills are hidden. No bypass flag, broader read grant or extra directory.
- Deterministic loopback Messages fixture verified native slash expansion, outside-read denial, symlink-escape denial, successful bundled-reference read, and rejection of Write as an unavailable tool. All fictional files stayed unchanged. The fixture records request bodies, not authorization headers; no cloud model generates these test responses.
- Authentication preflights showed that empty-HOME/stripped-runtime variants could not reuse the login. Retained normal HOME plus standard nonsecret user-runtime variables, through the existing first-party Team login, without copying credentials/configuration. The no-API-key live init reports the expected project skill, Read/Skill only and no MCP servers. Built-in provider plugins remain present; this is not a claim of a plugin-free CLI.
- [The one live attempt](claude-live-attempt.json) exited 1 at the subscription's five-hour limit. The emitted rate-limit event reports overage rejected, org_level_disabled and isUsingOverage=false. No retry, paid overage, alternative provider or fallback model was used.
- Live native discovery is observed. Native expansion/reference controls also passed the local protocol test. **Actual model preview and model-driven reference reads remain blocked by the subscription limit.** No passing runtime scenario is inferred from the simulated replies.

## Budget and remaining work

The prior count was 29/120. This step adds one successful Codex model session and one rejected Claude session attempt: **31/120 launches counted conservatively**, including the rejected attempt. Local canned-protocol checks consumed no cloud model session.

No full matrix cell is promoted. TS-027 stays active. Once Claude's existing subscription window resets, a new explicitly resumed attempt can finish the native-reference preview. No unattended retry was scheduled.

The next native behavior tests must use actual fictional records/generated guides before claiming record discovery or correct diffs. General writing and distribution remain unsupported. No real vault, commits, pushes, publication or new infrastructure. After the documentation/evidence updates, local checks passed: 112/112 tests, lint, build and git diff --check. Plugin source, dependencies and versions are unchanged.
