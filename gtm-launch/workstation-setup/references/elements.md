# Elements: what sits on the board, and how to add your own

A board is one row of frames, left to right:

```
Checklist · channels (article, post, email, text) · | · Visual · slides · the owner's own elements
```

Everything except Checklist and Visual is an **element** that comes from the config. There are three levels of "adding your own", from no code to a little code. Use the lowest level that does the job.

Every channel, every extra and the Visual get a **Prompt** button at the top left of their frame, without any code. It opens the text in `config.prompts.<element id>` (`prompts.visual` for the Visual): what Claude follows to make that element. The owner can edit it there. A new kind you add gets the button too.

## Level 1: the owner adds it in Setup (no code)

Setup step 2, **What you need**, is one list of everything made per item. The owner clicks a button to add an output (one click adds it, a second click removes it); the page stores it by its kind. **Something else** opens a small field for a name and a short prompt in the owner's own words: it is saved as a plain-text channel (`kind: "other"`), with the prompt in `config.prompts.<id>`. In Build, read that prompt and give the element the kind that fits it.

- An `email` channel is drawn as a real newsletter (header, hero, headline, intro, body, product visual, closer, footer). Its fields are in `data-model.md`; its hero is made per item.
- A *channel* is something that is published or sent. It gets a preview and a line on the checklist, and is saved in `config.channels`. Kinds: `article`, `post`, `email`, `slide`, `other` (plain text).
- An *extra* sits next to the channels on every board but does not go out by itself, and is saved in `config.extras`. Kinds:

| Kind | What it shows | Item data (`extras.<id>`) | Typical use |
|---|---|---|---|
| `image` | a picture with a Download button | `file`, `alt` | square or story-size visual, a chart, a storyboard for a product animation |
| `video` | a player with a Download button | `file` | screen recording, animation |
| `note` | a sticky note the owner types in | `text` | talking points, internal notes |
| `link` | a field for one link | `url` | design file, ticket, the live page |

After the owner changes Setup they paste the change request; you give the new entry a stable `id` and `locked: true`. That is all. If the owner asks in chat instead ("add a square visual to every board"), show the new entry and wait for the owner's yes, then write the entry into `config.extras` yourself.

## Level 2: make a preview look like theirs (CSS and one function)

Each kind has one build function in the page, in the `BUILD` object, and one block of CSS named after it (`.li` for posts, `.em` for email, `.cl` for articles, `.slide`). When the owner sends a screenshot of their real channel, read the published page back from the artifact (never start from a fresh copy of `assets/workstation.html`: it drops earlier changes), and change that function and that CSS block only:

- Keep the data the same. A post still reads `channels.<id>.text`; you change how it is drawn.
- Use `var(--accent)` and `var(--tint)` for brand colour, never a hard-coded hex, so a colour change in Setup still works.
- Text the owner should edit in place goes through `ed(...)`. Text that needs formatting (subheads, bullets) goes through `twoMode(...)`, which shows it drawn and swaps to plain text for editing.

## Level 3: a new kind of element (a new function)

Use this for `config.wishes` (older setups), or when the owner asks for something none of the kinds cover: a comparison table, a storyboard of six frames, a quote card, a changelog snippet to copy.

Work on the published page, read back from the artifact.

1. **Name the kind**: one lowercase word, for example `quote`.
2. **Register it** in `KINDS` near the top of the script:
   ```js
   quote: { label: "Quote card", late: true }
   ```
   `late: true` puts it after the Visual. Add `channel: true` only if it goes out and belongs on the checklist; then it lives in `config.channels` and its data in `item.channels`.
3. **Write its build function** in `BUILD`. It gets the item id, the item, the element from the config and that element's saved data, and returns one DOM node:
   ```js
   quote: function (id, it, x, c) {
     var box = el("div", "xquote");
     box.append(
       ed("xquote__t", c.text, "The quote", function (v) { saveExtra(id, x.id, { text: v }); }),
       ed("xquote__who", c.who, "Who said it", function (v) { saveExtra(id, x.id, { who: v }); }, true));
     return box;
   }
   ```
   Save with `saveExtra(id, x.id, {...})` (or `saveChan` for a channel). Only the fields you pass are written.
4. **Style it**: one CSS block, a fixed width in pixels (frames do not stretch), light background, `var(--accent)` for colour.
5. **Add it to the config**: an entry in `extras` with that `kind`, an `id` and `locked: true`.
6. **Document the data**: write the fields the kind stores into `config.kinds.<kind>` in the setup (`data-model.md`), so a later session writes the right fields.
7. **Test before publishing**: open the page file locally. It loads sample data; add your element to `demoDocs()` so the demo shows it. Show the change and wait for the owner's yes. Then publish and look at one real board.

Rules for a new kind:

- One element, one job. If it needs three unrelated fields, it is probably two elements.
- No element fetches from another system. The page cannot reach other systems; anything from outside comes in through you and is saved in the item.
- No status of its own. Status belongs to channels and is described in `data-model.md`.
- It must render with no data: show a short line that says what belongs there and how to get it ("Ask Claude to make it").

## When the owner already has a layout they like

If they show you an existing board, sheet or tool: read it, list its columns left to right, and map each one to a channel, an extra, or a new kind. Match the order and the names they already use. People recognise their own layout faster than a better one.
