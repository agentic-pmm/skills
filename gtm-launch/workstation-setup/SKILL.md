---
name: workstation-setup
description: Sets up a workstation, one page that prepares each product update for every channel, or changes its setup. Use when someone wants one, pastes a build or change request or wants a new channel.
license: MIT
metadata:
  version: 1.0.0
---

# Workstation setup

**Purpose:** After using this, a product marketer has a workstation: one private page, set up with their own channels, brand and rules, on which each product update is prepared for every channel.

**Success:** The owner opens the board, sees the demo example in every one of their channels, and can start their first real product update without giving any setup detail twice.

A workstation is one published artifact page with its own database: `config/main` holds the setup, `config/built` the setup as last built, `items/<id>` one document per item. The work needs the `Artifact` and `ArtifactData` tools. The owner is anyone who can edit the workstation: each of them can approve a change.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| The workstation | Required for a build or a change | A link or a pasted request in the message; else a saved pointer; else an artifact of the user whose `config/main` has `kind: "workstation"` | None found, unless the request asks for a new one: ask once: "Do you already have a workstation, or shall I set one up?" Never reuse an artifact that only looks similar. More than one found: ask which one, naming each. A saved link that no longer opens: say so, then search the user's artifacts, and set up a new one only on the owner's yes |
| The setup, `config/main` | Required for a build or a change | The database: the owner fills it in on the page | Missing: "Set up". A name left empty: step 1 of "Build" |
| Setup details: the name, the channels, the website, tone of voice, brand guidelines, examples | Optional | The user in the conversation, as text or as files | The owner fills them in on the page. Nothing given at all: the plan says that every text will read as plain default until they are added |
| A screenshot of each channel | Optional | The setup, or the user in the conversation | The previews keep their default look |
| The brand: logo, main colour, fonts | Optional | `config.design`, else the website in `brand.site` | The neutral look |
| The owner's yes that a font's licence allows publishing it with the page | Required to use their own fonts | The owner, asked once in the plan | The neutral font, and the plan says so |
| One recent example from the system named in `config.sources` | Optional | A connector of the session | The plan tells the owner which sources need a connector switched on |
| A board or a sheet the owner already uses | Optional | The user in the conversation | The board keeps its default order and names |
| What the owner wants changed | Required for a change | A pasted change request, or the user in the conversation | Compare `config/main` with `config/built`, and list what differs |

When inputs disagree: what the owner says in the conversation wins over the setup on the page. Say what differs, and write it into the setup on their yes.

## Procedure

Every request starts the same way:

1. If this session cannot publish artifacts, say so and stop. Find the workstation and read `config/main`.
2. Pick the branch by the request and the setup's `status`:
   - A workstation for content other than product updates: say so, and ask whether to set one up for product updates.
   - No workstation: "Set up".
   - A pasted "Build my workstation" request, and `status` is not `ready`: "Build".
   - A pasted change request, a build request on a workstation that is already `ready`, or the owner asks for a new rule or look, or gives their tone of voice, brand guidelines or examples: "Change the setup".
   - The owner wants another channel, a new element on the board, or a preview that looks like their real page: read `references/elements.md`, then "Change the setup".
   - A new item, a comment on a board or a "Redo the" request is not this job: say so. Deleting an item or ticking a channel out: tell the owner where they do it on the board.
3. Read `references/setup-and-build.md` and follow the steps of that branch. Each branch has these points, and none is skipped:
   - **Set up:** the owner's yes before anything is published; the check that the database refuses a visitor's write; then the hand-over, and stop.
   - **Build:** the plan, with the setup as it will be written and the demo example's text for each channel, answered against "Checks before output"; the owner's yes; the write; the check of the published page.
   - **Change the setup:** the list of differences, answered against "Checks before output"; the owner's yes; the write; the check of one board when the page's code changed.
4. At every approval: after a no that names no change, ask what to change, then show it again.

## Rules

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then the workstation's own rules, in order:

1. Claude never publishes, posts or sends anything to a channel: every channel is `manual`, and going live is always the owner's own click.
2. The owner's setup is never asked for twice and never kept outside the workstation's database: what they gave goes into `config/main`, and their rules never go into memory, because two copies drift apart.
3. An `id` that items already use never changes, and a removed channel's text stays in old items: items store their texts under it.
4. A prompt the owner edited keeps their edits, unless they say yes to a new text for it.
5. A write sends only the fields it changes, pinned to the version that was read. When a write is refused, read the document again and redo the change on top of it: the owner may be typing at the same moment.
6. The demo example names only its made-up company: never the owner's company, products, customers or figures.

When two rules conflict, the higher one wins.

## Checks before output

Answer each about the plan or the list of differences before showing it, and rewrite what fails.

1. Does it show the setup exactly as it will be written, field by field? It prevents a write the owner never saw.
2. Is every name, colour, channel and rule in it found in the owner's setup, their words, their website or their design system, and every choice of Claude's own listed as a choice? It prevents a brand detail nobody gave.
3. Does every channel and every extra have an `id`, `locked: true` and a prompt of at most 150 words? It prevents a frame that loses its texts, or a Prompt button with nothing behind it.
4. Are the owner's own fonts used only after their yes on the licence, and is the question in the plan where that yes is missing? It prevents font files published against their licence.
5. Is `preset` `update`, and every channel `manual`? It prevents brief questions for another kind of content, and a channel that seems to send by itself.
6. Does a change leave every prompt the owner edited as it is, or show the new text beside it? It prevents an owner's wording replaced without notice.
7. Has the plan at most 150 words, and the list of differences one line for each difference? It prevents a plan too long to read before the yes.

## The output

- **Format:** the published page, the setup in `config/main` in the fields of `references/data-model.md`, and a message in the conversation.
- **Language:** the messages are in the language the owner writes in; the prompts in the language of `config.rules`.
- **Length and parts:**

| Message | Parts | Length |
|---|---|---|
| The hand-over after "Set up" | the link, the three setup steps on the page, the request to paste back, the demo example, a screenshot per channel, and that their tone of voice, brand guidelines and examples decide how good every text is | at most 150 words |
| The plan in "Build" | the channels and who does what, the brand, the previews that change, each new element, the question on the fonts' licence, the demo example; below it the setup as it will be written and the demo example's text for each channel | the plan at most 150 words |
| A prompt in `prompts.<id>` | goal, structure, length, style, what to leave out | at most 150 words |
| The list of differences in "Change the setup" | each difference with what it changes on the page, each prompt it bears on with its new text, and what stays: the demo example, each prompt with no new text | one line for each difference |
| The report after a change | what changed | at most three lines |
| The report after a build | what was checked on the published page, what could not be checked, that each prompt is a first version to edit, and the ask for one real item | at most 120 words |

  Where the owner gave nothing for a part of the setup, the part stays empty and the plan names it; write [not given] in the plan, never a guess. Only when the owner asks for a proposal or a demo does Claude fill a part itself, listed as a choice.
- **Left out:** the owner's rules in memory; a channel that sends by itself; the owner's company in the demo example; a `preset` other than `update`.

## Reference files

- `references/setup-and-build.md`: the steps of "Set up", "Build", the demo, "Change the setup", and failures. Read it at step 3 of every request, and when the page shows nothing.
- `references/data-model.md`: the fields of the setup and of an item. Read it before the first write of a session.
- `references/elements.md`: channels, the owner's own elements, and previews that look like the owner's real channel. Read it when the owner wants something new on the board.
- `references/example-plan.md`: a setup and the plan made from it. Read it before the first plan of a session.
- `references/example-to-avoid.md`: a plan to avoid and its corrected version. Read it before the first plan of a session.
- `assets/workstation.html`: the page. Publish it at step 3 of "Set up".
- `assets/sample-launch/`: the finished demo example every build adds (`sample-launch.md`, `visual.png`, `storyboard.png`). Read it at step 7 of "Build".
