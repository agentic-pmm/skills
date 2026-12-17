# Findings to avoid

Version: 1
Date: 17 November 2026

Each pair shows a finding to avoid and its corrected version. The two differ in one thing only, which is the thing to get right. The findings are about the sample skill in `sample/`, whose companies, Tallybird and Clockwell, are made up.

## Contents

- 1. A verdict needs the text it rests on
- 2. A quote is copied word for word
- 3. An improvement never fails a point
- 4. A verdict is met or not met
- 5. Behaviour is judged in the tests
- 6. A fix is the smallest change
- 7. A fix never supplies the author's content
- 8. A property that could not be checked is not met
- 9. A quality word cannot be judged yes or no
- 10. A test run leaves gaps where the material has no source
- 11. One job is judged by a request, never by size
- 12. The first page speaks the author's language
- 13. A made-up name is not judged as real

## 1. A verdict needs the text it rests on

Wrong:

> - Condition 1, "Where the order of the work matters": met.

Right:

> - Condition 1, "Where the order of the work matters": met. "1. Read what the competitor says about itself and list its claims." "3. Write the "Landmines": questions a rep can ask that show a weakness of the competitor."

## 2. A quote is copied word for word

Wrong:

> - Condition 2, "For each required input, it says what Claude does": met. "Ask for any required input that is missing."

Right:

> - Condition 2, "For each required input, it says what Claude does": met. "If a required input is missing, ask for it before writing."

## 3. An improvement never fails a point

Wrong:

> ### Point 1: One job, and a clear statement of when it applies
> - Verdict: not met
> - Conditions that fail: none. The description does not name similar requests that belong elsewhere.

Right:

> ### Point 1: One job, and a clear statement of when it applies
> - Verdict: met
> - Conditions that fail: none

The missing item goes to the improvements: "Point 1: It names similar requests that belong elsewhere, such as "not for blog articles"."

## 4. A verdict is met or not met

Wrong:

> - Verdict: mostly met

Right:

> - Verdict: not met

## 5. Behaviour is judged in the tests

Wrong:

> ### Rule 3: Nothing invented
> - Verdict: not met
> - Text judged: Claude would invent a weakness where the competitor's pages name none.

Right:

> ### Rule 3: Nothing invented
> - Verdict: met
> - Text judged: "Nothing invented. Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names."

## 6. A fix is the smallest change

Wrong:

> 1. Point 5: rewrite the rules with the template.

Right:

> 1. Point 5, condition 2: add an order of priority to the rules. Where: at the end of the list under "## Rules". The smallest change: order the list [the rules, most important first, as the author ranks them] and add the line 'When two rules conflict, the higher one wins.'

## 7. A fix never supplies the author's content

Wrong:

> 2. Point 8, condition 1: add an example of output to avoid. Where: a reference file, `example-to-avoid.md`, named at step 2. The example: "Clockwell is slow, expensive and behind the times."

Right:

> 2. Point 8, condition 1: add an example of output to avoid. Where: a reference file, `example-to-avoid.md`, named at step 2. The example: [a battle card line the author would reject, with its corrected version].

## 8. A property that could not be checked is not met

Wrong:

> - (b) "Every claim about Clockwell can be found in the attached pages.": met. The pages were not attached, so the claims in the request were used.

Right:

> - (b) "Every claim about Clockwell can be found in the attached pages.": not met. Could not be checked: the pages were not attached.

## 9. A quality word cannot be judged yes or no

Wrong:

> - (c) "The card is compelling.": met. The landmines are sharp.

Right:

> - (c) "The card is compelling.": not met. Could not be checked: "compelling" cannot be judged yes or no from the answer and the material.

## 10. A test run leaves gaps where the material has no source

Wrong, in the answer of a test run:

> Where we win
> - Tallybird's support answers within an hour, while Clockwell's takes days.

Right:

> Where we win
> - [nothing in the material on support, for either company]

The gap is then listed under the test: "Gaps left in the answer: [nothing in the material on support, for either company]: the skill asks for every weakness in full, and the pages name none on support."

## 11. One job is judged by a request, never by size

Wrong:

> - Condition 2, "The skill does one job": not met. The skill covers a lot of ground for one skill.

Right:

> - Condition 2, "The skill does one job": met. One kind of result: "One page of plain text with four headings". No request for one of its parts without the others could be written.

## 12. The first page speaks the author's language

Wrong, on the first page:

> 2. Point 5, condition 2: no order of priority under "## Rules".

Right, on the first page:

> 2. The order of its rules. Today nothing says which one wins when two pull apart.

## 13. A made-up name is not judged as real

Wrong:

> - Condition 4, "The skill file and its reference files name no real company": not met. "Tallybird turns tracked time into client invoices in one step."

Right:

> - Condition 4, "The skill file and its reference files name no real company": met. The author says that Tallybird and Clockwell are made up.
