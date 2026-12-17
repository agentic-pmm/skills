# Making, checking and saving files

Version: 3
Date: 16 December 2026

## Working files

Keep every working file in a temporary folder, outside the folder of the user's transcripts. Delete that folder once the card is delivered. When a later change needs the files, make them again from the transcripts.

## Plain-text copies

Make one plain-text copy per buyer, whatever the form of the transcript: text, Word, PDF, captions or pasted. Copy every word as it stands. For captions, leave out the line numbers and the time lines, and join the lines of one caption to the next, so that a sentence stands in one piece. Two transcripts of one buyer go into one copy. A copy is made from a transcript only, never from the card or its list of evidence: a card checked against its own quotes cannot fail. Without the transcripts, leave the script out and say in the answer that quotes and counts were not checked.

## The check script

1. Run `python3 scripts/check_card.py <card.html> 1=<copy> 2=<copy> 4=<copy>`, each copy with its buyer's number. A number that dropped out is left out.
2. When the user's style guide allows a word of `references/banned-words.md`, add `--allow "<word>"` for each such word.
3. Fix the card until the script prints "No failures."
4. Check each line that starts with "LOOK:". Fix the card, or say among the choices why the line is right. The last one always comes: do what it says, and fix each word of a detail line or the introduction that no listed quote carries.

## Saving

- The file name is `buyer-persona-<first name>-<role>-<date>` in lowercase, with the date as 2026-12-16. When that name exists in the folder, add `-v2`, then `-v3`. Never overwrite a file.
- In Claude Code, show the card, the file name and the folder before saving, and wait for the user's yes. On a no, show the card as a page.
- Save a PDF, printed with the template's own styles and size. Never shrink the card to fit a page: a ring with long quotes may run onto a second page.
- Where a PDF cannot be made, save the HTML file.
