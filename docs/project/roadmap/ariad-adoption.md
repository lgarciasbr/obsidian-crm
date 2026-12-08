# Ariad Adoption

This project uses Ariad-governed Builder Mode. The Navigator authorized formal runtime adoption and preparation of DS-006; `mirror build adopt --journey obsidian-crm --method ariad` confirmed adoption for this journey.

## Method

- adopted method: ariad
- journey: `obsidian-crm`
- canonical roadmap: `docs/project/roadmap/index.md`
- story templates: `docs/project/roadmap/templates/`
- new planned delivery: [DS-006 — Portable Free CRM Skills Pilot](ds-006/index.md)

## Boundaries

Runtime adoption and roadmap authoring do not pull a story, approve an implementation Plan, implement, validate, commit, push, or release. No delivery cursor was created or synced during the initial adoption preparation.

Before migration, the installed Ariad runtime resolved the roadmap to `docs/project/roadmap/`, while this repository used `docs/development/roadmap/`. Source inspection confirmed that `roadmapPaths()` in the runtime's `ts/src/builder/pullCandidates.ts` constructs that fixed path; `storyPaths.ts` uses the same resolver for package discovery and creation. The advertised resolution-layer labels do not establish a working roadmap-path override. No supported override was found in the targeted inspection.

The Navigator subsequently authorized migration to the runtime-supported path. The entire existing roadmap directory was moved to `docs/project/roadmap/`; all 130 files were compared by relative path and SHA-256 immediately after the move and were identical. The development-history entry point was updated. Internal relative links keep the same depth and destinations. Adoption metadata is updated separately from the unchanged story history. No duplicate tree, compatibility symlink, runtime patch or global configuration was introduced. Do not recreate the former roadmap directory.

After migration, the delivery cursor was synced with stepwise cadence and story-by-story flow. TS-025 was pulled and prepared; Ariad confirmed that the canonical roadmap index is present. Because TS-025 previously existed only as a reserved table row, Pull reported no authored package; its code and title were checked against both roadmap tables before Plan. The runtime then created one TS-025 package, whose Plan artifacts were authored. The Navigator subsequently approved the TS-025 Plan. The contract and evaluation matrix were authored and accepted by the Navigator. The Navigator confirmed no additional debt action and closure of TS-025 without commit. TS-026's Plan was subsequently approved and its instruction-only skill candidate implemented locally with five new package/template tests. Lint, all 103 tests and build passed. Navigator validation of TS-026 was accepted, and the Navigator confirmed no-action Debt Review and closure without commit; no runtime behavior evaluation, history action or publication has been performed.

Keep the existing DS-005 validation and historical Done decisions unchanged. DS-006 implements optional external agent skills; the plugin's no-AI/no-network boundary remains in force.
