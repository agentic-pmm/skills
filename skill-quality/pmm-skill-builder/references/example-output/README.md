# Battle card

Writes a one-page battle card on one competitor, for a product marketer who hands it to the sales team. You give it what the competitor says about itself and what your product does that theirs does not. It gives back one page with four headings: Where they are strong, Where we win, Landmines, Proof. It stops and asks when one of the things it needs is missing.

## What you need

The text of the competitor's public pages, or a snapshot of them, and a few lines on what your product does that the competitor's does not. Proof points and notes from sales calls help if you have them. The skill relies on no setting or tool beyond Claude itself.

## Install

**In the Claude app.** Open Customize, then Skills. Click "+", then "Create skill", then "Upload a skill", and choose the file `battle-card.skill`. Switch the skill on. If the app asks for a ZIP file, rename the file so that it ends in .zip: it is the same archive.

**In Claude Code.** Copy the folder `battle-card` into `~/.claude/skills/`, so that the skill file sits at `~/.claude/skills/battle-card/SKILL.md`. If you have only the .skill file, rename it so that it ends in .zip and unpack it first.

## How to ask for it

- "Can you make a battle card on Clockwell for the sales team? Their pages are attached."
- "I need a one-pager to help reps sell against Clockwell."

To be sure Claude uses it, name it. In the Claude app, start the request with "Use the battle-card skill to". In Claude Code, type `/battle-card`.

## Not for this

- A comparison page for your website. Ask Claude for that directly.
- A note on what a competitor changed. This skill writes a card from the pages you give it, and it does not compare two dates.

## About this version

- **Version:** 2
- **Model:** Opus 5.5
- **Examples:** supplied by the author

Changes, the newest first:

- Version 2, 17 November 2026: the standard's rules on documents and on corrections added; the rules ranked; at most three weaknesses in place of every weakness in full; what the user's product does became something the user must give; the banned words moved into a file; an example to avoid and what a card leaves out added. Why: the Grader judged nine parts of the standard and two of its rules not met. Case: the Grader's report of 17 November 2026 on version 1.
- Version 1, 3 November 2026: the first version, with the landmines added after the sales team asked for them. Why: reps asked for one page per competitor before their calls.
