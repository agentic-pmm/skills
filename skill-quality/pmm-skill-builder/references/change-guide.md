# Change guide

Version: 1
Date: 17 November 2026

How the Builder makes a change the author asks for, such as "the battle card should also cover a competitor's pricing", when no report of the Grader says what to fix. The aim is a new version that differs from the one in use only in the parts the change reaches.

## Steps

1. **Read the whole skill:** the skill file, every reference file and script, the tests, the skill card and the brief. A skill with no brief, no tests and no skill card was not built with the Builder: offer a check with the Grader first, and if the author declines, write the missing files with the author before the change. Ask for any other file that is missing, and stop until it is there.
2. **Ask what should change,** in the author's words, with a real request or result that shows it. Ask again until the change fits in one sentence that the author agrees with. If the change adds a second job, by the test of `splitting.md`, say so, and offer a second skill of the same set in place of the change.
3. **List every part the change reaches.** Go through the parts of Part B of `template.md` in their order, then the files around them, and write for each what changes, or "no change":
   - the name and the description, and the requests that should and should not load the skill;
   - the purpose and the success;
   - the inputs;
   - the steps;
   - the rules of the standard that apply, and the other rules with their order;
   - the checks before output, and any script that runs one;
   - the output;
   - the unusual cases;
   - the examples, which must still follow the rules after the change, and the other reference files, with when each is read;
   - the tests, with a new test for the new case. Where the skill has five tests already, the most the standard allows, the new case becomes a property of the test closest to it, or, on the author's yes, replaces the weakest test;
   - the brief, where an answer changes;
   - the skill card: its first paragraph, its version and the line of the new version.

   A part that the change reaches through another part is on the list too, such as a check that names a rule that changes.
4. **Show the list and wait** for the author to confirm or correct it. Show it in terms of what the skill does for the author: the changes first, one per line; then one line for what stays, naming in the author's terms every part that does not change, such as "when it is used", "what you give it", "its rules" or "its other files"; then one line for the files kept in step with the change; then the question; and last any material that would help. Nothing changes before the author's yes. A part the author adds goes on the list, and the list is shown again.
5. **Change only the parts on the list,** one part per message. Write each as the skill file's step on the build and the part of `interview-guide.md` for it give. Copy every other part word for word. If the work shows that the change reaches a part that is not on the list, stop, add that part, and show the list again. The same holds in steps 6 to 8: a fix, a cut or a rewrite in a part that is not on the list goes onto the list, which is shown again before it is made.
6. **Check every reference between parts:** each step that names a file, an input or another step; each check that names a rule or a limit; each example that a rule governs; each reference file, named in the skill file with when to read it. Where the change broke one, add it to the list and show the list again.
7. **Check the files** as the skill file's step on checking does.
8. **Run every test again,** the new one among them, as `test-run.md` describes.
9. **Write the line of the new version** in the skill card: what changed, why, and, as the case, the author's request in the author's words.

Then the skill file's last step delivers.

## What a change never does

- It never changes a part that is not on the list the author confirmed.
- It never fills a gap in square brackets with content of its own.
- It never drops a rule without the author's word.

## An example list

The author of the sample skill in `example-output/` asks: "The battle card should also cover the competitor's pricing." The Builder goes through every part, and then shows this list before it changes anything:

> Your change: "the card also shows what the competitor charges." Here is everything it changes in the battle card skill. Nothing else changes.
>
> What changes for you:
> 1. The card gets a fifth heading, "What they charge", after "Where they are strong".
> 2. It takes the prices from the competitor's pages you give it. If the pages show no prices, the heading stays with a blank in square brackets.
> 3. Before it shows you a card, it checks that every price on it stands on the pages you gave.
>
> What stays: when it is used; what you give it; its rules, among them the limit of 300 words, now with five headings; how it handles unusual requests; the example card it follows and its other files.
>
> Kept in step with the change: a new test, for pages with no prices, with the other tests run again; its brief and its page for users. The version becomes 3.
>
> Is this the whole change? Say yes, or tell me what to add or leave out.
>
> One more thing would help: a card of yours that shows a competitor's prices, with the real names replaced.
