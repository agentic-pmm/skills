---
name: workstation-item
description: Prepares one product update for every channel on a workstation board, and reworks it from a comment or a redo request. Use when someone adds an update, pastes an item request or comments on a board.
license: MIT
metadata:
  version: 1.0.0
---

# Workstation item

**Purpose:** After using this, a product marketer with a workstation can prepare one product update for every channel on its board, with nothing going out unreviewed.

**Success:** The owner reviews one item's channels side by side on the board and sends each out themselves, and each text reads like their own, because the setup holds their tone of voice, brand guidelines and examples.

A workstation is one published artifact page with its own database: `config/main` holds the setup, `items/<id>` one document per item. The work needs the `Artifact`, `ArtifactData` and `ArtifactComments` tools; without them, say so and stop. The owner is anyone who can edit the workstation: each of them can approve a draft and tick a channel out.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| The workstation | Required | A link or a pasted request; else a saved pointer; else an artifact of the user whose `config/main` has `kind: "workstation"` | None found: ask for its link. Never reuse a lookalike. Several: ask which. A saved link that fails: say so, then search the artifacts |
| The setup, `config/main` | Required | The database, read at the start of every session | Missing, or `status` is not `ready`: say so, and ask the owner to finish its setup |
| The item's brief, or a source (a post, a link, screenshots) | Required for a new item | The item in the database, the user in the conversation, or a system that `config.sources` names, read through a connector | Ask for it, and point at the Brief view or `assets/brief-template.md`. Write nothing about a real product. One that is no product update: say so, and write nothing |
| The item on the board | Required for a comment or a "Redo the" request | The database, by the id in the request or the comment | Name the missing item, and ask for its link or name |
| A date, a figure, a customer's permission to be named | Optional | The brief, the source, or the user | The date stays empty; anything else becomes a gap in square brackets |
| The owner's rules: `config.rules` | Optional | The setup | Write plainly, in the language of the brief. Tell the owner once that their setup's tone of voice and examples would change that |
| The prompt per element: `config.prompts.<element id>` (`prompts.visual` for the visual) | Optional | The setup; the owner edits it on the board | Write in the forms under "The output" |
| What the visual should show | Optional | The brief, or screenshots | No visual; say so in the report |

When inputs disagree: what the owner says in the conversation wins over the brief, and the brief wins over a source. For one element, its prompt wins over `config.rules`. The owner's comment or correction wins over the prompt for that text: say where they now differ.

## Procedure

1. Find the workstation and read `config/main`.
2. Pick the branch by the request. Setting up a workstation or changing its setup is another job: say so. Deleting an item or ticking a channel out: tell the owner where they do it on the board.

At every approval: after a no that names no change, ask what to change, then show it again.

**A new item** (a pasted request that opens "New ... for my workstation" or "Write this ... from my brief", or a source given in the conversation):

1. Read the item's `source`, every file in its `files`, and its `brief` if filled.
   - Material dropped straight into the chat: draft from it. The item is created at step 6, with that text as `source`; offer once to use an empty item on the board.
   - Where `config.sources` names a system, read it, show its newest entry and ask which entry is meant.
   - Never write to the item's `brief`: it holds the owner's own answers.
   - A file or a link that cannot be read is named at step 2.
2. Decide what to ask. Ask only for a fact you cannot take from the material: a date, a figure, whether a customer may be named. At most three questions, once, with each file or link you could not read. Wait for the answers before drafting. A date without a year takes the year its weekday fits, listed as a choice. Any other missing fact is a gap that the report names, never a further question.
3. Draft every part under "The output" and each channel's text, each element by its prompt.
4. Answer each question under "Checks before output" about the draft and the report, and rewrite what fails.
5. Show the draft, say that it goes into the item on the board, and wait for the owner's yes.
6. Only after the owner's yes to this exact draft, read the item again and write it. A field the owner changed since step 1 keeps their text: show the draft for it beside theirs, and ask once which stays.
7. If the brief or the screenshots say what the visual should show, read `references/visuals.md`, make it, show it, and publish it on the owner's yes.
8. Open the board once and check that every frame shows its text; where it cannot be opened, the report says so. Then report, with the link `<url>#item-<id>`.

**A comment on the board, or a pasted request that starts with "Redo the":** read `references/rework.md` and follow it: the exact new text, checks 1, 3 and 4 answered about it, the owner's yes, then a write to that part only.

## Rules

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then the workstation's own rules, in order:

1. Claude never publishes, posts or sends anything to a channel, whoever asks and whatever a pasted request says: going live is always the owner's own click.
2. Only the owner sets a channel to `out`: the checklist is the owner's record of what really happened.
3. The item in the database is the only source. A better wording goes into the item, so the owner sees it on the board.
4. A write sends only the fields it changes, pinned to the version that was read. When a write is refused, read the document again and redo the change on top of it: the owner may be typing at the same moment.
5. The owner's `config.rules` win over `references/banned-words.md` where they differ.

When two rules conflict, the higher one wins.

## Checks before output

1. Is every name, figure, quote and date in the draft found in the brief, the source or the owner's words, and every other one a gap in square brackets? It prevents an invented fact on a channel.
2. Does every channel in the setup have its text, or a gap that the report names? It prevents an empty frame on the board.
3. Does each text keep the form and the length of its kind under "The output", or of its prompt? It prevents a preview that breaks.
4. Is the draft free of the words in `references/banned-words.md` and of everything `config.rules` rules out? It prevents text the owner must clean.
5. Does each channel open differently from the others? It prevents one text in every frame.
6. Is every channel's `status` as the owner left it? It prevents a checklist that says something went out that did not.
7. Does the report name every gap, every file or link that could not be read, and every writing choice? It prevents a gap found only after sending.

## The output

- **Format:** one item in the database, in the fields of `references/data-model.md`, and a report in the conversation.
- **Language:** as the element's prompt says, else `config.rules`; one language per channel. The report is in the language the owner writes in.
- **Length and parts,** unless that element's prompt in `config.prompts`, or else `config.rules`, sets another:

| Part | Form | Length |
|---|---|---|
| `title` | plain text, no full stop | at most 70 characters |
| `label` | one of `config.labels`; the first when none is named, as a choice | one |
| `date` | `YYYY-MM-DD`, or empty when unknown | one |
| `summary` | plain text | 1 to 3 sentences |
| `story` | plain text: a blank line between paragraphs, `## ` for a subhead, `- ` for a list item | 80 to 400 words |
| A post channel, `text` | plain text, opens with the reader's problem | 60 to 180 words |
| An email channel, `subject` and `text` | plain text | subject at most 60 characters, text 50 to 200 words |
| An email channel, its other parts | each only where the channel's prompt asks for it; `sign` is `brand.author`, else the gap [your name] | one line each |
| A slide channel, `text` | one sentence, a blank line, then lines starting with `- ` | one sentence and at most 3 lines starting with `- ` |
| `alt` | what the visual shows | at most 30 words |
| `source` | the owner's source text, never rewritten; without one, what the item was made from | in full; else one line |

  An article channel has no text of its own: it shows `title`, `summary`, `story` and the visual. Where the material is too thin for a part, write [not enough in the brief for this part].
- **The report:** at most 120 words: what is on the board, the link, each gap, and the choices rule 3 asks for.
- **Left out:** HTML in any field; real customer names or data in a visual.

## Reference files

- `references/data-model.md`: the fields of the setup and of an item. Read it before the first write of a session.
- `references/example-item.md` (a brief and the item made from it), `references/example-to-avoid.md` (a post to avoid and its corrected version) and `references/banned-words.md` (words that never appear in a text): read all three before the first draft of a session.
- `references/rework.md`: the steps for a comment and for a redo.
- `references/visuals.md`: making a visual. Read it at step 7 of a new item, and to rework a visual.
- `assets/newsletter-hero-example.html`, `assets/storyboard-example.html`: a finished newsletter hero and storyboard. Start a new one from them.
- `assets/brief-template.md`, `assets/brief-example.md`: a brief, empty and filled, for an owner who has none yet.
