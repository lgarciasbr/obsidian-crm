# Plan — TS-026

## Objective

Deliver one optional, instruction-first conversation-capture skill for a solo Obsidian professional, implementing the accepted TS-025 workflow without adding AI or network behavior to the plugin.

## Scope

- Create `skills/crm-capture-conversation/SKILL.md` with matching portable name/description metadata, bounded triggers, exclusions and the capture workflow. No host-specific dynamic commands or broad allowed-tools declarations.
- Bundle only necessary references inside that folder: an original synthetic source-to-preview example and a compact authority/failure checklist. Operational instructions must not depend on roadmap files or the maintainer's private guide.
- Create `skills/README.md` with explicit Pi, Claude Code and Codex project/user installation locations, invocation, complete-folder copy, collision/customization checks, update/uninstall boundaries, provider privacy and unverified-runtime status.
- Add `tests/skills.test.ts` and, only if needed for reuse, `tests/helpers/skill-fixtures.ts`. Test metadata, bundled references, clean-copy portability and fictional note examples using the current templates/integrity checks. Start with failing tests for testable package behavior; distinguish static assertions from model behavior.
- Cover the baseline and person-only input, pending follow-up, repeat source and adversarial text with small original synthetic fixtures/examples. Do not fabricate empirical results for the full matrix.
- Update the README's optional-integration section and Unreleased changelog truthfully, with no version bump or promise that BRAT installs agent skills.
- Record actual checks and review observations in the story; retain the remaining three-runtime and full security/usability review gates.

## Non-Goals

No plugin or schema edits, dedicated write engine, global installation/configuration, live agent/model trials, new dependencies, automated publishing, real source records, complete 31-case runtime execution, proposal/deck generation, email/calendar/WhatsApp access, commits, push or release.

## Acceptance Behavior

1. The skill works from selected input and current CRM guide, never personal paths or required Mirror/Agensi context. Missing date, company needed for an explicitly requested opportunity, ambiguous identity or unresolved authority stops affected application.
2. The workflow supports person-only interactions, existing source locations and written briefings without transcription; preserves original source bytes and never invents sales progress, terms or deadlines.
3. A single consolidated preview names every proposed file/field and backlink/task effect. Pending-action replacement is explicit. No write occurs without approval of that proposal; relevant dependency changes invalidate it.
4. Application uses only host capabilities satisfying the accepted contract. It must reread/re-enumerate dependencies, validate and read back results. No guaranteed sandbox, atomicity, race-free editing or idempotency is claimed. When enforcement or tool capabilities are insufficient, the result is preview-only; do not build an unplanned transaction subsystem.
5. Refusal and preflight failure leave records unchanged; partial writes are reported with actual written/failed/unattempted paths, without automatic destructive rollback or blind retry.
6. Package references resolve from a copied skill folder, fixture notes satisfy existing integrity checks, and tests reject malformed metadata/missing files. Static tests are not prompt-injection or three-runtime validation evidence.
7. Public documentation uses English, fictional examples and truthful installation/privacy limitations. No third-party skill wording, code, templates or assets are imported.

## Validation Route

- Run targeted new tests, then `npm run lint`, `npm test`, `npm run build` and `git diff --check`.
- Check a clean temporary copy of the skill folder: references resolve without repository-relative runtime dependencies; no personal data, credentials, temporary links or global instructions are included.
- Inspect fixtures against template/guide conventions and deterministic integrity functions, including person-only records and unchanged pending actions.
- E2E decision: live-agent E2E is not required in TS-026; it remains mandatory in TS-027. No runtime-support pass is inferred from local tests.
- Navigator route: inspect the synthetic example, its consolidated preview, the write-capability boundary and the refusal/partial-failure output format.
- Pass: Navigator accepts the local skill candidate as the implementation to exercise in TS-027, with passing required checks and explicit unverified runtime status.
- Fail: schema drift, private data, broken copy portability, missing authority/approval behavior, unsupported safety promises or required check failures block acceptance.

## Implementation Contract

Use existing TypeScript test conventions and schema authority. Keep scripts absent unless a separately approved concrete need emerges. Use exact scoped file changes, preserve migration/history work and user modifications, and never install into the maintainer's global skill directories or real vault. Implement only this story after approval; do not consume neighboring story authority. No commit or publication is authorized.

## Stop Conditions

Stop on a need for a new write engine, schema/product change, missing deterministic capability presented as safe writing, private data, unresolved guide conflict, failed required checks without a clear scoped fix, or a new external/paid action.

## Approval Gate

- active checkpoint: `after_plan`
- pending confirmation: `navigator_approval`
- Implementation starts only after approval of this authored Plan.
- Validation acceptance, debt decisions, history actions and publication remain separate gates.
