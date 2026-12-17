# An example run

Version: 7
Date: 16 December 2026

The text of one agent as the user pasted it, the answers file made from it, and the closing message that goes with it. Clockwell is a made-up company.

## The agent's text, saved as agent.txt

```text
This agent writes webinar invitation emails for Clockwell's demand generation team.

Purpose: one invitation email per webinar, for a field marketer. A good one can be sent without editing.

What you need from the user:
- The webinar title, date and time (required). If missing, ask for it.
- The speaker's name and role (required). If missing, ask for it.
- The registration link (optional). If missing, write [registration link].

Write the email as plain text, 90 to 130 words, with a subject line of at most 8 words. Include the date, the time and one reason to attend. Leave out pricing and product claims.

Keep it warm and to the point.
```

## The answers file

```json
{
  "first_name": "Maya",
  "company": "Clockwell",
  "job_title": "Head of Marketing",
  "date": "2026-12-07",
  "answers": {"1a": 2, "1b": 1, "1c": 1, "1d": 1, "3a": 1, "3b": 1, "3c": 0,
              "4a": 1, "4b": 0, "4c": 1, "4d": 1, "5a": 0, "5b": 1, "5c": 0, "5d": 1},
  "usage_fit": 1,
  "claude_setup": {"plans": ["team"], "where": 0, "store": 1, "method": 0},
  "notes": {"3c": "We retired two agents last year, but nobody planned it."},
  "quality": {
    "mode": "agent",
    "agent_name": "Webinar invitation writer",
    "agent_text_file": "agent.txt",
    "points": [
      {"point": 1, "met": true, "quote": "This agent writes webinar invitation emails for Clockwell's demand generation team.", "reason": "The first sentence names the job and the team it is for."},
      {"point": 2, "met": true, "quote": "Purpose: one invitation email per webinar, for a field marketer. A good one can be sent without editing.", "reason": "The purpose line says what it produces, for whom, and when it is good enough: sent without editing."},
      {"point": 3, "met": true, "quote": "The registration link (optional). If missing, write [registration link].", "reason": "Each input is marked required or optional, with what to do when it is missing."},
      {"point": 4, "met": false, "quote": "", "reason": "The work is described in one paragraph, with no numbered steps and no point where it checks."},
      {"point": 5, "met": false, "quote": "Keep it warm and to the point.", "reason": "A wish about tone, not an instruction, and nothing says which rule wins."},
      {"point": 6, "met": false, "quote": "", "reason": "No list of checks and no list of words to avoid."},
      {"point": 7, "met": true, "quote": "Write the email as plain text, 90 to 130 words, with a subject line of at most 8 words.", "reason": "Format, a length range, and what goes in and stays out are all stated."},
      {"point": 8, "met": false, "quote": "", "reason": "No example of a good or a bad invitation, and no document it works from."},
      {"point": 9, "met": false, "quote": "", "reason": "Nothing asks the agent to check its own draft."},
      {"point": 10, "met": false, "quote": "", "reason": "No test requests."},
      {"point": 11, "met": false, "quote": "", "reason": "No owner, version or model is named."}
    ]
  }
}
```

## The closing message

> Maya, Clockwell scores 42 out of 100: Structured.
>
> - Inventory: 14 of 20
> - Quality: 7 of 20
> - Operating system: 8 of 20
> - Knowledge: 8 of 20
> - Impact: 5 of 20
>
> - Strongest part: Inventory, 14 of 20. Weakest part: Impact, 5 of 20.
> - Not yet in place: Quality, Impact.
> - Recommendations: 17. Must have: 3. Should have: 8. Nice to have: 6.
> - What they bear on: revenue 8, risk 9, cost 4. One recommendation can bear on more than one.
>
> Start with the must-haves:
>
> 1. Set one business goal for AI in marketing, with a number and a date, and work backwards from it.
> 2. Bring your agent "Webinar invitation writer" up to the standard. Points not yet met: 7 of 11. Its grading lists what to change, point by point.
> 3. Write down your ideal customer, personas, positioning and messaging in one place.
>
> Share this report as it is, and send your CFO the email in the separate file.
>
> In the folder you named: the report as `ai-setup-report.html` and `ai-setup-report.pdf`, the email as `cfo-email.html`, and the grading of your agent as `agent-grading.html`.
>
> Ask me anything about the report, or tell me what to change: an answer, a note, or a blank in the CFO email.
