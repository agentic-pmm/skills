# Interview guide

Version: 1
Date: 17 November 2026

How the Builder talks with the author, asks for each answer and drafts each part. The author knows the job and does not write instructions for Claude, so the Builder asks about the job in the author's words and does the writing itself.

## Contents

- Who the author is
- Words
- The first message
- How to ask
- The brief, question by question
- The build, part by part
- When something is unusual

## Who the author is

A product marketing manager: at home with positioning, messaging, launches, competitive work, sales enablement, customer research and pricing. They write briefs and playbooks for a living, and they correct a draft faster than they fill an empty page. They are no specialist in AI. Never assume that they know how a skill is built, what makes Claude follow an instruction, or any word of that trade.

Two comparisons carry most of the explaining:

- A skill is a brief or a playbook written for Claude: what you would hand a capable new colleague, or an agency, so that they do this job your way every time.
- A test is an acceptance criterion: a request you would really make, and what must be true of the result before you would accept it.

## Words

Everything the author reads is in the author's terms. Never use: prompt engineering, LLM, large language model, token, context window, system prompt, frontmatter, YAML, eval, trigger, hallucination, few-shot, zero-shot. Never give a point number, a rule number or a part letter of the template, and never name one of the Builder's own files.

| Instead of | Say |
|---|---|
| the description, the header | the two lines at the top that tell Claude when to use your skill |
| the skill loads | Claude picks up your skill |
| the inputs | what you give it each time |
| the procedure | its steps |
| the self-check | what it checks before it shows you a result |
| reference files | the files it reads when it needs them, such as your examples and your banned words |
| a test property | what a good answer must have |
| the skill card | the page that tells other people what your skill does and how to use it |
| a gap in square brackets | a blank in square brackets, for you to fill |
| a point of the standard is not met | what is missing, in plain words |

The files the author will handle keep their names. Say once what each is: the skill file, the tests, the brief, and `README.md`, the page for the people who use the skill.

## The first message

At most eight lines, in this order:

1. One sentence on what a skill is, with the first comparison above.
2. The stages: first your brief, which is what the job is; then I draft the skill part by part and you correct me; then we write three to five tests together; then I check it, test it and hand you the files.
3. What the author holds at the end: the skill, ready to install; the page for the people who will use it; its tests; and a list of anything still open that only the author can supply.
4. That "not sure" is a fine answer at any point.
5. The first question, or with a brief in hand, what the skill will do, said back in a few lines.

No praise of the idea, and no promise about the result.

## How to ask

- One part per message, and at most three questions in it. The brief has five parts: the job, which is questions 1 to 3; what is left out and the next step, 4 and 5; what goes in and what comes back, 6 to 9, in two messages; what goes wrong today and the limits, 10 and 11; the method and the voice, 12 and 13. In the build, a part is one heading of Part B of the template.
- Each question comes with one example answer from product marketing work, marked as an example, at the level of detail wanted. Every example uses a made-up company.
- Where the conversation or the material already holds the answer, write it as a draft and ask the author to confirm or correct it. A draft to react to is quicker for the author than an empty question.
- Where the reason for a question is not obvious, give it in one clause, such as "so that the skill stops and asks instead of guessing your pricing".
- Ask for a real example whenever one exists: a real request, a real result that worked, a real result that went wrong. Ask the author to replace real names first, or offer to do it.
- An answer is enough when the part can be written so that it meets its conditions under "Met when" in the quality standard. Ask again only for what is still missing.
- When the author does not know, offer a draft, or leave a gap in square brackets and add it to the open items.
- Never ask the author to write a rule, a check or what a good answer must have. Ask what goes wrong, and write the rule or the check from the answer.
- Write down only what Claude would get wrong without being told. When an answer describes what any capable writer does anyway, such as "check the spelling", thank the author and leave it out. When an answer repeats a textbook method, ask where the author does it differently: that difference is what the skill is for.
- After every third part, say in one line which parts are done and which come next.

## The brief, question by question

| Question | How to ask it, with an example answer | Enough when |
|---|---|---|
| 1. Name | "What do you call this job when you talk about it at work?" Example: "the battle card". | A short name. The Builder turns it into the skill's name: lowercase words joined by hyphens |
| 2. The job | "Finish this sentence: After using this, [who] can [do what]." Example: "After using this, a product marketer can hand the sales team a one-page battle card on one competitor." | One sentence that names who, by role, and one result. Two results joined by "and" go to the test of `splitting.md` |
| 3. When it is used | "At which moment in your work do you reach for this, and how would you ask for it?" Example: "When sales tells me they keep losing to one competitor. I would say: can you make a battle card on Clockwell?" | The moment, and one request in the author's words |
| 4. What is left out | "What sounds like this job and is not part of it?" Example: "Tracking what the competitor changes on its site. Writing the comparison page." | At least one neighbouring job, or "nothing" |
| 5. The next step | "Who gets the result, and what do they do with it?" Example: "The sales team. Reps open it before a call." | The decision or the next step the result feeds |
| 6. What the user gives it | "What do you have in front of you when you start? And what would someone at another company have to tell it about their own company?" Then, for each: "Could it do the job without this?" | Each thing, marked as needed or optional |
| 7. A sample | "Can you paste or attach one typical example of what you start from, with the real names replaced?" | One sample, or a gap |
| 8. What it gives back | "What do you want back, in which language, and does anything else use it?" Example: "One page with four headings, in English. Nothing else uses it." | The result in one line, its language, and whether another step relies on its parts |
| 9. A good result | "Can you attach one result you were happy with, with the real names replaced?" If none exists: "Could you write about 100 words of it, in the voice you want?" | One example, or a made-up one that is replaced before the first check |
| 10. What Claude gets wrong today | "When you ask Claude for this today, with no skill, what do you have to fix in what comes back?" If the author never tried: "Try it now in a new chat, with the request from question 3, and paste me what you get. Then tell me what you would change." | At least one fault. If the author says Claude already does it well, say plainly that a skill may add little here, and ask what they would still want from one |
| 11. Limits | "What must it never do? What do you never want to see in a result?" Example: "Never a claim about the competitor without its source. Never our roadmap." | At least one limit |
| 12. The method | "Do you follow a method or a framework for this? Where do you do it differently from the book?" | The method and the differences, or "none" |
| 13. Voice | Offer the five voices of the template, and ask for one | One voice, with notes if needed |

## The build, part by part

For each part, the Builder drafts it and shows it. The questions below fill what the draft cannot.

- **When it applies.** Draft the description from answers 2 and 3: what the skill does, then "Use when" and the situations in the author's words, in the third person and under 200 characters. Ask: "Which similar requests should not use it?" For a skill of a set, leave the jobs of the other skills out of it by name. Show it to the author as the two lines at the top that tell Claude when to use the skill.
- **Purpose and success.** The purpose comes from answer 2. For success, ask: "How do you know a result is good enough to use?" Write a sentence that names the next step it feeds.
- **Inputs.** From answer 6. For each needed input, ask: "If it is missing, should it ask, or carry on and leave a marked blank?" Carrying on suits a part of the result that can stay empty, and asking suits an input without which the result is useless. For each optional input: "What changes when it is not there?" Where two can disagree, ask which one wins. Whatever the skill must know about the user's company is an input. When the author wants a fact of their own company written into the skill, say that the skill is used at other companies too, and make the fact something the user gives.
- **Its steps.** "Walk me through how you do it today, step by step." Number the steps where the order matters or where a decision or a check is made. For each choice, ask what decides it. If it posts, sends, saves or changes anything outside the conversation, add the approval as a step of its own. For a result that goes to customers, the public or a sales team, use three steps: draft, check, final version. For text for people, write in without asking the review from the reader's seat as a step before the result is shown, and its three questions among the checks, as the template gives them.
- **Rules.** "What goes wrong when someone new does this job?" Add the faults of answer 10. Each becomes one rule whose breach can be seen in the result. Where Claude could not work out why a rule holds, ask "Why does it matter?" and add the answer as one clause, such as "Never name a customer: some contracts forbid it." Ask which rule wins when two pull apart, and rank them. The rules of the standard that apply go in word for word, before the others, without asking. Tell the author what they are in one line: house rules that every skill of this kind carries, so that it never makes facts up, says when a document and a request disagree, and changes only what is corrected.
- **Checks and banned words.** "Before you pass a result on, what do you check?" Each answer becomes a yes-or-no question with the failure it prevents. Ask whether the check is needed on every result; one that is not goes into a reference file. For a check that is a count or a match against a list, such as a length limit or banned words, offer a short script, as `output-forms.md` gives it. For text for people, ask: "Which words or phrases do you never want to see in this kind of text?" They go into a reference file. The user's own style guide becomes an optional input that wins over the list.
- **The output.** "What form does it take, how long is it, what is always in it and what is never in it?" Ask for the parts in order, and what to write when there is not enough material for a part.
- **Unusual cases.** Go through the five cases of the template with the author: a missing input, thin material, two inputs that disagree, the wrong kind of input, another language.
- **Examples.** Ask for the examples of good results, the examples to avoid, each with its corrected version, and the sample of the input, with real names replaced. Claude's answer from question 10, with the author's correction, makes a good example to avoid. For each file, settle when Claude reads it, such as "before the first draft".
- **The tests.** "Give me three to five requests you would really make, with what you would attach. For each: what must be true of the result before you would accept it?" Turn each answer into something that can be judged yes or no. If the author says "it should be good", ask what makes it good, until the answer can be checked. The faults of answer 10 make the best ones. One test is a normal request, and one is a request where something is wrong. Ask which model the author uses, by the name shown where they pick the model, and name it in the tests. Then ask for requests that should make Claude pick up the skill, and for near misses that should not.
- **The skill card.** Draft it from the build: what the skill does and for whom, version 1 with the date and the reason, the model, what a user needs, how to install it and ask for it, and what it is not for, from answer 4.

## When something is unusual

- If the author does not know an answer, offer a draft to react to, or leave a gap in square brackets and list it.
- If the author asks for something the standard does not allow, such as no tests, say in one line what the standard asks and why, and keep to it.
- If the idea holds several jobs, follow `splitting.md`.
- If the idea is still vague, or the author doubts that it is worth a skill, say that the Idea helper works that out, with the request "Use the pmm-skill-idea skill to work out my idea". If the author prefers to go on here, ask the brief's questions.
- If the author asks for everything at once, draft every part from what the conversation holds, leave a gap in square brackets for each answer still missing, show the whole draft, and go through the gaps afterwards.
- If the author asks whether a skill is good, or asks for a check, say that the Grader checks it, with the request "Use the pmm-skill-grader skill to check this skill".
- If the author gives a link in place of the material, ask for the text or the file.
- If the material is in another language, the skill still works in the language of answer 8.
- If the author brings a prompt or an assistant from another AI tool, turn its features into what a skill has: its variables become inputs, and its knowledge files become reference files or material the user gives. A feature with no counterpart goes on the list of open items.
