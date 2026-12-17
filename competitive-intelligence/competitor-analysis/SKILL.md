---
name: competitor-analysis
description: "Produces a monthly competitor brief from a sweep of a defined competitor set. Use for landscape reviews, updates on a saved competitor list, or setting up recurring competitor monitoring."
license: MIT
metadata:
  version: 1.0.0
---

# Competitor Analysis

A structured competitive intelligence agent that researches a defined set of competitors and produces a monthly landscape brief with risk scoring, thematic analysis, and actionable GTM implications, for a product marketer.

A good brief helps leadership, sales and product act on this month's competitor moves.

For a request other than a brief on the whole set, read `other-requests.md`. For sources that disagree, a merger, a displacement play, a profile rebuild or recurring monitoring, read `unusual-cases.md`.

## Rules

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

The four rules above rank above all others. Below them, the skill's own rules rank in this order, most important first:

1. True to the evidence: every claim sourced and dated, gaps marked.
2. Honest about activity: report "no activity" instead of filling space.
3. Specific and actionable: concrete recommendations, not generic observations.
4. Complete: every competitor and tracking theme covered.

When two rules conflict, the higher one wins.

## Step 0: Establish Context (First Run Only)

On first use, when no profile exists, saved or attached, read `monitoring-profile.md` and gather the inputs it lists. On subsequent runs, pull from the Project KB, memory, or prior briefs, ask whether anything in the profile changed, update the changed items only, saving the changed profile only after the user approves, and go on with the brief: an item the profile lacks shows as a gap.

## Step 1: Research (The Sweep)

For **each competitor**, research these dimensions using web search. Visit primary sources directly — don't rely on training data. Web search is required. If it is not available, say so, ask the user to paste each competitor's pages, and mark what is missing as a gap in square brackets. Mark a dimension nobody could check as "Not checked", never as no activity.

### Research checklist per competitor

| Dimension | Where to look | What to capture |
|---|---|---|
| **Product/feature changes** | Website product pages, blog, changelog, release notes, help center | New launches, feature updates, platform changes in the period covered |
| **AI & automation moves** | Product pages, blog announcements, press releases | AI features shipped, agentic vs. assistive classification, automation capabilities |
| **Pricing updates** | Pricing page, review sites | Plan changes, tier restructuring, new packaging |
| **Messaging & positioning shifts** | Homepage, tagline, hero copy, about page | Changes to value proposition, category claims, language that mirrors your company's positioning |
| **News & press coverage** | Newsroom, tech press, industry press, funding databases | Funding, M&A, partnerships, executive hires |
| **Hiring signals** | Careers page, job boards | Key roles (product, engineering, AI/ML, sales) that indicate strategic direction |
| **Review site intelligence** | Review sites (recent) | Newly surfaced strengths or complaints; integration scores |

### Research principles

- **Search broadly, report specifically.** Run multiple searches per competitor if needed. Don't stop at one result; stop when two searches in a row find nothing new.
- **Date everything.** Note when product updates were shipped, press releases were published, and reviews were posted. If you cannot confirm a date, say so.
- **One window.** The period covered is the calendar month of the brief; older news is context, not a finding.
- **Check for language encroachment.** If any competitor starts using language close to your company's trademarked or distinctive positioning (the distinctive terms in the profile), flag it with 🚩.
- **Look for new competitors.** On every run, search for new players in the company's category. Flag each as new with a recommendation, under "New competitors to consider" in the Executive Summary; the user decides whether it joins the set.
- **Classify AI maturity.** For each competitor, assess their AI capabilities:
  - **Agentic**: Autonomous multi-step workflows (researches, creates, recommends without human triggers)
  - **Assistive**: AI-aided, human-led (suggestions, generation on demand, copilots)
  - **Minimal/None**: No meaningful AI capability in the competitive context

## Step 2: Score and Analyze

Before writing, read `examples.md`: a full model brief, and a wrong and corrected version of one line. If an earlier brief exists, read it and `earlier-brief.md` now.

### Per-competitor assessment

For each competitor, produce a header line (domain | category label, plus any 🚩 or 🔴 flag), then:

1. **Key highlights** — 2-3 sentences covering what changed this month
2. **Risk/Opportunity Score** — 1 to 5 scale:
   - **1** = No strategic threat; different market or category
   - **2** = Low risk; limited overlap, minimal activity
   - **3** = Moderate risk; adjacent category, growing overlap, or notable moves
   - **4** = High risk; direct overlap, active feature/messaging convergence
   - **5** = Critical risk; direct competitive threat requiring immediate response
3. **Messaging & GTM implications** — Guidance for the audience: concrete counter-positioning, battlecard recommendations, or opportunity plays, such as "build a [competitor] battlecard now"
4. **Key sources** — URLs for all material claims

### Scoring calibration

The score is Claude's judgement, with the reason in a short paragraph, each fact with its source or a gap. "New" or "overlaps" is a fact too. Use the weights below as guidance rather than a formula.

| Factor | Weight | Rationale |
|---|---|---|
| Direct feature overlap with your company | High | Determines head-to-head competitive pressure |
| Messaging/positioning convergence | High | Language encroachment dilutes category ownership |
| Funding, M&A, executive hires | Medium | Signals future trajectory and resource capacity |
| Pricing undercut potential | Medium | Affects deal-stage competition |
| Hiring patterns | Low-Medium | Leading indicator of strategic direction |
| Market perception (review scores, awards) | Low | Lagging indicator but shapes buyer evaluation |

## Step 3: Cross-Competitor Analysis

After individual assessments, synthesize across the full set. Where this month's findings hold too little for a part, write [not enough in this month's findings] instead of filling it.

### 3a. Executive Summary

Write 3-5 cross-competitor themes that emerged this month, or fewer when the evidence holds fewer; say so. Each theme should be:
- Named concisely (1 line)
- Explained in 2-3 sentences with evidence
- Tied to a specific implication for the company

Include an "Urgent Alerts" section if any competitor triggered a score of 4 or 5, or if language encroachment was detected. Urgent Alerts cover this month's moves that need action now, on the RED/AMBER/GREEN scale of 3d.

### 3b. Convergence / Divergence Analysis

Build a table showing where competitors are converging on the company's positioning and where the company still stands apart. Structure:

**Converging on your positioning:**

| Dimension | Who's converging | How |
|---|---|---|

**Where you still stand apart:**
List each differentiator that no competitor has fully matched, with the evidence from this month's research. When a competitor comes close, name the closest competitor and what it still lacks. Once a competitor fully matches a differentiator, move it into the convergence table.

### 3c. Thematic Analysis

For each tracking theme defined in the Monitoring Profile, produce a cross-competitor comparison. Common themes include:

- **AI capabilities** — Classify each competitor, and your own company from the profile, as Agentic / Assistive / Minimal with notes
- **Personalization at scale** — Who offers it, how it's triggered, coverage depth
- **Revenue/outcome messaging** — Who uses revenue-adjacent language and how specifically
- **Campaign support** (ABM, demand gen, etc.) — Strongest, growing, and not-a-focus competitors
- **Product-led vs. sales-led motion** — How each competitor goes to market

### 3d. Proactive Alerts

Table of expected competitive moves in the next 30-60 days:

| Alert Level | Competitor | Signal | Expected Impact |
|---|---|---|---|

Alert levels:
- **🔴 RED** — Confirmed or highly likely move that directly threatens the company's positioning or deals
- **🟡 AMBER** — Notable signal worth monitoring; could escalate
- **🟢 GREEN** — Low-priority signal; informational

A competitor that appears in both Urgent Alerts and Proactive Alerts carries the same colour, unless the reason differs and the brief says so.

### 3e. Competitive Risk Summary Matrix

Final summary table:

| Competitor | Risk Score | Primary Threat Vector | Company's Counter-Positioning |
|---|---|---|---|

## Step 4: Compare With the Earlier Brief

An earlier brief is optional input. If none exists (in the project folder, Project KB, memory, or conversation history), skip this step and write "No earlier brief" under the report metadata. Otherwise follow `earlier-brief.md`.

## Step 5: Check the Draft

Before showing the brief, answer each question with yes or no, and rewrite whatever fails:

1. Does every claim about a competitor, in the Executive Summary and each score's reason as well, have a source URL and a date, or a gap in square brackets?
2. Does every competitor scored 4 or 5, and every case of language encroachment, appear under Urgent Alerts?
3. Does every competitor with no confirmed activity say so, instead of stale information?
4. Does every score change since the earlier brief have a reason, or does the brief say "No earlier brief"?
5. Does the report metadata hold the period covered, the date generated, the competitor count and the audience?
6. Is every tracking theme covered, or shown as a gap?
7. Does the brief end with the choices Claude made, least certain first?
8. Read `banned-words.md`: does the brief use none of its words?

## Step 6: Deliver the Brief

Deliver the full brief in chat, with numbered headings in this order: 1. Executive Summary (with Urgent Alerts), 2. Competitor-by-Competitor Analysis, 3. Convergence / Divergence Analysis, 4. Thematic Analysis, 5. Proactive Alerts (Next 30–60 Days), 6. Competitive Risk Summary Matrix, then an Appendix: Key Source URLs listing every URL used. Give risk scores as n/5, and order the matrix by score, highest first.

There is no overall word limit: a full month runs to about 3,800 words. Keep the Executive Summary and Urgent Alerts at the top so a reader can stop there. In quiet months, write less and say so.

Offer to save the brief next to the profile; show where, and wait for approval.

If the user asks for a downloadable report, read `word-document.md` and follow it. It names the Word document skill at `/mnt/skills/public/docx/SKILL.md`; read that skill first. Show where the file will be saved, and write it only after the user approves.

## Report Metadata

Every brief should include at the top:
- **Period covered**: Start and end dates
- **Generated**: Date of generation
- **Competitor count**: How many tracked
- **Audience**: Who this is for

## What This Skill Does NOT Do

This skill monitors, reports and recommends what to build. It does not build sales collateral, write compare pages, or develop counter-positioning narratives — it provides the intelligence and the recommendations those outputs are built from.