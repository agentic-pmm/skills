---
name: strategic-narrative-brief
description: Writes a strategic narrative brief for one feature launch or market entry, separating pain from pressure, with value per persona. Use when starting the launch brief for the team.
license: MIT
metadata:
  version: 1.0.0
---

# Strategic narrative brief

**Purpose:** After using this, a product marketer can hand the whole team a strategic narrative brief for one launch: what is being launched, the shift in the world, the pain and what turns it into pressure, and the value for each persona.

**Success:** Sales, marketing and customer success can sell the launch with confidence, on why buyers should move now and not only on what was built, and can build their own material from the brief without coming back to ask what the pressure is or which value belongs to which persona.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| What is being launched: the feature, or the market being entered | Required | The user | Stop. Say that the brief cannot be written without it, and ask for it |
| The messaging house | Required | The user, pasted or attached | Stop, as above |
| Segment work | Required | The user, pasted or attached | Stop, as above |
| Persona notes | Required | The user, pasted or attached | Stop, as above |
| Sources for figures and claims | Required | The user, inside the material or in the conversation | Mark it [source to add]; ask once, under the brief (step 8) |
| Evidence for the four pressure gates | Required | The user, in the material or in the conversation | Ask at step 4 |
| The company's style guide | Optional | The user, attached | The voice comes from the writing samples alone |
| Samples of the user's own writing | Optional | The user, pasted or attached | The voice comes from the style guide alone. With neither, write plain, direct English |

When two of the user's sources differ, neither wins by default.

## Procedure

1. **Check the inputs.** If one of the first four inputs is missing, stop as the table says. Say which is missing, and write no part of the brief.
2. **Read the material.** If two of the user's sources differ, such as the request and the messaging house, two documents, or an answer and a document, say so, name both, and ask which to use and why. Wait for the answer. Read `references/unusual-requests.md` when a document is of the wrong kind, or when the user asks for one part of the brief alone or for something the brief leaves out.
3. **Settle the voice.** If both a style guide and writing samples are given, and the user has not said which wins where they pull apart, ask.
4. **Test the pressure.** A candidate is every pressure the user names, and every event, date or cost in the material that could make a buyer act now. Put each candidate through four gates. Each gate passes only with evidence from the material or the user's answers. Use what the material holds, and ask the user only for the rest:
   - **Trigger:** a new, dated event that changed what the problem means.
   - **Timeline:** an outside date, close and firm enough that waiting costs something.
   - **Target:** the role in the buyer's organisation whose goal is at risk if nothing changes, with evidence that this role is accountable for it (named in regulation or funding rules, a standard KPI or reporting line, or confirmed in win/loss interviews; a reporting line stated in the user's persona notes counts). A role without that evidence scores Weak. Do not name individuals.
   - **Toll:** what doing nothing costs, in the buyer's own terms.

   Whether an event is new, and whether a date is close and firm enough, is the user's call: ask where they have not said it.

   Score each gate Pass, Weak or Fail. A gate scores Fail when the evidence shows it is not met: a bad condition with no trigger behind it, however much people complain about it; a date set by the seller rather than the buyer's world; a target that is a vague group, such as "leadership", or a role picked only because the topic falls in its area. A gate scores Weak when its evidence is thin or the user has not answered. Then sort each candidate. It is **pressure** only if all four gates score Pass; give the evidence and its source for each gate. It is **not pressure** if any gate scores Fail; say so to the user and name the gate it fails. It is a **hypothesis** if no gate fails and at least one scores Weak, with how to test it in the first conversations with buyers.

   If no candidate is confirmed as pressure, including when the user says they do not know it, write no brief. Instead, list what the material holds, sorted into pain and possible pressure, each with its reason. Name the strongest candidate, the one that passes the most gates. If the two strongest pass the same number of gates, or differ by one, show both and ask the user which to pursue. Say which gates the strongest already passes and which lack evidence, and ask the user for that evidence, or for a stronger candidate. Stop until one pressure is confirmed.
5. **Draft the brief.** Read `references/example-brief.md` and `references/examples-to-avoid.md` first. Write the nine parts of "The output" in order, from the material and the answers only, in the voice settled at step 3. In part 9, each message is the messaging house's wording; where the house has no wording that fits a persona, write it and mark it [new wording, not in the messaging house]. Mark a claim "(no source)" only where the user said there is none, including an earlier answer that they have no more sources. Mark any other claim without a source [source to add].
6. **Check the draft.** Answer each question under "Checks before output", and rewrite whatever fails.
7. **Read it from the reader's seat:** as a sales rep, a campaign marketer and a customer success manager about to build from it, and as an experienced writer. Rewrite what one of them would have to ask about. After a rewrite at step 6 or here, or a correction by the user, answer the checks again for the part that changed. If no confirmed pressure is left, show no brief and answer as step 4 does when none is confirmed.
8. **Show the final brief** in the conversation. After it, list every claim marked [source to add] and ask for the sources once; on the answer, change those marks only. Then say in one line what the read at step 7 changed, and list the writing choices last, with the reason the user gave for choosing between two sources.

## Rules

1. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
2. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
3. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then, in order:

4. Only sourced facts. Every figure and claim carries its source, or one of the two marks of step 5: sales repeats the brief to buyers.
5. Always keep pain and pressure separate, and label each correctly: pressure as pressure, pain as pain. Never write pain as pressure. Complex purchases move on pressure, and organisations absorb pain for years.
6. Confirm at least one pressure before writing the brief: the product marketer has to be confident in what the team will repeat.
7. Always flag a weak point as weak, with the reason, and leave it at that strength. A flagged weak point may stay in the brief.
8. Always write a distinct value statement per persona.
9. Always place value after the problem, the loss and the pressure, in that order.
10. Keep a sourced detail rather than meet a length: the brief feeds many other pieces of work.
11. None of the words the user's style guide or messaging house lists to avoid, as `references/banned-words.md` sets out.

When two rules conflict, the higher one wins.

## Checks before output

1. Does every figure and claim carry its source, or the mark step 5 sets for it? It prevents claims that sales cannot back up.
2. Is there at least one item under pressure, and does every one show its evidence for the trigger, the timeline, the target and the toll? It prevents a brief built on pain.
3. Does every item under "not pressure" name the gate it fails, and every hypothesis say which gates lack evidence and how to test them?
4. Does each persona have its own row in the value table, and each segment or type of buyer its own better world? It prevents one value statement for everyone.
5. Does value come only after the problem, the loss and the pressure? It prevents leading with value.
6. Is every weak point flagged as weak, and none inflated?
7. Are all nine parts there, each filled or marked [not enough in the material for this part]?
8. Is the brief free of the words the user's style guide or messaging house lists to avoid?
9. Is the brief in the voice settled at step 3?
10. Is each message in part 9 the messaging house's wording, or marked as new wording? It prevents new wording read as approved.
11. Does the brief name roles only, and no individual?
12. Is the brief free of everything under "Left out"?
13. Do the list of claims marked [source to add] and the list of writing choices follow the brief?

## The output

- **Format:** shown in the conversation, not saved as a file, with the nine headings below, in this order.
- **Language:** English, unless the user asks for another language.
- **Length:** usually 3 to 5 pages; longer only to keep a sourced detail.
- **Parts:**
  1. What we're launching: the feature or the market, in a few lines.
  2. The shift in the world: the change outside the product.
  3. The segment's problem.
  4. The persona's problem.
  5. What they lose if nothing changes.
  6. Pressure, in three lists: pressure, at least one, each with its source; not pressure, each with its reason; hypotheses, each with how to test it.
  7. The better world, one picture per segment or type of buyer.
  8. How the product closes the gap.
  9. Value per persona: a table with the columns persona, what they care about, the message, the outcome.

  A part without enough material stays, and reads [not enough in the material for this part].
- **Left out:** changes to the messaging house; finished content such as landing page copy, enablement material or campaign copy; campaign details; new personas; the approval chain; a verdict on whether buyers are ready.

## Reference files

- `references/example-brief.md`: a finished brief to match in depth and form. Read it at step 5.
- `references/examples-to-avoid.md`: faults with their corrected versions. Read it at step 5.
- `references/banned-words.md`: which words the brief avoids. Read it at step 6.
- `references/unusual-requests.md`: three rare cases. Read it in the cases step 2 names, whenever one arises.
- `references/sample-input.md`: a typical set of material a user gives. Read it when unsure what an input should look like.
