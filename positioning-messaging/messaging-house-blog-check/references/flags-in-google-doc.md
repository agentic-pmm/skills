# Where the flags go, their form, and adding them to a Google Doc

Version: 5
Date: 16 December 2026

Read with `references/flags-in-the-doc.md`: at its step 3 for the places and the forms, and at its step 6 for the inserting.

## Where a flag goes

| The report's flag | Its place |
|---|---|
| Its quoted sentence stands in exactly one paragraph of the draft | The end of that paragraph |
| Its quote is cut with "…" | Match the words between the cuts, then as above |
| Its quote stands in two or more paragraphs | The one in the section the report names for the flag. If the report names none, or several fit, leave the flag out: "the sentence stands in more than one place" |
| Its quoted sentence is not in the doc | Leave the flag out: "the sentence is no longer in the doc" |
| It says "nowhere in the draft" | The end of the last paragraph of the section where the report says the element belongs |
| It says "nowhere in the draft", and that section is not in the draft | Leave the flag out: "the section is not in the draft" |

A heading, a table and an image caption are never a place: take the first paragraph after it.

## The form of a flag

Each flag keeps the report's own number and fields, so that the writer can tick it off against the report:

```
PMM FIX <n> · <priority>
Instruction: <what is wrong, for a fix; then what to change and where>
Why: <as the report gives it>
Contributes to: <the goal>
```

The label is "PMM FIX", "PMM ALIGNMENT" or "PMM OPPORTUNITY", with the number of the report's FIX, A or O item. A point with several places gets one flag per place, each marked as the report marks it, such as "PMM FIX 1 (2 of 5)". An item of a closing line keeps the number the report gives it. For a report whose gaps stand under "Gaps and what to do", the label is "PMM GAP", and a field the report lacks is left out.

In a Google Doc, the flag is one bracketed run of text, its fields divided by " · ": ` [PMM ALIGNMENT 3 · Must fix · Instruction: … · Why: … · Contributes to: …]`. In a Word file, it is the text of a comment, one field per line, without brackets.

Where the report's flag points to a PMM note, leave the pointer out and keep the instruction. Write each field in plain words a writer outside the company can follow.

## Inserting in a Google Doc

1. Insert each flag as text at the end of its paragraph, just before the paragraph's line break, with the write mode set to suggestions, never to edits.
2. Insert from the end of the document towards the start, so that each insertion leaves the positions of the ones still to come unchanged.
3. Use only text insertion.
