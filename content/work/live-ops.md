---
title: "Live Ops"
order: 4
icon: "🗓️"
tags: "Strategy · Library · Roadmap"
card_meta: "Arkadium · Systems"
card_title: "Live Ops library"
card_line: "A UX Live Ops library and roadmap, built like Lego."
cover: "images/live-ops/cover.png"
meta: "Arkadium · 2022–2024 · Strategy and systems"
headline: "Live ops strategy for new games"
subtitle: "A UX Live Ops library and roadmap, built like Lego."
context: "Live ops features (events, competitions, rewards) for two new games, one portrait and one landscape"
role: "UX Designer: I proposed and led the work, from benchmarking to flows, wireframes and documentation"
team: "PO, Head of Product, game design, art and development"
outcome: "A prioritised feature roadmap and a UX Live Ops library of reusable patterns that made new features faster and consistent across both screen orientations."
next: "farfetch"
---

We wanted our new and future games to have features that improve player investment and content.

## Why live ops?

Our games used to get few updates after launch and were easy to “fire and forget”. Most of our players engaged with only one game, for a short time.

We wanted our players to have a modern, complete game experience through live ops and a meaningful monetisation and reward system:

- **Engaging progression system, unlockable content and meaningful goals to strive for**
- **Fresh and regularly updated content to keep the game experience engaging and interesting over time**
- **Balanced revenue model that serves players’ needs and provides a sustainable experience**

## User experience driving the conversation

In conversations with the PO and the Head of Product, I proposed leading the Live Ops work. The idea was to:

- Benchmark the top-grossing competitors of our 2 games in development, and their features;
- Align and filter games and potential features to benchmark;
- Run a deep benchmark of the selected games and features.

<figure markdown="1">
![The design sprint for the first batch of live ops features](images/live-ops/01.png)
<figcaption>The design sprint I proposed, and got approved, for the first batch of live ops features. I wanted a clearer, higher-level view of all the features: which ones needed more time, more art or more logic, what needed to stay consistent, and what could be reused between features.</figcaption>
</figure>

## UX process

### 1. Discovery and benchmarking

With the list of games and features ready, I spent time playing the games and experimenting with the features. Because live features run on a calendar, I benchmarked some of them at the same time (once an event ended, I might not get access to it again).

In this first stage, I recorded the features on video, then took screenshots and documented in FigJam each feature's full flow, its impact on the game, the interactions and the UI elements.

I wanted the first batch to cover different types of features: PvP, teams, single-player competitions, collection challenges, consecutive levels, races and more. Having one of each type (in mechanics, UI and UX) helped me understand the common behaviours, components and messages.

*Why was this important?* To make it easier to adapt features to different games, I wanted to create a **UX Live Ops library**: build live ops like Lego, and deliver value efficiently and consistently.

<div class="callout" markdown="1">
<span class="callout-label">💡 Decision</span>

Benchmark one feature of each type and build a reusable library, **instead of** designing each feature from scratch, **because** the same patterns would be adapted to many games and both screen orientations.
</div>

<figure markdown="1">
![An organised benchmark board](images/live-ops/02.png)
<figcaption>An example of an organised benchmark board I presented to stakeholders, the PO and Game Design, with notes on conclusions and key insights.</figcaption>
</figure>

### 2. Flow diagram alignment

From the benchmark conclusions and insights, I created a diagram of the ideal flow: what was worth keeping and what we should avoid.

These flows, and especially the conversations around them, became the cornerstone of the roadmap and guided my wireframes. They also saved time in wireframe reviews, because the main interactions had already been approved through the flows.

<figure markdown="1">
![A flow diagram with low-fidelity wireframes](images/live-ops/03.png)
<figcaption>Each benchmark board has its own flow diagram. This example includes some low-fidelity wireframes I designed so stakeholders could see the complexity of certain screens, which could greatly affect roadmap conversations.</figcaption>
</figure>

### 3. Feature priority and roadmap

I created a Confluence page listing the features to work on, starting with the 12 I had benchmarked (I later added 3 more). It made them easy to find, opened the conversation about priorities, and later held the wireframes and other documentation.

<figure markdown="1">
![The feature documentation, ordered by priority](images/live-ops/04.png)
<figcaption>The latest version of the main feature documentation, ordered by priority.</figcaption>
</figure>

### 4. Feature high-level wireframes

We were developing 2 new games when this work started, so we decided to implement the features in Solitaire Kitchen and Journey Match’s games. This added a challenge: one game was landscape and the other portrait.

<figure markdown="1">
![The feature's flows and their impact on the game](images/live-ops/05.png)
<figcaption>The feature's flows and their impact on the game. At the top, I always start with the first-time user experience, including onboarding (when needed) for the most important things to teach.</figcaption>
</figure>

<div class="gallery" markdown="1">
<figure markdown="1">
![UX adapted to the game's UI](images/live-ops/06.png)
<figcaption>An example of UX fully adapted to the game's UI, with detailed notes on specific behaviours and component variations.</figcaption>
</figure>
<figure markdown="1">
![A pop-up in a wireframe](images/live-ops/07.png)
<figcaption>An example of a pop-up in a wireframe.</figcaption>
</figure>
</div>

### 5. UX Live Ops library

As I designed the wireframes for the first features, I built a library: basic feedback, buttons, pop-ups and other components that kept repeating. As new features were added, the library grew whenever a component or pattern could be reused.

<div class="gallery three" markdown="1">
<figure markdown="1">![Library: feedback and reward pop-up components](images/live-ops/08.png)</figure>
<figure markdown="1">![Library: button and progress components](images/live-ops/09.png)</figure>
<figure markdown="1">![Library: event screens built from shared components](images/live-ops/10.png)</figure>
</div>

<figure markdown="1">
![Component variants reused across games and both screen orientations](images/live-ops/11.png)
<figcaption>Examples of components that can be reused across different games and features.</figcaption>
</figure>

### 6. Documentation and implementation

Adapted from my [Design Specifications Template](https://mariameireles.notion.site/df6ac18a78f2481c8c6758c09cb961f6), I created a page for each feature, and pages for how several features affect each game (for example, the end screen and win-sequence rewards).

<figure markdown="1">![A feature specification page in Confluence, with flows and animation references](images/live-ops/12.png)</figure>

This documentation gathers information from different sources in one page, plus 2 or 3 video examples to guide artists on animation ideas.

In Figma, every interaction, feedback and mechanic is detailed in flows and component variants, with notes explaining each detail.

## 💡 Takeaways

This project was very ambitious and a good challenge. I quite enjoyed it.

- I could manage reviews and feedback on my deliverables, which created a continuous loop of communication: deliverables grew more complex, but each step needed fewer changes and the final one was more stable;
- It demanded more responsibility, which meant listening more to my colleagues' needs before delivering anything in Figma or Confluence;
- More time to analyse and have a strategic view of the different features allowed the creation of a UX library that streamlined the creation of new features, even complex ones, and adaptation to both screen orientations;
- It led to better-informed conversations about the roadmap and estimates. Not easy conversations, but closer to reality.
- We were closer to what the best games do, but we still wanted more original content. These features had their own challenges, and we wanted a future with original Arkadium ideas in mind.
