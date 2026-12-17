# Claim rules

## Contents

1. Status and "true as of"
2. Claim types
3. From fact to Say
4. Proof: what counts, and scope traps
5. Comparative claims and superlatives
6. Gotchas: hosting and infrastructure
7. Gotchas: AI and data products

## 1. Status and "true as of"

Every fact carries a status:

- **Confirmed:** traceable to the user's material: a spec, a document, a certificate, measured data, or stated by the user as fact.
- **Gap:** needs proof that the material does not hold. It stands in square brackets and under open items.
- **Cut:** contradicted by the material, or impossible to substantiate. It is removed, with the reason under open items.

"True as of" says when: a launch phase (Alpha, Beta, general availability), a version or a date. A fact true in Beta may change at general availability, so an Admit tied to a phase goes under open items as a gap with that phase.

## 2. Claim types

The type says what a claim needs before it ships.

| Type | Example | Needs before it ships |
|---|---|---|
| Fact | "Full root access." | A source: spec, docs, contract, certificate |
| Mechanism | "Storage is separate from compute, so a failed host doesn't take your disk with it." | Engineering confirms how it works, including the limits |
| Measured outcome | "New servers are reachable in under [X] seconds." | A number, a method and a date |
| Comparative | "Five plans, against [N] instance types at [competitor]." | A named, dated, like-for-like baseline, plus review. Battlecards only |
| Outcome promise | "Your data is always safe." | Never shipped to technical readers. Rewrite it down into a type above |

Prove holds facts and mechanisms, because those are what an engineer can verify. A Mean may describe an outcome, but only one that follows from its Prove.

## 3. From fact to Say

The canvas is a translation chain read upward: Prove (the fact), then Mean (so what, compared with the alternative in Answers, for the audience in For), then Say (the compression).

- Each step answers "so what?" for the one below. Stop at the first step the audience would act on.
- The "so what" is always relative to the alternative. "Network storage" means nothing on its own; "unlike a local-disk server, a host failure doesn't mean restoring from backup" does.
- What lacking it costs the customer is the Problem line.
- A fact that resists translation is usually one every alternative has. Move it to the Foundation line.
- Name the situation, not the abstraction: not "saves time" but "skip the reinstall when you need more RAM".

## 4. Proof

From strongest to weakest:

1. A public artifact anyone can verify: docs, a spec page, a certificate with its scope, status page history, open-source code.
2. Measured data, with its method and date.
3. Third-party evaluation: an independent benchmark, an analyst report, review sites.
4. Customer evidence: a named case study, an attributable quote, usage numbers the user may publish.
5. Internal assertion: someone on the team says so. This is a gap until one of the above backs it.

A feature list is not proof on its own. It becomes proof when an engineer could check each item: in the docs, in the console, in a contract.

Scope traps that technical readers check:

- **Certifications** cover a scope: a legal entity, locations, services.
- **Benchmarks** have conditions: hardware, region, payload, concurrency.
- **SLAs** have definitions: what counts as downtime, the measurement window, exclusions, credits. Quote the contract figure.
- **"Unlimited"** almost always has a fair-use policy.
- **Laws that apply to everyone** ("the privacy law applies") are true but not distinctive. The distinctive fact is the jurisdiction, the location or a specific commitment in a contract.

## 5. Comparative claims and superlatives

- Superlatives ("fastest", "cheapest", "only", "first", "#1", "best") are comparative claims against every competitor. A specific fact usually beats the superlative anyway.
- Implicit comparisons count too: "unlike other providers, we..." is comparative without a name.
- Most markets require advertising claims to be truthful and verifiable, and allow comparative advertising only under conditions. So each of these claims goes under open items with who checks it, and none is cleared here.

## 6. Gotchas: hosting and infrastructure

| Phrase | What the reader checks | Write instead |
|---|---|---|
| 99.9% or 99.99% uptime | SLA or measurement? What counts as down? | The contract figure and its definition. 99.9% allows about 8.8 hours a year, 99.99% about 53 minutes |
| Zero downtime, instant | For which operation? | The operation and its real duration |
| Unlimited | The fair-use limit | The actual limit, or "no fixed cap; fair-use policy applies" |
| Secure, safe | Against what? Which controls? | The controls: encryption, isolation, certifications, patching |
| Compliant | Certified, audited or self-assessed? Who is responsible for what? | What the product provides (agreement, data location, certifications) and what stays the customer's job |
| Encrypted | At rest, in transit, who holds the keys | Each one that applies |
| Backups | Frequency, retention, restore tested, where stored | The schedule, the retention and the restore process |
| Scales automatically | What scales, triggers, limits, cost | The mechanism and its limits |
| No lock-in | Export formats, standard technology, contract terms | The concrete exit path |
| Open source | Which licence, which parts | The licence and what is open |
| Own, yours | Rented or owned? Whose terms apply? | What the customer controls |

## 7. Gotchas: AI and data products

AI buyers ask three things first: can I trust the output, what happens to my data, and who is accountable. Claims that touch any of them get checked here.

| Phrase | What the reader checks | Write instead |
|---|---|---|
| Private, your data stays yours | Where do prompts, outputs and files go? Which model providers see them? | Where data is processed and stored, and which settings send it elsewhere |
| Never used for training | Whose policy? All models, also those of other providers? | The policy per kind of model, with the contract or terms that say so |
| Sovereign, hosted in one region | Inference, storage, logs, backups, support access: all in that region? Which jurisdiction? | Each location and the entity that operates it, and what changes when an outside model is switched on |
| Isolated, dedicated | Databases, compute, keys, logs, backups, support access | What is separated per customer and what is shared |
| Accurate, hallucination-free | Measured how, on which tasks? | The evaluations, citations or guardrails that ship, and that output still needs checking |
| Human in the loop | Where exactly, and is it enforced? | The review step and who can skip it |
| Model-agnostic, any model | Which providers and models, today? What breaks when one is retired? | The supported list, how switching works, and the retirement policy |
| Cheaper | Per token, per task, or total cost? Against what? | The pricing basis. If the gain is control and not price, say so |
| Production-ready | SLA, support hours, incident process in this phase? | What is in place now, with "true as of" |
