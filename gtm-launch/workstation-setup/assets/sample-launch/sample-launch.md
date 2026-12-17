# Demo example

## Contents

- Files
- Core fields
- The brief behind it
- Text per channel kind
- Keep it generic
- Status

A finished item that every new workstation gets at the end of Build, whatever the owner makes and whoever their brand is, so the owner sees how a board looks before their first real update. Tallybird is a made-up company and Launch boards a made-up feature. Nothing here is about the owner's products.

Write it as `items/sample-launch`. Its title starts with "Demo example:", its summary opens with "Demo example:" and its `source` says it is a demo, so it never reads as real news. The owner deletes it whenever they like.

## Files

Publish both next to the page, then point the item at them:

| File in this folder | Publish as | Set |
|---|---|---|
| `visual.png` (2400 by 1120) | `visuals/sample-launch.png` | `visual`, `alt` |
| `storyboard.png` (3200 by 1920) | `visuals/sample-launch-storyboard.png` | `extras.<id>.file`, `alt` of an image extra whose name says animation or storyboard |

Leave out the storyboard if the setup has no such extra. For any other image extra, leave it empty: the empty frame shows what belongs there.

## Core fields

- **title:** Demo example: Launch boards, one brief for every channel
- **date:** the Monday of the current week, `YYYY-MM-DD`
- **label:** the first of `config.labels`, or empty when there are none
- **summary:** Demo example: a made-up launch by the made-up company Tallybird, to show how a finished item looks. Write your product update once, and see it ready for every channel on one board.
- **source:** Demo item: a made-up launch by a made-up company (Tallybird). Delete it whenever you like.
- **alt:** A banner that reads One brief. Every channel., with small cards for a changelog, a LinkedIn post and a newsletter, each with a Prompt button.
- **story:**

```
Product marketers at Tallybird customers told us they wrote the same update four times: once for the changelog, once for LinkedIn, once for the newsletter and once for Slack. Each version drifted a little.

## How it works

- Write one short brief: what changed, for whom, why it matters
- Every channel gets its own draft, side by side on one board
- Change a prompt or leave a comment, and the draft follows

## Why we built it

One update should read the same everywhere, in the form each channel needs. You review every text and send it yourself.
```

## The brief behind it

Use these answers as the brief when you write a channel below that this file does not cover, following that channel's prompt in `config.prompts`.

1. **What:** You can now write a product update once and get it ready for every channel on one board.
2. **Who:** Product marketers at Tallybird customers, on every plan.
3. **Why:** They told us they wrote the same update four times, once each for the changelog, LinkedIn, the newsletter and Slack, and each version drifted a little.
4. **How:** Write a short brief: start with three answers, what changed, why it matters and what the picture should show. Every channel gets its own draft side by side. Change a prompt or comment, and the draft follows. You review every text and send it yourself.
5. **When:** Live for everyone from Monday [the date above].
6. **Picture:** The board with channel cards next to each other.
7. **Proof:** none. Do not invent a figure.
8. **Avoid:** No real company, customer or figure.

## Text per channel kind

Use the text for each channel in the setup by its kind. Where the owner's channel names a channel the text mentions (LinkedIn, newsletter, Slack), swap in the names of the owner's own channels.

**post**

```
You write a product update once for the changelog. Then again for LinkedIn. Then for the newsletter. Then for Slack.

By the fourth version, the story has drifted.

That is why we built Launch boards. You write one short brief: what changed, for whom, why it matters. Every channel gets its own draft, next to each other on one board.

Not happy with the LinkedIn version? Change its prompt, or leave a comment, and the draft follows.

You still review every text and press send yourself.

Live for every Tallybird plan from Monday [date].
```

**email**

- subject: New: write your update once, ready everywhere
- headline: One brief. Every channel.
- intro: Writing the same update four times means every version drifts a little. From Monday, you write it once.
- text:

```
Launch boards turn one short brief into a draft for every channel you use, side by side on one board.

## What you can do now

- Write one brief instead of four documents
- See every channel's draft next to each other
- Change a prompt or comment, and the draft follows

Nothing goes out by itself: you review every text and send it yourself.
```

- caption: Every channel on one board, ready for your review.
- closer: Try it with the next update you ship. Start with three answers: what changed, why it matters and what the picture should show.
- sign: [your name]

**slide**

```
Write your update once, ready for every channel.

- One brief instead of four documents
- Every channel's draft side by side
- Change a prompt or comment, and the draft follows
```

**other** (plain text: a team message, a changelog line and the like). Follow the channel's prompt if it has one; otherwise this team message:

```
New: Launch boards are live
Write one brief and get a draft for every channel on one board.
Tell customers it saves writing the same update four times.
Questions? Ask in [where the team asks questions].
```

**article:** no text of its own. It shows the title, summary, story and visual above.

**note** extra: Lead with the rewrite it saves, not with the board.

**link** extra: leave empty.

## Keep it generic

The texts and both images name only Tallybird. Never add the owner's company, product, customers or figures to the demo example, and never redraw its images in their brand: the page frames it in their colour, logo and font by itself. Swap only channel names, as above.

## Status

Leave every channel's `status` empty, as for any item. The sample is never marked out.
