# Data model

Three places in the artifact's database. Keep to these shapes: the page reads them directly, and a field with a different name or type simply does not show.

## Contents

- `config/main`
- `config/built`
- `items/<id>`
- Writes merge
- Status

## `config/main`

One document. The owner fills most of it in Setup; you complete it in Build.

```json
{
  "status": "setup",
  "kind": "workstation",
  "url": "https://claude.ai/artifact/...",
  "preset": "update",
  "name": "Product update workstation",
  "itemName": "product update",
  "labels": ["New", "Improvement", "Fix"],
  "sources": "The #releases channel, or a brief I fill in",
  "channels": [
    { "id": "website", "name": "Product updates page", "kind": "article", "mode": "manual", "locked": true },
    { "id": "linkedin", "name": "LinkedIn",            "kind": "post",    "mode": "manual", "locked": true }
  ],
  "extras": [
    { "id": "square", "name": "Square visual (1:1)", "kind": "image", "locked": true },
    { "id": "talking-points", "name": "Talking points", "kind": "note", "locked": true }
  ],
  "design": "https://claude.ai/artifact/... (the owner's design system)",
  "examples": "Links to posts and newsletters the owner likes",
  "exampleFiles": [ { "id": "<32-char asset id>", "name": "linkedin-post.png", "type": "image/png" } ],
  "brief": [ { "id": "what", "q": "What changed, in one sentence?", "hint": "Say it the way you would tell a customer." } ],
  "rules": "English, informal. No exclamation marks. Never say cheap.",
  "brand": { "name": "Acme", "site": "https://example.com", "author": "Sam", "accent": "#2F5BD0",
             "logo": "brand/logo.svg", "fonts": [ { "weight": "400 500", "file": "brand/regular.woff2" }, { "weight": "700 800", "file": "brand/bold.woff2" } ] },
  "prompts": { "linkedin": "Goal: ...\n\nStructure\n1. ...\n\nStyle\n- ...", "visual": "..." }
}
```

- `status`: `setup` until Build is finished, then `ready`. The page opens on Setup while it is not `ready`.
- `kind`: always `"workstation"`. It is how a later session recognises this artifact.
- `url`: the artifact's own link. The page cannot know it, so you write it right after the first publish. It goes into every copied request.
- `sources`: where news about a new item comes from (a product brief, a Slack channel, a page). Free text from setup step 1; empty means the owner fills in a brief per item.
- `preset`: always `update`: a workstation is made for product updates. Never set another value. Decides the default brief questions and the example brief.
- `labels`: the choices for an item's `label`. Empty array: no label anywhere.
- `channels[]`: things that go out. Each gets a preview on the board and a line on the checklist. `kind`: `article` | `post` | `email` | `slide` | `other`. `mode`: always `manual`: the owner gets it out themselves. An older setup may hold `push` and `system`; treat it as `manual`.
- `extras[]`: outputs that do not go out by themselves. The setup shows channels and extras as one list ("What you need") and stores each by its kind. They sit on the board but are not on the checklist. `kind`: `image` | `video` | `note` | `link`, or a kind you added (`elements.md`).
- `id` of a channel or extra: lowercase letters, digits, hyphens. Items store their data under it, so once items exist it must not change. Set `locked: true` in Build; the page then stops deriving the id from the name.
- `design`: link or name of the owner's design system. Use it for previews and visuals before anything from the website.
- `examples`: links or notes about example material the owner likes.
- `exampleFiles[]`: files the owner uploaded in setup step 3, or gave in the conversation (screenshots, PDFs, text), as design references. `id` is the artifact asset id; the page shows it from `/_blob/<id>`, you read it with the Artifact tool (`read`, `path`: the id). Needs the `assets` capability on the page.
- `rules`: tone of voice, language and writing rules, in one text.
- `kinds`: for each kind of element added to the page (`elements.md`, level 3), the fields it stores, such as `"kinds": { "quote": "text, who" }`. Write those fields for an element of that kind.
- Older setups may still hold `languages`, `never`, `people` and `wishes`. Follow them if present: `languages` sets the language, and `never` counts as part of `rules`. Build what `wishes` describes, then clear it.
- `brief`: the questions shown in an item's Brief view. Empty or missing: the preset's questions.
- `brand.accent`: six-digit hex. Labels and highlights inside the previews use it; the page around them keeps its own look. `brand.logo` and `brand.fonts[].file`: paths of files published next to the page.
- `prompts`: one plain text per element, keyed by the id of a channel or extra, plus `visual` for the item's visual. It says how that element is made: goal, structure, length, style, what to leave out. The board shows it behind the Prompt button on that element's frame, and the owner can edit it there. Follow it whenever you write or make that element; where it differs from the default forms and lengths, or from `rules`, the prompt wins for that element. A channel in another language names that language in its prompt. Write one key at a time (`{"prompts": {"<id>": "..."}}`), never the whole object: the owner may be editing another prompt.

## `config/built`

One document: a copy of `config/main` as it stood when the workstation was last built or changed by Claude. Comparing `config/main` with it shows what the owner changed on the page since. The page does not read it.

## `items/<id>`

One document per item. The id is short, lowercase, with hyphens (`saved-replies`), or whatever the page generated when the owner clicked New item.

```json
{
  "title": "Saved replies: answer in one click",
  "date": "2026-03-02",
  "label": "New",
  "summary": "One to three sentences.",
  "story": "First paragraph.\n\n## A subhead\n\nSecond paragraph.\n\n- a list item\n- another",
  "source": "Release post of 2 Mar plus two screenshots",
  "visual": "visuals/saved-replies.webp",
  "alt": "What the visual shows, for people who cannot see it",
  "onHold": false,
  "created": "2026-03-01T09:00:00.000Z",
  "brief": { "what": "…", "who": "…", "why": "…" },
  "channels": {
    "linkedin": { "text": "Post text" },
    "newsletter": { "subject": "Subject line", "hero": "visuals/id-newsletter-hero.webp", "heroAlt": "What the hero shows", "headline": "Headline", "intro": "Two or three sentences", "text": "Email body", "caption": "Line under the product visual", "closer": "Closing lines", "sign": "First name" },
    "slide": { "text": "One sentence.\n\n- benefit\n- benefit\n- benefit" },
    "website": { "status": "out", "outAt": "2026-03-02", "url": "https://example.com/updates/saved-replies" }
  },
  "extras": {
    "square": { "file": "visuals/saved-replies-square.webp", "alt": "…" },
    "talking-points": { "text": "Lead with the time saved." }
  }
}
```

- `date`: `YYYY-MM-DD`, or empty when unknown.
- `story`: plain text. Blank line between paragraphs, `## ` starts a subhead, `- ` starts a list item. The board draws it formatted. Never store HTML here.
- `brief`: the owner's answers, keyed by question id. Read it, never rewrite it.
- `files[]`: what the owner dropped in on the "What's new?" view, `{id, name, type}`. `id` is an artifact asset id: read it with the Artifact tool (`read`, `path`: the id). The brief questions are optional; `source` plus `files` is the usual input.
- `channels.<id>`: `text`. An email also has `subject`, `hero`, `heroAlt`, `headline`, `intro`, `caption`, `closer` and `sign`; all are optional and the newsletter leaves out a part that is empty. `sign` is `brand.author`, or the gap [your name] when the setup has none: never another name. In the demo example it is always [your name]. In an email's `text`, `## ` is a subhead and lines starting with `- ` show as highlight rows. Article channels use `title`, `summary`, `story`, `visual` instead. `url` is the link to where it is out.
- `extras.<id>`: `file` + `alt` for image and video, `text` for note, `url` for link.

## Writes merge

An `update` merges nested objects, in the page and in `ArtifactData`. So to change one channel send only that channel:

```json
{ "channels": { "linkedin": { "text": "New text" } } }
```

Sending the whole `channels` object back would overwrite an edit the owner made in another channel a second ago. Arrays (`config.channels`, `config.extras`, `labels`) are replaced as a whole: read, change, write back, pinned to the version you read. To remove a field, write it as `{"__delete__": true}`.

Pin every write to the version you read (`if_version`). The owner may be typing at the same moment.

## Status

One state per channel and nothing else. The page derives everything it shows from it.

| State | Meaning | Who sets it |
|---|---|---|
| To do | no text yet | derived: `status` empty, no text |
| Draft | text exists | derived: `status` empty, has text |
| Draft pushed | older items only: a draft sits in an outside system | nobody now: leave `status: "pushed"` and `draft` as they are |
| Out | it is live or sent | the owner only: `status: "out"`, `outAt`, optional `url` |

An item counts as Published when every channel in the config is Out. When the owner unticks a channel it falls back to Draft, or to Draft pushed on an older item with a `draft` link. Do not add other status fields (a `live` flag, notes like "live since..."): several fields that describe the same thing drift apart, and then nobody knows which one is true.
