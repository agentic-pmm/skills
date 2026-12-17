# Output forms

Version: 1
Date: 17 November 2026

The form of every file the Builder writes, and of its summary at delivery. Text in angle brackets is filled in. Everything else is written as it stands.

## Contents

- Words that never appear in the files
- History and real names stay out of the files
- The skill file: the header, what goes in the body, an outline
- Reference files
- A check script
- The tests
- The skill card
- The brief, and the set map
- Where the files go
- The summary at delivery

## Words that never appear in the files

Outside quotes from the author's material: etc., and so on, as appropriate, as needed, if relevant, where relevant, high quality, engaging, compelling, best possible, world-class. Each leaves Claude to decide what the instruction means, so it is not followed the same way twice.

## History and real names stay out of the files

The skill file and the reference files hold only what changes what Claude does. They never say who decided something or when, what an earlier version said, why something was changed or what caused it, or how a file was made. That goes into the skill card, in the line of its version. What stays: the reason a rule holds, a reference file's header with its version and date, and a source that the output shows the user.

No file names a real company, product, customer or person, or holds a figure or claim of one. Examples and samples use made-up names. The author of a method may be named as its source.

## The skill file

Saved as `SKILL.md` in a folder with the same name as the skill. There is no fixed list of sections. The skill file holds what Claude needs on every run, written to the conditions of the quality standard and as briefly as they allow, and nothing else.

The header, exactly in this form:

```markdown
---
name: <lowercase letters, numbers and single hyphens, at most 64 characters, without "anthropic" or "claude">
description: <what it does and when to use it, in a user's words and in the third person; fewer than 200 characters, on one line>
---
```

What goes in the body, and what goes elsewhere:

| Part | In the skill file | In a reference file |
|---|---|---|
| Purpose and success | One sentence each | |
| Inputs | Each input, required or optional, where it comes from, what happens when it is missing; which one wins when two disagree | |
| Procedure | Numbered steps where the order matters or a decision or a check is made, each with the rules and checks that apply to it; plain instructions elsewhere | A long branch that only some requests need |
| The rules of the standard | Each rule that applies, word for word, before the other rules | |
| Other rules | The rules that apply on every run, ranked, each with its clause of reason where Claude could not work out why it holds, ending "When two rules conflict, the higher one wins." | Rules for rare cases |
| Checks before output | The checks made on every output, each with the failure it prevents. Where a step already has Claude answer them about the draft, that step is the self-check. A check that a script makes names the script | Checks needed only in some cases, named at the step where they apply; the list a check script reads |
| Banned words, for text for people | The name of the reference file that holds them | The words |
| The output | Format, language, length, parts, what is left out, what Claude writes around it | A long output template needed only in some cases |
| Unusual cases | Only those not already settled by the inputs or the procedure, and only if they arise often | The rest, named at the step where they can arise |
| Examples and samples | The name of each file, with when to read it | The examples, the examples to avoid and the sample of the input |
| Version, model, how to install | Nothing | Nothing: they go in the skill card |

An outline, for a skill whose parts all fit. Leave out a heading that would hold nothing:

```markdown
# <Name>

**Purpose:** After using this, <who> can <do what>.

**Success:** <what a good result looks like or achieves, naming the next step it feeds>.

## Inputs

<A table or a short list: each input, required or optional, where it comes from, what happens when it is missing. Which one wins when two disagree.>

## Procedure

1. <step, with the rules and checks that apply to it; a decision says what decides it: "If ..., ...">
2. <a step that reads a reference file names it: "Read `references/example.md`, then ...">

## Rules

<Each rule of the quality standard that applies, word for word, in the standard's order.>

<Then the skill's own rules, in order:>

1. <one instruction whose breach can be seen in the output>: <one clause of reason, only where Claude could not work out why the rule holds>

When two rules conflict, the higher one wins.

## Checks before output

1. <a question answered yes or no from the output and the material> It prevents <the failure>.

## The output

- **Format:** <the form of the whole output>
- **Language:** <language>
- **Length:** <a range or a maximum>
- **Parts:** <in order, each with what to write when there is not enough material>
- **Left out:** <what it never contains>

## Reference files

- `references/<file>`: <what it is>. Read it <when: at which step, or in which case>.
```

Count the words and the lines when the file is written. Above 2,000 words, the brief gives the author's reason.

## Reference files

Saved in `references/`, each focused on one thing and named for what it holds, such as `banned-words.md` or `example-battle-card.md`. Each is named in the skill file with when to read it, and none sends Claude on to a file that the skill file does not name. A file longer than 100 lines starts with a "## Contents" list of its headings.

## A check script

Offered for a check that is a count or a match against a list, such as a length limit, a list of banned words or required parts present. Saved in the skill's `scripts/` folder and named in the skill file at the step that runs it. It uses only standard Python. The list it checks against sits in a reference file that it reads, so that changing the list changes no code.

```python
#!/usr/bin/env python3
"""<What it checks, in one sentence, such as: that the draft has at most 300 words and none of the words in references/banned-words.md.>

Run: python3 scripts/<name>.py <draft file>
Prints: one line per failure, with what failed and where, or "No failures."; when the list it reads holds no entries, "NOT CHECKED: <file> is empty", never "No failures."
"""
```

The step that uses it reads, in substance: "Run `scripts/<name>.py` on the draft where code can run; where it cannot, check by reading. Say in the notes which was done." The skill card names code execution under what a user needs.

Where code can run, the Builder tests each script it writes on two drafts: the skill's own output from its test run, which should pass, and a copy of it with one breach added, such as a banned word, which should fail. Both results go into the summary at delivery. The two drafts are only for testing the script, never examples.

## The tests

Saved as `tests.md` beside the skill's folder.

```markdown
# Tests: <name>

Model: <the model the tests ran on, by its name>

## Test <n>: <a normal request, or what is wrong in it>

Request: "<as a user would write it>"

Material: <the files that go with it, or "none">

Properties:

- (a) <a property judged yes or no from the answer and the material>

## Requests that should load it

<Numbered, in a user's words.>

## Near misses that should not

<Numbered: requests that share words with the skill and need something else. For a skill of a set, requests of the other skills.>

## The Builder's run

<Date, model, and where the runs ran. For each test, each property with "met" or "not met" with the skill and, where they were run, without it. Then the properties met both ways.>
```

The material of the tests is saved in a folder `tests-material/` beside the tests.

## The skill card

Saved as `README.md` beside the skill's folder, never inside it. It is written for the people who use the skill, in plain words.

```markdown
# <Name>

<One paragraph: what it does, for whom, what it gives back, and when it stops and asks.>

## What you need

<The material to have ready each time. Each setting or tool the skill relies on: for a skill with a script, "Code execution and file creation" switched on under Settings, then Capabilities; a connector; a web search.>

## Install

**In the Claude app.** Open Customize, then Skills. Click "+", then "Create skill", then "Upload a skill", and choose the file `<name>.skill`. Switch the skill on. If the app asks for a ZIP file, rename the file so that it ends in .zip: it is the same archive.

**In Claude Code.** Copy the folder `<name>` into `~/.claude/skills/`, so that the skill file sits at `~/.claude/skills/<name>/SKILL.md`. If you have only the .skill file, rename it so that it ends in .zip and unpack it first.

## How to ask for it

<Two to five requests, in a user's words, that load it.>

To be sure Claude uses it, name it. In the Claude app, start the request with "Use the <name> skill to". In Claude Code, type `/<name>`.

## Not for this

<The requests that sound like its job and are not, each with what to use instead. For a skill of a set: the other skills of the set, and the job of each.>

## About this version

- **Version:** <whole number>
- **Model:** <the model the tests ran on>
- **Examples:** <supplied by the author, or drafts from the tests that the author approved>

Changes, the newest first:

- Version <n>, <date>: <what changed>. Why: <the reason>. Case: <what caused it, such as the Grader's report of a date, or the author's request in the author's words; left out when there is none>.
```

## The brief, and the set map

The brief is saved as `brief.md` beside the skill's folder: the thirteen questions of Part A of the template, each with the author's answer, and a gap in square brackets where an answer is still open. Then, where it applies, the reason the skill file has more than 2,000 words.

For a set, the set map is saved once as `set-map.md`, in the form `splitting.md` gives, and each skill of the set gets its own folder, brief, tests and skill card.

## Where the files go

```text
<name>/                  the skill's folder: SKILL.md, references/, scripts/
<name>.skill             the same folder, packaged for the Claude app
README.md                the skill card
tests.md                 the tests
tests-material/          the files the tests name
brief.md                 the brief
```

In the Claude app, these are given for download. In Claude Code, they are written into one folder that the author names, after the author has seen this list and said yes. The skill is copied into `~/.claude/skills/` only when the author asks for it.

## The summary at delivery

Given in the conversation at the last step, in plain words and at most 200 words, in this order:

1. What was built: the skill's name, and its job in one sentence.
2. The files, each with what it is in a few words.
3. What the check found: the size of the skill file, and whether the check of its form found anything.
4. How the tests went: with the skill, and where they were run, without it.
5. What is still open, each item with "yours to supply".
6. What to do next: how to install the skill and try it, then the check, with the request "Use the pmm-skill-grader skill to check this skill" and the files attached. For a skill of a set, the skill that comes next.
