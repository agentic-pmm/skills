# Setup and build

How to publish a new workstation, build it from the owner's setup, change the setup later, and what to do when something fails.

## Contents

- Set up: a new workstation
- Build: from the owner's setup
- Demo
- Change the setup
- When something fails

## Set up: a new workstation

The owner fills in the setup inside the page, in a guided flow they can leave and come back to. Do not interview them in the conversation as well. Setup details the owner already gave in the conversation, such as the channels, the name or the website, are never asked for again: they are written into the setup at step 4.

1. Tell the owner what will happen: a private page is published to their artifacts, with a database only they can write to, and, where they gave setup details in the conversation, those details as they will be written into the setup. Wait for their yes.
2. Take `assets/workstation.html` as the page. Do not restyle it now. Once published, the artifact holds the page: every later change to the page starts from the published page, read back from the artifact, never from a fresh copy of this file, which would drop earlier changes.
3. Publish it with `capabilities: {"db": {"rules": [{"path": "", "write": "admin"}]}, "user": {}, "downloads": true, "assets": {}, "comments": {"composer_only": true}}`. Load the `artifact-capabilities` skill first if this session has it. `write: admin` means only editors of the artifact can change data. `comments` puts a Comment button on every frame of the board: it opens claude.ai's own comment box on that frame, and the owner can send a comment to Claude from there. Leave none of these out: without `comments` the board has no Comment button, and without `user` nothing can be edited. If the publish refuses one of them, stop: tell the owner which one is missing and what the board loses without it, and do not hand the page over.
4. Seed the setup so the page knows its own address: `ArtifactData` set, collection `config`, doc `main`, data `{"status": "setup", "kind": "workstation", "preset": "update", "url": "<the artifact URL>"}`, with the setup details the owner approved at step 1 in their fields (`data-model.md`), so the page opens with them filled in.
5. Check: read `config/main` back, and try one write with `as_level: "interact"`. It must be refused. If the write goes through, or the read-back fails: stop, publish again with the capabilities of step 3, and check again. If it still goes through, tell the owner that a visitor could change the texts, and do not hand the page over.
6. If the session has memory, show the owner the link and the line "setup lives in config/main", say that they go to memory, and save them on the owner's yes. Never copy the owner's rules into memory: two copies drift apart.
7. Tell the owner: the link; that it opens on a three-step setup (name and source, what they need, design and examples) they can stop and resume; that the last step copies a request to paste back into the conversation; that the build adds a finished demo example, a made-up launch, so they see a full board before their first real item; that a screenshot per channel lets the previews look like the real thing; and that the board starts as a blank canvas: their tone of voice, brand guidelines and a few examples they like decide how good every text and visual is, and they can add them in the setup or paste them into the conversation. Then stop and wait.

## Build: from the owner's setup

Starts from a pasted "Build my workstation" request. Read `data-model.md` first. If `status` is already `ready`, do not build: follow "Change the setup", so the owner's prompts and the demo example are not written again.

1. **Read `config/main` and check it.** If the name or an output's name is empty, say exactly which fields, and offer two ways on: the owner fills them in on the page, or you propose a complete setup for them to accept. Do not ask about what you can look up, such as the field names in their system or the colours on their website.
2. **Channels.** Every channel is `manual`: the owner takes the text from the board and gets it out themselves. Do not offer drafts in another system.
2b. **Sources.** If `config.sources` names a system (a Slack channel, a Notion page, a drive folder), check that this session has a connector that can read it, and read one recent example. Tell the owner which sources you can reach and which need a connector switched on.
3. **Tidy the setup.** Give every channel and every one of the owner's own elements a stable `id` and `locked: true`. Write the rules as short lines. Keep `preset` at `update`. For an owner who writes in more than one language, propose one channel per language, such as "Newsletter (Dutch)", each with its language named in its prompt. Leave `brief` empty to use the questions that come with the kind of item, or write questions that fit this owner. Then write a first prompt for every channel, every one of the owner's own elements and the visual into `prompts.<id>` (`data-model.md`): what you will follow to make it (goal, structure, length, style, what to leave out), at most 150 words each, drawn from the owner's rules and examples. The owner reads and changes it behind the Prompt button on the board.
4. **Design.** If `config.design` names a design system the session can open, read it and use it for the previews and every visual. Otherwise take from the website (`brand.site`) the name, the main colour (`brand.accent`), and a logo. The owner's own fonts, from the website or from a design system, are used only after the owner's yes that their licence allows publishing the font files with the page: ask it once, in the plan of step 7. Without that yes, keep the neutral font. Read every file in `config.exampleFiles` (uploaded screenshots and documents of the owner's own work: fetch each with the Artifact tool's `read` and `path` set to its id) and use those, with the links in `config.examples`, as the bar for tone and look. Nothing given: keep the neutral look, and say in the plan of step 7 that `rules`, a design and examples are empty and that every text will read as plain default until the owner adds them, on the page or in the conversation.
5. **Previews.** If the owner gave screenshots, adjust that kind's build function and its CSS so the preview resembles their real channel. If they already have a board or a sheet they like, match its order and its names. Keep each change inside the preview.
6. **Their own elements.** The outputs chosen in the setup that do not go out by themselves (a visual, a storyboard for a product animation, notes) are stored in `config.extras` and work as they are. For what stands in `config.wishes`, build a new kind, as `elements.md` describes, then clear the field.
7. **Show the plan and wait.** In at most 150 words: the channels and who does what, the brand, the previews you will change, each new element, the question on the fonts' licence where the owner has fonts of their own, and the demo example that lands on the board. Below the plan, show the setup as you will write it and the demo example's text for each channel. Wait for the owner's yes.
8. **Write and publish.** Write the setup, publish the logo and the fonts next to the page under `brand/`, set the page's `<title>` to the workstation's name, publish to the same link, and set `status: "ready"`. Then save a copy of the setup as written to `config/built`.
9. **Demo example.** Add the finished demo example from `assets/sample-launch/sample-launch.md`: publish its two images under `visuals/`, and write `items/sample-launch` with the text for each of the owner's channels by its kind, following that channel's prompt where the file has no text for its kind. The owner's yes to the plan in step 7 covers it: it is part of the build, its title starts with "Demo example:", and it says nothing about the owner's company or products. It shows the owner a finished board to read, edit and comment on before their first real item.
10. **Check.** Open the published page, or the local file with the same data, and look at the overview, one brief and the demo example's board: every frame shows its text, the Comment button sits on every frame, and a text can be clicked and edited. Fix what is broken. Tell the owner what you checked and what you could not.
11. Tell the owner the demo example is there to look at, edit and comment on, and that they can delete it. Say that each prompt behind a Prompt button is a general first version that they should edit to fit their own channel, and that a prompt wins over the general rules for its own element. Then ask for one real item to do together.

## Demo

When the request says "as a demo", or the owner says to make it up:

1. Fill every gap in the setup with a choice of your own.
2. Show the complete setup once, each choice listed as a choice, and wait for the owner's yes.
3. Follow "Build" from step 2. It adds the demo example (Build, step 9) as for any workstation. Ask nothing about the demo example: its texts come from `assets/sample-launch/sample-launch.md`.

When an owner who deleted the demo example asks for it again:

1. Say that it will be added from `assets/sample-launch/sample-launch.md`, and wait for their yes.
2. Add it.

## Change the setup

Starts from a pasted change request, or from the owner asking for a new channel, element, rule or look, or giving their tone of voice, brand guidelines or examples in the conversation. Those go into `rules`, `design` and `examples`, and into the prompts in `prompts.<id>` they bear on.

1. Read `config/main` and compare it with `config/built`, the setup as last built. Without `config/built`, compare with what the page and the prompts show.
2. List the differences and what each changes on the page. Where `rules`, `design` or `examples` changed, list each prompt the change bears on with its new text; a prompt the owner edited keeps their edits unless they say yes to the new text. Say what stays as it is: the demo example, and each prompt for which there is no new text. Wait for the owner's yes.
3. Apply them. A file the owner gave in the conversation, such as a brand guide or screenshots of posts, is uploaded as an asset of the artifact and listed in `exampleFiles`; where this session cannot upload it, say so, and ask the owner to drop it into the setup's last step. A new channel or element gets an `id` and `locked: true`. A removed channel stays in the data of old items: never delete their text.
4. Publish the page again only if its code changed, and check one board afterwards.
5. Save the setup as it now stands to `config/built`. Say what changed in at most three lines.

## When something fails

- **A write is refused:** the document changed since it was read. Read it again and redo the change on top of the new version. Never force yours over the owner's edit.
- **The page shows nothing:** check that `config/main` exists and that the page was published with the `db` capability.
- **A change needs testing:** open the page file in a browser. Without Claude it loads sample data, and `?setup` shows the setup.
