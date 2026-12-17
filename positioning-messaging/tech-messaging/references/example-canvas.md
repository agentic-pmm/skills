# Example of a finished document

Mosswire is a made-up AI platform as a service, and every fact, figure and quote about it is made up. The example shows the form and the level of detail. Nothing in it is a source.

---

# Messaging house: Mosswire

True as of: Beta, November 2026 · Built from: product notes, pricing sheet, notes from five customer interviews

## 1. The canvas

| | |
|---|---|
| **Promise** | AI features in production, without sending prompts outside the EU or running GPUs. |
| **For** | Engineering teams at European software companies that already run an AI feature in production |
| **Instead of** | A model API hosted in the US |
| **Problem** | "Every enterprise deal stalls at the same question: where do our prompts go? I can't answer it in one sentence." |

| | Pillar 1 | Pillar 2 | Pillar 3 |
|---|---|---|---|
| **Answers** | A model API hosted in the US | Running open-weight models on rented GPUs | Building retrieval and agents in-house |
| **Say** | Your prompts stay in the EU by default. | Open-weight models, without running the GPUs. | Agents on your documents, without building retrieval. |
| **Mean** | You can tell a customer's security reviewer in one sentence where every prompt is processed and stored. | You call a model over an API, and nobody on your team is on call for drivers or capacity. | You load your documents once, and every agent you build can search them without new retrieval code. |
| **Prove** | Inference, storage and logs run in two data centres, in the Netherlands and Germany · the data processing agreement states that prompts and outputs are not used for training · logs are kept 30 days by default and can be set to zero | 14 open-weight models behind one API endpoint · billed per million tokens, with no charge for idle time · [p95 time to first token: figure to add, with model, region and date] | One document index per workspace, up to 50 GB · every agent run is logged step by step, with the passages it retrieved · agents call your own tools over HTTP |
| **Admit** | Models from outside providers are off by default; switching one on sends its prompts outside the EU. | No fine-tuning in Beta: you bring prompts and documents, not your own weights. | No built-in evaluation yet: you still check the answers yourself. |

**Foundation:** API keys per project, streaming responses, a usage dashboard.

## 2. Descriptions

- **25 words:** Mosswire is a hosted model API and agent runtime in the EU: AI features in production without sending prompts outside the EU or running GPUs.
- **50 words:** Mosswire is a hosted model API and agent runtime in the EU, for engineering teams at European software companies that already run an AI feature in production. Inference, storage and logs run in the Netherlands and Germany, so you ship without sending prompts outside the EU or running GPUs.
- **100 words:** Mosswire is a hosted model API and agent runtime in the EU, for engineering teams at European software companies that already run an AI feature in production. Your prompts stay in the EU by default: inference, storage and logs run in the Netherlands and Germany. You call 14 open-weight models behind one API endpoint, billed per million tokens, and nobody on your team runs GPUs. Your agents search your documents from one index per workspace, without new retrieval code. Models from outside providers are off by default, fine-tuning is not available in Beta, and you still check the answers yourself.

## 3. Open items

| Open item | Gap or claim to check | Blocks which line | Who can answer |
|---|---|---|---|
| p95 time to first token, with model, region and date | Gap | Pillar 2, Prove | Engineering |
| "Your prompts stay in the EU by default" and the two data-centre locations: do backups and support access stay in the EU too? | Claim to check: privacy | Promise; Pillar 1, Say and Prove; the descriptions | Engineering, legal |
| "not used for training" and "logs are kept 30 days by default and can be set to zero": does the agreement say both, for every model? | Claim to check: privacy | Pillar 1, Prove | Legal |
| "billed per million tokens, with no charge for idle time" | Claim to check: pricing | Pillar 2, Prove; the 100-word description | Product manager |

**Close first:** where backups and support access sit, because the Promise and the first pillar rest on it.

**Ask three customers:**

1. What made you start looking for another way to run AI in production?
2. What would you have used if Mosswire did not exist?
3. In your own words, what changed in your security reviews once your prompts stayed in the EU?

---

Choices made, the least certain first:

1. Pillar 1 comes first, because four of the five interviews open with the question where prompts go. A count of which pillar closes deals would settle it.
2. The Promise leaves agents out, to stay one sentence a customer could repeat. Testing the line with three customers would settle it.
