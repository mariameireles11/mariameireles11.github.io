---
title: "Rules Engine"
order: 2
icon: "⚙️"
tags: "Systems · Safety"
card_meta: "Blip · Rules engine"
card_title: "Safer high-risk operations"
card_line: "A rules engine built so new actions are easy to add."
cover: "images/rules-engine/cover.png"
meta: "Blip, from Flutter · Rules engine"
headline: "Making high-risk operations repeatable"
subtitle: "A rules engine that lets operators set up risky actions quickly and safely, starting with one real job."
context: "Internal tools for trading and risk teams that manage thousands of live markets"
role: "Product Designer, end to end: discovery, information architecture, interaction design, UI and handoff"
team: "Product owner, product manager and engineers"
outcome: "An MVP delivered in milestones, with success metrics defined before launch (time on task under 2 minutes), and a structure that lets other designers add new actions with low effort for design and engineering."
next: "bet-management-ui"
---

## The problem

When something goes wrong in live trading, such as a data error or a disputed result, operators have to act fast: void bets placed in a time window, stop results from being settled automatically, or suspend markets.

These actions were manual, repetitive and risky. A wrong selection could affect thousands of customers, and some fixes needed help from engineering.

**How might we let operators set up these actions themselves, quickly and safely, and later automate the ones they repeat?**

## Discovery

I started by learning how other tools structure automation. I benchmarked Zapier, Make, Power Automate, Camunda, Tray.io and Notion database automations, comparing how they handle triggers, filters, paths, loops, testing and versioning.

Then I looked inward: how operators already worked around the problem, which internal tools they used, and which real cases came up again and again in meetings with the product owner and the team.

**The most important insight:** operators think in the sports hierarchy, from sport to event to market to selection, not in database filters. Any rule builder had to speak their language.

<figure markdown="1">![Discovery: competitor benchmark and use cases](images/rules-engine/01.png)</figure>

## Information architecture

With the benchmark and the use cases, I defined a simple model for a rule:

<p class="rule">Trigger → filters → action → (optional) paths → fail-safe → test → publish</p>

and a list of rules showing who created each one, its state, the apps it impacts and when it was created. This gave the team a shared vocabulary before we drew any screens.

<figure markdown="1">![The rule model, from creating a rule to publishing it](images/rules-engine/02.png)</figure>

## Decisions

### 1. Start with one action, not a full rules engine

A complete rules engine was too big for a first release. We started with one high-value action, **voiding bets by time range**, and delivered it in milestones. It let us test the hardest parts first: the hierarchy picker and the safety patterns.

### 2. Build it so the next action is easy

I designed the rule model, components and patterns so they could be reused for any new action, not only the first one. After the MVP, other designers could add new actions with low effort, and engineering could build them on the same foundations instead of starting from scratch.

<div class="gallery" markdown="1">
<figure markdown="1">![The first action](images/rules-engine/03.png)</figure>
<figure markdown="1">![A later action built on the same patterns](images/rules-engine/04.png)</figure>
</div>

### 3. A multi-level picker that follows the hierarchy

Operators choose from the top of the hierarchy down to a single selection in one popover, or search directly by ID. The field shows a pending state until they confirm, and long paths show in full on hover. Separate dropdowns for each level made people lose context.

<figure markdown="1">![The multi-level hierarchy picker](images/rules-engine/05.png)</figure>

### 4. A dual list for markets, with clear rules

All markets on the left, selected markets on the right, with "send all" and one-by-one controls. Selection-level actions are limited to one market, and tooltips explain why.

<figure markdown="1">![The dual-list market selector](images/rules-engine/06.png)</figure>

### 5. Safety by design

All actions have a summary on the right that tells the user what has been selected so far. And even after clicking to apply the action, every action ends in a confirmation that repeats exactly what will change and where. Riskier actions get an extra question, and the kill switch gets a clear warning.

<figure markdown="1">![The summary panel and confirmation](images/rules-engine/07.png)</figure>

### 6. A segmented control, not a toggle

Operators work across two catalogues. They are two equal options, not an on/off state, so I chose a segmented control: both options stay visible, neither looks like the default, and the choice is always explicit.

## Measuring success

Before launch, I defined with the PM how we would know it worked:

- Time on task under 2 minutes, from creating the task to confirmation;
- Results consistent across both catalogues;
- How people find events: by ID or by browsing the hierarchy.

## Final thoughts

I was able to learn to:

- **Learn from tools outside the domain**: automation products had already solved many of the structural problems;
- **Ship the smallest valuable piece first**, and use it to test the riskiest patterns;
- **Design the system, not only the feature**: a reusable structure meant other designers and engineers could extend it easily;
- **Design for the high-stakes moment**: in tools like this, the confirmation screen matters as much as the main flow.

What I would do better:

- Add rule versioning and testing earlier. Every tool I benchmarked had them.
- Measure the success metrics over a longer period after launch.
