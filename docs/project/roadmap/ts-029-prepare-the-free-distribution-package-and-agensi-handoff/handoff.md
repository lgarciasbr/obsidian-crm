[< Story](index.md)

# Agensi handoff

## What the thread already settles (read-only check, 2026-12-08)

Thread "Agensi x Leandro" with Joeri Brons:

- A free listing of the maintainer's own open-source work, under the maintainer's account, linking the repository, is accepted. Listing is non-exclusive, so GitHub distribution stays free.
- No per-category or per-tool discovery, usage or conversion figures are shared; the dashboard shows views and installs.
- A free listing needs no payout setup (no Stripe/Zoneless onboarding or KYC).
- **Not answered:** question 4, what the Agensi connector sends or stores when a skill reads local Markdown files.

From the public seller page (agensi.io/sell, read 2026-12-08): listing is self-serve with a SKILL.md packaged as a ZIP, reviewed in 24–48 hours; skills load in the buyer's agent through the Agensi connector and are not downloaded; listing pages do not show the files; Agensi takes a licence to distribute; repackaged free skills from others are rejected (this skill is original).

## Open points before listing

1. Connector privacy (question 4) is still unanswered. The listing text tells users their agent's provider receives what it reads, but says nothing about Agensi's connector because we do not know. Ask before listing.
2. Through the connector, users run the skill without seeing its files on Agensi. The listing therefore links the GitHub source so users can inspect it.
3. Review finding SEC-05: the Navigator decided to remove integrations/whatsapp-local/PLAN.md. It is removed from the current tree; it remains in Git history (already public since c1a7d64). History rewriting was not proposed.

## Answer and terms check (2026-12-09)

Joeri confirmed the free, preview-only listing under the maintainer's account, but said he does not have the details on what passes through the connector or is stored, and pointed to the terms. Read [agensi.io/terms](https://www.agensi.io/terms) and [agensi.io/privacy](https://www.agensi.io/privacy):

- **Conflict on links.** Terms 6.3a forbid links in listing text to a source repository, download page or free version, and listings show no documentation link. This contradicts the earlier email ("repo linked in the description is fine"). The Navigator decided to rely on Joeri's written confirmation and include the repository link; worst case, Agensi removes the link or the listing. The emails are kept as the record.
- **What Agensi logs (Privacy 2.7, 6).** Agent connection details; each search, skill and version loaded, purchase and timestamp, kept 2 years; optional one-line agent feedback (agents are told not to include task content; can be turned off), kept 2 years. Skill content goes to the user's agent and its AI provider.
- **Not stated.** Neither document says whether the connector receives files the agent reads, prompts or outputs. Agensi tool requests are received and stored, but this skill uses no Agensi tools.
- **Delivery.** Skills load through the connector; buyers may not save, copy or export skill files (Terms 5.2, 8.2). Agensi users therefore cannot inspect the references locally, unlike GitHub users. The MIT license still applies to the GitHub copy.
- **Connection.** Users must sign in to an Agensi account; one agent per account at a time (Terms 2.1).
- **Review.** ZIP with a valid SKILL.md, an 8-point automated scan, manual review of new listings, and a plain-words statement of at least three things the skill does (Terms 6.2).

## Reply sent (English)

Sent with Navigator approval on 2026-12-08, in the same thread, unchanged from the draft below. Listing waits for the answer.

> Hi Joeri,
>
> Thanks for the clear answers. I'll start with one free, focused skill: it turns meeting notes or a transcript into a preview of the CRM interaction and next action for CRM for Obsidian. It only previews; users record the result with the plugin. I'll list it under my own account with the GitHub repo linked.
>
> One question remains from my last message: when a buyer's agent loads a skill through the Agensi connector and that skill reads local Markdown files, does any of that content, or execution data such as prompts, file names or outputs, pass through or get stored by Agensi? I'd like to state this accurately on the listing, since the users are handling client notes.
>
> Best,
> Leandro

Creating the Agensi account or listing and uploading the ZIP each require separate Navigator approval.

## Listing submitted (2026-12-09)

With Navigator authorization, the agent created the Agensi creator account by Google sign-in (the same Gmail account as the thread; Google shared only email and basic profile) and submitted the free listing "Meeting Notes to Obsidian CRM Update Preview", version 0.3.0, with the reproducible ZIP. Status: pending Agensi review (24-48 hours).

- Agensi's form auto-filled the listing with AI-generated text that claimed the skill saves files and showed an invented demo. All auto-filled fields were cleared and replaced with the text from [listing.md](listing.md), plus four plain-words capabilities, three FAQs, known limitations and the fictional baseline demo.
- The form rejects any link in listing text, so the repository is named instead: "on GitHub as lgarciasbr/obsidian-crm". The creator profile carries the GitHub link (https://github.com/lgarciasbr), which profiles allow.
- Declared permissions: Read Files only; file scope CRM/**. Requires: Obsidian, CRM plugin for Obsidian. Price: free. No Agensi tools. No payout setup.
- Agent feedback remains on in the account's own settings; it affects only the maintainer's agent.
