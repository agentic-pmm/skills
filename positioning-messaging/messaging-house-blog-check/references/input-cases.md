# What to do with each kind of input

Version: 4
Date: 16 December 2026

Read at step 1. Go through the cases in order. Each one that fits applies, and a case that says stop ends the run there.

| Case | What to do |
|---|---|
| No document at all, the first time in a conversation | Show the opening message of `references/opening-message.md`, word for word, and nothing more |
| The request is only to put the flags of a report in the doc | Go to step 14. No house, brief or new check is needed |
| The draft is missing, and the house, the brief or both are given | Say which documents you received, ask for the draft, and stop |
| The house or the brief is missing | Say what you received, ask for the missing one, and stop |
| A document is the wrong one, such as a sales deck given as the house | Say what you received, ask for the right one, and stop |
| A document is given and cannot be opened, such as a Google Doc link while the connector is off | Say which document, ask the user to paste its text or attach it, and stop. Never run the check without a document the user gave. An optional document is left out only on the user's go-ahead, and the report says so |
| Any document given is a Google Doc with more than one tab or with pending suggestions, or a Word file with tracked changes | Ask once, for every such document in one message, which tab holds the text, and whether the pending suggestions or tracked changes count as accepted or as rejected. Wait |
| The draft holds comments | Leave them out: comments are never part of the draft |
| The draft holds flags of an earlier check: bracketed text or comments that start with "PMM FIX", "PMM GAP", "PMM ALIGNMENT" or "PMM OPPORTUNITY" | Say how many you found, ask the user to have them cleared from the doc first, and stop. Never read a flag as text of the blog |
| The draft is not a blog post, such as a landing page or a newsletter | Say that this skill is built for blog drafts, and stop |
| The documents are about different products, and they are not a product and a feature of it | Ask which belong together, and stop |
| More than two messaging houses are given, or two for the same product | Name the houses you received, ask which ones count and which wins, and wait |
| Two messaging houses are given, one for the product and one for a feature of it | Say which you take as the product house and which as the feature house, state the split of `references/house-and-time-checks.md`, and wait for the PMM to confirm or correct it. Put this in the same message as the question on the optional documents, where that is asked too |
| The three required documents are there, and the hub, the voice guide or both are not | Ask as `references/opening-message.md` sets out, once, and wait |
| The draft is a revised version of one checked before | Run a new, full check. Say in the chat that it is not compared with the earlier report |
| The links of a document cannot be seen, such as in pasted text | Run the check, and rate links as "Links that cannot be seen" in `references/blog-placement-map.md` sets out |
| The draft is not in English | Run the check. At step 6, search by reading, as `references/absolute-words.md` sets out for another language, also where code can run: the script knows the English words only |
| The request asks for one part of the check, such as "which pillars does it miss?" | Run the full check. In the chat, answer the question first, in at most 40 words, then give the usual lines |
| None of the cases above | Say in one line what you will check, check each house's age as `references/house-and-time-checks.md` sets out, and go to step 2 |
