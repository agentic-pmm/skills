# One job or several: how to split

Version: 1
Date: 17 November 2026
Sources: the page of Anthropic named in the text, read 17 November 2026

How to tell one job from several, how to cut an idea, a brief, or an existing skill or prompt into a set of skills, and the form of the set map. The quality standard asks that a skill does one job (point 1).

## Contents

- What one job is
- Signs of several jobs
- The test
- How to split
- The set map
- A worked example

## What one job is

A job is one kind of request that leads to one kind of result. A person could hand it to a colleague in one sentence and get one thing back.

- A short and a long form of the same result are one job.
- Steps that always run together for the same request are one job, however many there are. Reading the notes, drafting the card and checking its claims are one job: a battle card.
- A step that no user ever asks for on its own is not a job. Split by request, never by step. A skill cut too small forces several skills to load for one request, and a skill cut too large is hard for Claude to load at the right moment (Best practices for skill creators, Design coherent units).

## Signs of several jobs

Each sign can be seen in the idea, the brief or the text. One sign is a reason to apply the test. The test decides.

1. The job sentence needs "and" to join two results, such as "plans the launch and writes the messaging".
2. The results go to different readers, such as one for the launch team and one for the sales team.
3. The results have different forms, such as a table and an email.
4. A person's decision or approval sits between two parts.
5. One part is used at another time than the other, or without the other.
6. The parts need different material from the user.
7. The description lists several things a user might ask for.
8. In an existing skill or prompt, the text branches by kind of request, such as "if the user wants X" and "if the user wants Y", or it passes 2,000 words to cover everything.

## The test

For each pair of parts, ask: would a user ever ask for one without the other? If yes, they are two jobs. If a user always wants both from the same request and receives them as one result, they are one job.

## How to split

1. **List the results.** Every separate thing the user holds at the end, each named in the user's words.
2. **Apply the test** to each pair, and merge the ones that always go together. When the list stays long, apply the test again: a cut that follows steps gives too many skills.
3. **Write the job sentence** of each: "After using this, [who] can [do what]."
4. **Draw the links.** Where one skill works from another's result, it takes that result as material the user gives it. No skill needs another to be installed, so each works alone.
5. **Set the order to build.** A skill whose result others take comes before them. Among the rest, the one the author needs most comes first.
6. **Name what needs no skill.** A part that is a person's decision, that happens once, or that Claude already does well without help is listed as not part of the set, with the reason.
7. **Write the set map and agree it with the author** before any brief is written or any skill is built.
8. **For an existing skill or prompt, place every instruction.** Each instruction of the original goes to the skill it belongs to, and an instruction that serves several goes to each. An instruction that fits none is shown to the author, and it is dropped only on the author's yes.

## The set map

```markdown
# Set: <the larger piece of work, in the author's words>

| Order | Skill | Its job | It takes | It gives back | Uses the result of |
|---|---|---|---|---|---|
| 1 | <name> | After using this, <who> can <do what>. | <what the user gives it> | <the result, in one line> | none |
| 2 | <name> | After using this, <who> can <do what>. | <what the user gives it> | <the result, in one line> | <the skill, and what it takes from it> |

Not part of the set: <each part that needs no skill, with the reason, or "nothing">
```

Each skill of a set names the others in its skill card, under what it is not for, and its description leaves their jobs out.

## A worked example

A product marketer at Tallybird, a made-up company, says: "I want a skill that does our competitive work: keep track of what competitors say, make battle cards for sales, and tell sales when something changes."

The idea holds three results. The first is a snapshot of what one competitor says about itself, with the page each line comes from. The second is a one-page battle card on one competitor for the sales team. The third is a short note to the sales team when a competitor changes its pricing or its message.

The test: a snapshot is made for a new competitor before anyone decides on a battle card, so the two are separate. A battle card is written without any change note, so those two are separate as well. Three jobs.

```markdown
# Set: competitive work

| Order | Skill | Its job | It takes | It gives back | Uses the result of |
|---|---|---|---|---|---|
| 1 | competitor-snapshot | After using this, a product marketer can see what one competitor says about itself, line by line, with where each line comes from. | The text of the competitor's public pages, pasted or attached | A snapshot: positioning, audience, claims and pricing, each line with its page and date | none |
| 2 | battle-card | After using this, a product marketer can hand the sales team a one-page battle card on one competitor. | A snapshot of the competitor, the user's own proof points, notes from sales calls | A one-page battle card | competitor-snapshot: the snapshot, given by the user |
| 3 | competitor-change-note | After using this, a product marketer can send the sales team a short note on what changed at one competitor. | An older and a newer snapshot of the same competitor | A note of at most 150 words | competitor-snapshot: two snapshots, given by the user |

Not part of the set: keeping track of competitors by itself. A skill runs when a user asks for it, so the user decides when a new snapshot is made.
```
