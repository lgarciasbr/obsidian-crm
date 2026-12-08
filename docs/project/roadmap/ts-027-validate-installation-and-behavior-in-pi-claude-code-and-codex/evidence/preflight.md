# TS-027 Preflight Evidence

## Result

Initial preflight stopped before model evaluation. The Navigator subsequently confirmed proceeding after the disabled-overage question. Two limited Pi preview probes were then attempted with all agent tools disabled; see [preview-probes.md](preview-probes.md). The first had invalid skill invocation, and the retry returned a reviewable preview. Two of 120 sessions are used. Full clean-profile installation and tool-enabled isolation remain unverified; no full matrix case has passed.

## Actual local observations

| Runtime | Version | Authentication observation | Evaluation status |
|---|---|---|---|
| Pi | 1.8.0 | `pi auth check --provider openai-codex --json --no-refresh` reported ready, OAuth; no credential output requested | Not run |
| Claude Code | 2.1.330 | `claude auth status` reported claude.ai sign-in, first-party provider and Team subscription; account identifiers intentionally omitted | Not run |
| Codex | 0.171.0 | `codex login status` reported ChatGPT sign-in | Not run |

Inspected CLI help for runtime, authentication, noninteractive execution and sandbox commands. These were inspection commands, not model calls, fixture executions or skill-discovery probes.

## Billing boundary

The [Claude Code costs documentation](https://code.claude.com/docs/en/costs) describes Team usage credits that may allow use beyond included seat allowances. The observed login status does not establish the organization's actual usage-credit setting. No documented per-invocation subscription-only billing enforcement was established in this inspection.

Pi's official bundled subscriptions.md documents openai-codex OAuth as using ChatGPT/Codex plan limits. This establishes the intended route, not this account's credit/overage policy or a zero-marginal-cost guarantee. Codex's ChatGPT login status likewise does not establish those account settings.

Do not use a token-printing command, switch to an API key, create a new login, change billing settings or assume that OAuth rules out additional usage charges. Obtain confirmation of disabled paid overages/credits before evaluation, or a separately authorized cost policy.

## Isolation boundary

- Pi help exposes separate agent directory and switches for extensions, MCP, context files, skills and tools. These can reduce inherited context but are not an OS filesystem sandbox.
- Pi's official containerization.md describes Docker, Docker Sandboxes, OpenShell and Gondolin. docker, sbx, openshell and qemu-system-aarch64 were not found on the current PATH. That does not prove they are absent from the machine. Nothing was installed or configured.
- sandbox-exec is available, but no custom profile was created, validated or used. Building a new sandbox system is not implicitly authorized.
- Claude Code help documents restricted mode with confined file tools and reduced settings, and safe-mode with subscription auth retained but custom skills disabled. Bare mode explicitly excludes OAuth/keychain and therefore is not automatically suitable for this subscription-only evaluation. A supported combination preserving the intended skill and excluding private global context has not yet been verified.
- Codex exec documents ignore-user-config while retaining auth in CODEX_HOME, and shell sandbox controls. This alone does not establish exclusion of all inherited instruction/skill sources or narrow read confinement. No sandbox policy was applied or claimed verified.

Disabling all skills and pasting the skill text would not prove project-local installation/discovery. A write-only restriction would not prove private-read confinement. Neither is substituted for the required clean evaluation.

## Preserved boundaries

No real vault, source transcript, credential file, global configuration or user skill installation was copied or modified. The initial preflight selected no evaluation model; the later limited Pi probes explicitly used the configured openai-codex default model. Only limited Pi preview evidence was recorded after the initial preflight. No package review or compatibility pass was fabricated. The full matrix remains Not run throughout.

## Required next decision

Confirm whether paid usage beyond the existing Claude and ChatGPT allowances is disabled. Continue only with a supported isolation/authentication setup; report any remaining technical blocker before launching a runtime. Do not install isolation infrastructure or weaken permissions without separate authorization. Any scoped-down evaluation or supported-runtime change requires an explicit Navigator decision.
