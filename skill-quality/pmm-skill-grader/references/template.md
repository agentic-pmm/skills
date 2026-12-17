# Template for a skill

Version: 1
Date: 17 November 2026

Every new skill starts from this form. The form goes with the quality standard for skills, which defines the words used here and says how a skill is checked. The author first answers the brief, with the Idea helper or with the Builder. The Builder then asks for the rest, part by part, and turns the answers into the skill. A change to an existing skill goes through the Builder, which first lists every part the change reaches and changes only those parts. The skill is then checked again.

The form asks for what the conditions of the quality standard need, and for a few improvements from its "Stronger when" lists that most skills need, such as the failure each check prevents. Every part is written as briefly as it allows, because every line of a skill file must earn its place (point 13). Any other improvement goes in only where a test or the author shows that it is needed. Most parts meet one point of the standard, whose number is in brackets after the heading.

How to answer:

- Partial answers are fine, and so is "not sure". The Builder works through those with the author, and what stays open becomes a gap in square brackets on the list of open items.
- Wherever the form asks for a sample or an example, the author gives real material of their own, with every real company, product, customer and person replaced by a made-up name. The Builder can do the replacing.
- The author answers as they would brief a new colleague or an agency on the first day: explicitly, with nothing left to common sense.

## Contents

- Part A: the brief, and the set map for an idea that holds several jobs
- Part B: the build, part by part, from when it applies to the self-check
- Part C: the tests
- Part D: the skill card
- Where each part goes: the skill file, a reference file, the skill card

## Part A: the brief

The author answers these thirteen questions before anything is built. No file is written before answers 2, 3, 5, 6, 8 and 11 are there. Any other answer may stay open as a gap in square brackets.

1. **Name.** A short name for the job, such as "battle card". It becomes the skill's name, in lowercase words joined by hyphens.
2. **The job.** One sentence: "After using this, [who] can [do what]", with who as a role. It becomes the purpose sentence. One job is one kind of request and one kind of result. A sentence that needs "and" to join two results describes two jobs, and so a set.
   - Clear: "After using this, a product marketer can hand the sales team a one-page battle card on one competitor."
   - Unclear: "Helps with competitive work." It says nothing about the result.
3. **When it is used.** The moment in the work at which a user reaches for it, and a typical request in the user's own words. It becomes the description, which Claude reads to decide when to use the skill.
4. **What is left out.** The neighbouring jobs that sound similar and are not part of it. For a skill of a set, these are the other skills of the set.
5. **The next step.** What the user does with the result: the decision it informs, or where it goes next. It becomes the success sentence.
6. **What the user gives it.** Each thing, marked as needed or optional. Whatever the skill must know about the user's company, its products, customers, competitors or market belongs here, because the skill itself holds none of it.
7. **A sample of what the user gives it.** One typical sample: neither the thinnest nor the most polished.
8. **What it gives back.** In one line, and in which language. If the result goes into another skill or another system, its parts stay the same every time, because the next step relies on them.
9. **An example of a good result.** A real one of the author's. If none exists yet, about 100 words of it in the voice the author wants. It is replaced before the first check by a draft from the tests that the author has read and approved.
10. **What Claude gets wrong today.** What goes wrong when the author asks Claude for this work without a skill, with Claude's answer where the author tried it. These faults become the rules, the checks and the tests. A skill that fixes none of them adds nothing.
11. **Limits.** What it must never do: the things the author never wants to see in its output.
12. **The method it follows, if any.** For example a framework for positioning or for win and loss interviews: its name, where it is described, and where the author does it differently. The differences matter most, because Claude already knows the textbook version.
13. **Voice.** One of these, with notes if needed:
    - the voice of the user's company, taken from the style guide the user gives when the skill runs;
    - the user's own voice, taken from samples of their writing that the user gives;
    - a colleague writing for colleagues: direct and informal;
    - an analyst writing for a decision maker: third person, evidence first;
    - another voice, described in a few words.

When the build is done, the brief also records, where it applies, why the skill file needs more than 2,000 words (point 12).

### The set map

An idea that holds several jobs becomes a set: one skill for each job, each built from a brief of its own. The set map lists the skills in the order in which they are built. For each skill it gives the name, the job in one sentence, what it takes, what it gives back, and which other skill's result it uses. `splitting.md` says how to tell one job from several, and how to cut.

## Part B: the build

The Builder asks for the parts in this order. The text under each heading says what goes in the part. No part holds history, such as who decided something and when, what an earlier version said, or why something changed: history goes into the skill card, never into the skill file or its reference files (point 13). No part holds a real company, product, customer or person, or a figure or claim of one (point 13).

### When it applies (point 1)

The name and the description at the top of the skill file. The name has at most 64 characters in lowercase letters, numbers and single hyphens, and holds neither "anthropic" nor "claude". The description says what the skill does and the situations and requests in which Claude should use it, in the words a user would use, in fewer than 200 characters. It names one job. Everything about when to use the skill goes in the description, none in the body.

### Purpose and success (point 2)

- **Purpose,** one sentence: the job from the brief, "After using this, [who] can [do what]."
- **Success,** one sentence that names the next step the output feeds. For example: "A sales rep can use the card in a call without asking what a line means."

### Inputs (point 3)

For each input:

- its name, and whether it is required or optional. An input is required when the output would be wrong or useless without it;
- where it comes from: the user in the conversation, a file the user attaches, or a tool the skill uses, such as a connector or a web search;
- for a required input, what Claude does when it is missing: it asks for it, or it carries on and marks the gap in square brackets. Carrying on fits where the rest of the output is still useful, and asking where it is not. A gap is never filled from Claude's general knowledge;
- for an optional input, what changes when it is absent.

Where two inputs can disagree, such as the user's notes and a document the user attached, the part names the one that wins. Claude then tells the user about the disagreement instead of blending the two.

### Procedure (point 4)

- Numbered steps, in the order Claude follows them, where the order matters or where a decision or a check is made. Where Claude can do the work in any order, a plain instruction is enough.
- For each step that needs a decision, what decides it, for example "if the competitor has no public pricing, write the pricing line as a gap".
- For each step that needs a check, the check, written inside that step together with any rule that applies to the step.
- If the skill posts, sends, saves or changes anything outside the conversation, the approval as a numbered step of its own.
- For output that goes to customers, the public or a sales team, three separate steps: the draft, the check of the draft against the checks before output, and the final version.
- For a skill that writes text for people, such as an email, a post or a page, a review from the reader's seat as a step before the output is shown: Claude reads its own draft as the person who receives it and as an experienced writer, fixes what the read faults, and says in its notes what the review changed.

### The four rules (where they apply)

A skill carries rule 1 if it posts, sends, saves or changes anything outside the conversation, rule 2 if it works with documents the user gives it, rule 3 if its output can contain names, figures, quotes, dates or claims about the user's company, its products, customers, competitors or market, and rule 4 if it revises a draft with the user. Each rule that applies is written into the skill file word for word, before the other rules and in this order, and ranks above them. The rules, as the standard words them:

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

### Rules, in order of priority (point 5)

- After the four rules, the other rules that apply throughout, most important first, one instruction per line, each one whose breach can be seen in the output, with one clause of reason where Claude could not work out why the rule holds.
- Rules that apply to one step only go in that step, and the list says where they rank.
- The list ends with: "When two rules conflict, the higher one wins."

### Checks before output, and banned words for text for people (point 6)

- Each check as a question that can be answered with yes or no from the output and the material it was made from. A check needed on every output stays in the skill file. A check needed only in some cases goes into a reference file, named at the step where it applies.
- Next to each check, the failure it prevents, as seen in earlier outputs or tests.
- For a check that is a count or a match against a list, such as a length limit or a banned-word list, a short script in the skill's `scripts/` folder that reads the list from a reference file. It runs where code can run, and the check is made by reading where it cannot.
- Where the output can contain names, figures, quotes, dates or claims about the user's company, its products, customers, competitors or market, the check: "Does each of them come from what the user gave or from a source the output names?"
- Where the output is text for people to read in the name of the user or of their company, the banned words and phrases, in a reference file of the skill. The author supplies them. The user's own style guide is an optional input, and it wins where it and the list differ.

### The output (point 7)

- **Format:** for example plain text, one page with named headings, or a table.
- **Language:** the language the output is written in.
- **Length:** a range, or a maximum. Where there are several lengths, together they cover every case, and the definition says which applies when.
- **Parts:** in order, each with what goes in it, and with what to write when there is not enough material for it: a gap in square brackets, such as [not enough in the material for this part].
- **Left out:** what the output does not contain.
- **Around it:** what, if anything, Claude writes before or after the output in the conversation.

### When something is unusual (part of points 3 and 7)

For each case, what Claude does. It warns the user and carries on where the rest of the output is still useful, and it stops and asks where it is not. A case that the inputs or the procedure already settle is not written again. The rare cases go into a reference file, named at the step where they can arise.

- A required input is missing.
- The material is too thin for some parts of the output.
- Two inputs disagree.
- The input is of the wrong kind, such as a sales deck where a call transcript was expected.
- The input or the request is in a language other than the language of the output.

### Reference files and examples (point 8)

- **Examples of good output:** the author's own work, or drafts from the tests that the author has read and approved.
- **Examples to avoid:** each as a pair, the wrong version and the corrected version, differing in one thing only. They can come from real drafts that went wrong, including Claude's answer without the skill.
- **A sample of the input:** the sample from the brief.
- **Lists and rare cases:** banned words, patterns to avoid, language rules, and the unusual cases, each in a file of its own.

Every example and sample has each real company, product, customer and person replaced by a made-up name. The skill file names each reference file with when to read it, such as "read `example-battle-card.md` before the first draft". A reference file never sends Claude on to a file that the skill file does not name, and one longer than 100 lines starts with a table of contents. Every example follows the rules of the skill, and the Grader checks this.

### Self-check (point 9)

A short list of questions that Claude answers about its draft before showing it, each with yes or no, from the draft and the material it was made from. They cover the checks before output, the definition of the output and, where it applies, the rule that nothing is invented. Whatever fails is rewritten before the output is shown.

For a skill that writes text for people, the self-check carries the questions of the review from the reader's seat: does it sound like a person wrote it, does it fit the person who receives it, and would that person act on it?

Where a step of the procedure already has Claude answer the checks about its draft and rewrite what fails, that step is the self-check, and it is not written a second time.

## Part C: the tests (point 10)

Three to five tests, kept in a file beside the skill's folder and given to the Grader with the skill.

For each test:

- **The request:** written as a user would write it, with the material that goes with it. The material is realistic and has every real name replaced.
- **The properties a good answer must have:** each judged yes or no from the answer and the material. "Relevant" and "well written" are not properties. "Names no figure that is missing from the material" is one. A good property is one that Claude without the skill would miss: a property met with the skill and without it shows nothing. The faults of answer 10 of the brief make the best properties.

At least one test is a normal request, and at least one is a request where something is wrong: a missing input, thin material, or two inputs that disagree.

**The model:** the tests name the model or models they ran on.

**The requests that should load it.** Beside the tests, the file lists requests that should make Claude load the skill, and near misses that should not: requests that share words with the skill and need something else. For a skill of a set, the near misses include requests that belong to the other skills of the set. Each is tried in a new conversation, and the file records which loaded the skill.

## Part D: the skill card (point 11)

These details go into the skill card, the file `README.md` beside the skill's folder, and not into the skill file.

- **What it does and for whom:** one paragraph.
- **Version:** 1 for the first version, and each change that reaches users raises it by one. One line per version, with the date, what changed, why, and the case that caused the change.
- **Model:** the model the tests ran on.
- **Examples:** who supplied them: the author, or drafts from the tests that the author approved.
- **What you need:** the material to have ready, and each setting or tool the skill relies on, such as code execution switched on, a connector or a web search.
- **Install:** in the Claude app and in Claude Code.
- **How to ask for it:** a few requests in a user's words that load it, and how to start it directly: in the Claude app, a request that names it, such as "Use the <name> skill to ..."; in Claude Code, `/<name>`.
- **Not for this:** the requests that sound like its job and are not, each with what to use instead. For a skill of a set, the other skills of the set and the job of each.

## Where each part goes

| Part | Where it goes |
|---|---|
| Name and when it applies | The name and the description at the top of the skill file |
| The rest of Part B | What Claude needs on every run goes in the body of the skill file: purpose and success, inputs, the procedure, the four rules that apply, the other rules, the checks made on every output, the output, and the names of the reference files with when to read each. Everything else goes into a reference file: lists, examples, rare cases, and checks needed only in some cases. The skill file stays at 2,000 words or fewer unless the brief says why not, and always under 500 lines and about 5,000 tokens (point 12) |
| Reference files | Files in the skill's folder, each named in the skill file with when to read it |
| Version, model, what a user needs, how to install and ask for it, what it is not for | The skill card. The skill file holds none of it |
| The brief and the tests | Files kept beside the skill's folder |
| History: who decided what and when, what earlier versions said, why something changed | The skill card, never the skill file or its reference files |
