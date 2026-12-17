# Visuals (optional)

Each item can have one visual: the picture on its card and in the post and article previews. This part needs a session that can run a browser to take screenshots (for example Playwright). Without one, skip it and tell the owner they can send an image for you to publish instead.

## The approach

Rebuild what the picture should show as a small HTML page, then take a screenshot of it. This beats using the owner's raw screenshots for two reasons: real screenshots usually contain real names and data, and an HTML source can be changed in a minute when the product or the wording changes.

1. Ask what the visual should show, or take it from the screenshots the owner gave.
2. Build one HTML file per item. Use the owner's brand colour and font. Fill it with **sample data**: invented names, round numbers, generic company names. Never copy a real customer's name, email, ticket text or figures from a screenshot, not even blurred. Then check the visual against the owner's own rules: `config.rules`, and `config.never` in an older setup.
3. Render at 2x for sharpness, at a fixed size (1200 by 800 works for cards, posts and articles). Save as webp.
4. Publish the file next to the page through the Artifact tool's `files`, as `visuals/<item id>.webp`. Files you leave out of a publish are kept.
5. Set the item's `visual` to that path and write an `alt` text that says what the picture shows.

## Keeping sources findable

Keep every source with the page: publish it next to the page through the Artifact tool's `files`, one folder per item, named after the item id:

```
sources/visuals/<item id>/visual.html
sources/visuals/<item id>/render.mjs
```

A later session reads the source back from the artifact (Artifact tool, `read`, `path` set to the file). When a visual needs a small change three weeks later, the source has to still exist, and the id in the folder name is what tells you which published file it produced. A source holds sample data only, as the visual does.

## Text inside images

Text baked into an image is not translated with the rest of the item. If the setup has channels in more than one language and the visual explains something in words, either keep the words out of the image, or render one image per language.

## Extra visuals

An extra of kind `image` (a square or story-size version, a chart) is made the same way from the same source: add a second page size to the item's HTML instead of starting over, render it, publish it as `visuals/<item id>-<extra id>.webp` and set `extras.<extra id>.file` and `alt`.

## Newsletter hero

An `email` channel shows as a real newsletter: header, hero picture, headline, intro, body, product visual with caption, closer and footer. The hero is a wide banner made for that email, not the item's visual again.

- 1200 by 560, rendered at 2x. Source: `sources/visuals/<item id>/hero.html`. Start from `assets/newsletter-hero-example.html`.
- A promise of at most five words, one handwritten line, and a glimpse of the product. Brand colour as the background.
- Publish as `visuals/<item id>-newsletter-hero.webp` and set `channels.<id>.hero` and `heroAlt`.
- Without a hero the email uses the item's visual at the top and leaves out the product visual further down.

## Storyboard for a product animation

The setup offers "Concept for a product animation". It is an extra of kind `image`: one sheet of stills that suggests how the update could become a short animation. Never animate anything for it; a storyboard is the whole deliverable until the owner asks for more.

- 6 to 8 frames in two rows, read left to right, 1600 by 960, rendered at 2x. Source: `sources/visuals/<item id>/storyboard.html`. Start from `assets/storyboard-example.html`.
- Each frame: a number, the seconds it covers, a small drawing of what is on screen, a title of at most six words, one or two sentences on what happens, one line on the movement.
- Header: the headline of the animation, the number of frames, total length (15 to 25 seconds), format. Footer: the idea in one sentence, the look, whether it needs sound.
- Story: the problem, the turn, two to four frames on how it works, the detail worth remembering, an end card.
- Same cards, colours and fonts as the item's visual. Sample content only.
- Publish as `visuals/<item id>-storyboard.webp` and set `extras.<extra id>.file` and `alt`; the alt names every frame in one sentence each. An image 2800 pixels or wider shows at double width on the board, so the captions stay readable.

## The owner's own files

An image or video of the owner's own is optional: without one, the visual is made by "The approach". If the owner sends an image or video instead, publish it as it is under `visuals/` and point the item at it. Check it against `config.rules` first, and `config.never` in an older setup (real names, customer data) and say so if something in it should not go out.

## A comment on a visual, or a redo

Change the item's source under `sources/visuals/<item id>/` and render it again, following `prompts.visual` as saved. Where the source cannot be read back, rebuild it by "The approach". The sample-data rule, the check below and the owner's yes before publishing hold as for a new visual.

## Checking

Does the visual hold only made-up names and figures? It prevents a customer's data in a public image.

Look at the rendered file before you publish it: text cut off, a font that fell back, sample data that reads like a real customer. Then look at the board once; the same visual appears in the article, the post and the slide at three sizes.
