# Technical voice

Factual does not mean flat. In technical messaging the voice comes from precision, rhythm and directness, not from adjectives. A line can be dry and still sound like someone who has used the product.

## Contents

1. Core rules
2. Before and after
3. Skeptic pass question bank

## 1. Core rules

- **Docs test.** Every claim survives being pasted into the product documentation. If it would embarrass the docs team, rewrite it.
- **Adjective to fact.** Replace every adjective with the fact behind it, or cut it. "Developer-friendly" becomes the APIs, SDKs and command-line tool that ship.
- **Numbers carry units and conditions.** "Up to 64 GB RAM per server", not "lots of RAM"; "deploys in under a minute on a new project", not "deploys in under a minute".
- **Second person, active voice, short sentences.** "You resize from the control panel", not "Resources can be adjusted".
- **Noun first for engineers, outcome first for buyers.** In Prove, say what it is before what it means. In Say and Mean, leading with the outcome is fine, as long as the fact sits right under it in Prove.
- **No exclamation marks.** No rhetorical questions in claims. No "just" for things that take effort.
- **Playful is fine while the fact stays intact.** "Servers die. Your disk doesn't go with them." works. Humour that replaces the fact does not.

## 2. Before and after

| Before | After | Why |
|---|---|---|
| "Customers can do whatever they want with their server." | "Full root access: install any operating system, web server, database or language." | Every host has an acceptable-use policy; engineers know it, so the line reads as untrue |
| "Your data is kept safe in our datacenters." | "Stored in [country] data centres. ISO 27001 certified for [scope]." | Location is not a security control; name the controls |
| "Seamlessly switch plans." | "Switch plans from the control panel. Takes one reboot, about [X] minutes." | "Seamless" is the first thing an engineer will test |
| "Unlike our competitors, we don't overwhelm you with choices." | "Five plans. Pick one now, resize later." | An unnamed competitor reads as filler, and it is a comparative claim with no baseline |
| "Blazing-fast API with world-class reliability." | "p95 latency of [X] ms from [region]. [Y]% monthly SLA." | The adjectives replaced by the numbers they implied |
| "Developer-friendly platform." | "REST API, an infrastructure-as-code provider, and SDKs for [languages]." | The reader wants the list, not the adjective |
| "AI-powered insights." | "Groups related alerts into one incident, so you get one page instead of forty." | Says what the AI does and what changes for the user |

## 3. Skeptic pass question bank

Pick the two or three sharpest per claim, for the role most likely to read it.

**Engineers and system administrators**

- What exactly happens during [operation]? Reboot, downtime, any risk of data loss?
- Under what conditions was that number measured?
- What is the limit, and what happens when I hit it?
- What do I still do myself, and what is automated?
- How do I get my data out?

**Security, privacy and data protection**

- Which entity, locations and services does the certification cover?
- Where is data stored and processed, including backups and support access?
- Is there a data processing agreement? Who are the subprocessors?
- Who holds the encryption keys?

**Finance and procurement**

- What does it cost at our size, including add-ons and traffic?
- Is it billed per hour or per month? Is there a minimum term?
- What are the SLA credits, and are they automatic?

**AI and data products**

- Where do prompts, outputs and uploaded files go? Which model providers see them?
- Is any of our data used to train a model? Whose terms say so?
- How long are prompts and logs kept, and who can read them, support staff included?
- How do we check that the output is right? Evaluations, citations, human review?
- Who is accountable when the model gets it wrong?
- What happens when a model is retired or a provider changes its terms?

**Anyone comparing alternatives**

- Compared with what, exactly? Checked when?
- Doesn't the alternative already do this?
