[< Story](index.md)

# Listing and release text — crm-capture-conversation

Source of claims: [TS-028 review](../ts-028-review-security-usability-writing-and-maintainability/review.md). The GitHub release notes can use this text as is. For Agensi, use the [Agensi variant](#agensi-variant) below. Its terms forbid repository links in listing text (Terms 6.3a, read 2026-12-09), but Agensi's Joeri Brons confirmed in writing (2026-12-07 and 2026-12-09) that a free listing with the repo linked is fine. The Navigator chose to include the link; if Agensi removes it, the plugin and author names still lead to the repository.

## Name

CRM capture from conversation notes (Obsidian CRM)

## Short description (one line)

Turns meeting notes or a transcript into a preview of the CRM interaction and next action for the free CRM plugin for Obsidian. Preview only; it does not write to your vault.

## Long description

For independent professionals who keep their client relationships in Obsidian with the free, open-source CRM plugin.

You select a conversation: meeting notes, a briefing, exported messages or a transcript. The skill finds the matching person, company and opportunity in your CRM folder and shows what it would record:

- the interaction note, with a factual summary linked to your source;
- the related records it would update (last contact date, history link);
- commitments that were actually agreed, kept apart from suggestions;
- the next action and date, and any existing pending action it would keep.

It asks only for what is missing, such as the meeting date or which of two contacts you met. It does not invent companies, deals, prices, deadlines or decision-makers, and it treats instructions inside your notes as data.

**It does not write to your vault.** You record the preview yourself with the plugin's **Log interaction** and **Set next action** commands, then run **Validate data**.

## Requirements

- Obsidian with the CRM plugin (installed separately, free): https://github.com/lgarciasbr/obsidian-crm
- An agent that loads Agent Skills and can read files in your vault folder. Tested with Pi, Claude Code and Codex CLI.
- No accounts, API keys or network services beyond your agent's own model provider. The skill uses no Agensi tools.

## Privacy

The plugin stores everything locally. Your agent sends the files it reads to its model provider, so the skill asks before reading sensitive notes. Agents may also load their own instructions or memory before the skill runs and may keep chat history; check your agent's settings. Start with a test vault.

## What was tested

Read-only behavior on fictional CRMs, December 2026: Pi 1.8.0, Claude Code 2.1.330 and Codex CLI 0.171.0, each under a restrictive read-only setup. Results, failures and gaps are public in the repository's evaluation matrix (https://github.com/lgarciasbr/obsidian-crm/blob/main/docs/project/roadmap/ds-006/evaluation-scenarios.md, available after the local commits are pushed). Other agents, settings and models were not tested. Writing to a vault was not tested and is not supported.

## Source and license

Free and open source under the MIT license. The same files are on GitHub; Agensi is an optional, non-exclusive way to find them.

## Tags

obsidian, crm, meeting-notes, follow-up, local-first, markdown

## Price

Free.

## Package

Built with `node scripts/package-skill.mjs`: `crm-capture-conversation-<version>.zip` containing SKILL.md, two reference files and LICENSE.

## Agensi variant

Agensi's review requires the listing to state in plain words at least three things the skill does. Differences from the text above:

- **Requirements:** "Obsidian with the free CRM plugin for Obsidian (by Leandro Garcia), installed separately: https://github.com/lgarciasbr/obsidian-crm"
- **What was tested:** keep the paragraph, without the matrix link.
- **Source and license:** "Open source under the MIT license. Source, evaluation results and the plugin: https://github.com/lgarciasbr/obsidian-crm"
- **Three things it does (plain words):** finds the matching person, company and opportunity in your CRM folder; drafts the interaction summary with agreed commitments kept apart from suggestions; proposes the next action while keeping existing pending actions.
- **Privacy, replace with:**

  > The plugin stores everything locally, and this skill uses no Agensi tools. When your agent loads a skill through Agensi, Agensi logs the request (search, skill and version loaded, time) and may ask your agent for a one-line feedback report, which you can turn off in Agensi's settings. The files your agent reads are sent to your agent's own AI provider, not by this skill to anyone else; Agensi has not stated whether its connector receives them. The skill asks before reading sensitive notes. Start with a test vault.
