---
title: "Bet Management UI"
order: 3
icon: "🗂️"
tags: "Data-heavy tools"
card_meta: "Blip · Data-heavy tools · 2024–2026"
card_title: "Data-heavy daily work"
card_line: "Sole designer across 15+ initiatives, led by my own research."
cover: "images/bet-management-ui/cover.png"
meta: "Blip, from Flutter · 2024–2026 · Data-heavy tools"
headline: "Designing for data-heavy daily work"
subtitle: "Redesigning the search, table and detail view that traders and support agents use all day."
context: "An internal tool to search, inspect and act on bets, used all day by traders, risk analysts and customer support"
role: "The only designer on the project: I led the research and the workshops, and did all the design, from discovery to final UI and design system contributions"
team: "Product manager and engineers"
scope: "More than 15 initiatives over two years: search, bet details, market sorts, parked bets, promotions, racing features, complex multiples, tax handling and jurisdictions"
outcome: "A tool built around what each role needs first, with IDs that link straight to related tools, so people stop copying them from one platform to another."
next: "live-ops"
---

## The problem

The old interface showed everything at the same level, in a table that kept growing sideways. People used it alongside several other tools, every day, often under time pressure.

<p class="note">The old results page and bet details page: a lot of empty space on screen, and important information that was hard to find and organise.</p>

<div class="gallery" markdown="1">
<figure markdown="1">![The old results page](images/bet-management-ui/01.png)</figure>
<figure markdown="1">![The old bet details page](images/bet-management-ui/02.png)</figure>
</div>

## Research

I planned and ran contextual interviews with people from different teams. I prepared the interview guide, a simple note-taking system (pains, loves, tasks, questions, ideas) and what to observe: which apps they open and in which order, their workarounds, physical notes and frustrations.

What I learned:

- People need the most important information first, and fast, but what is "most important" changes by role;
- Multiple bets should be readable on one screen, not spread across empty columns;
- **People were jumping between platforms just to copy an ID**;
- Search results are often exported and shared with other teams.

I turned these findings into a journey map and a new information architecture.

## Workshops: making search 10x better

Search is where every task starts, so after the first release I went back to users to improve it. I designed and ran **two remote workshops in FigJam** with users from different teams. Each one followed the same five timed exercises:

<div class="cols" markdown="1">
<div markdown="1">
**1. Your favourite search** (5 min)
Share a search you do often, with screenshots if you like.

**2. Current workflow** (10 min)
Why do you use bet search? Map a real, recurring search step by step.

**3. Filter ranking** (10 min)
Drag filters into “use often”, “never use” and your top 3.
</div>
<div markdown="1">
**4. Friction wall** (10 min)
Up to 3 things that frustrate you or slow your search down.

**5. I wish…** (10 min)
Filters you wish you had. What one thing would make your search 10x better?
</div>
</div>

Short, timed exercises kept the sessions focused and gave everyone the same chance to contribute, from the most experienced users to the newest ones.

**Analysis.** I used FigJam's AI to make a first summary of all the sticky notes into themes, then reviewed and regrouped them myself. I sorted every idea into three groups: **searches to benchmark**, **feature ideas**, and **“cool, but too complex”**, so the team could see what was worth doing now and what to park. I also benchmarked other search tools against what users asked for.

**What came out of it:**

- **Saved searches and templates by role**: people repeat the same searches every day and wanted them ready to go;
- **Selecting more than one place in the hierarchy** at a time, and excluding some sports;
- **Faster loading** in markets and accounts with a very high number of bets;
- **Searching by more types of ID**, so people can start from whatever reference they have.

These insights fed the search roadmap, next to work like searching by several IDs at once, clear validation for each ID type and smarter date rules.

<div class="gallery" markdown="1">
<figure markdown="1">![The workshop board](images/bet-management-ui/03.png)</figure>
<figure markdown="1">![The workshop analysis](images/bet-management-ui/04.png)</figure>
</div>

## Decisions

### 1. A table people can shape themselves, within limits

People can show, hide, resize and reorder columns, and the settings are saved for each user. A few columns can stay fixed while scrolling sideways, and actions are never customisable. "Jump to column" helps in wide tables.

One fixed layout for everyone didn't work, because each role needs something different. I also added two views of the table: one for quick analysis and one for deep dives.

<div class="gallery" markdown="1">
<figure markdown="1">![The table in quick-analysis view](images/bet-management-ui/05.png)</figure>
<figure markdown="1">![The table in deep-dive view](images/bet-management-ui/06.png)</figure>
</div>

### 2. Group related data in one cell

The main information on top and the related detail underneath, only where one clearly matters more. Fewer columns, without hiding anything.

### 3. Legs together, not spread out

Instead of forcing the parts of a multiple bet into columns made for single bets, the legs are shown together and are easy to compare. This is for a specific view where users' flows need it.

<figure markdown="1">![The legs of a multiple bet shown together](images/bet-management-ui/07.png)</figure>

### 4. Summary first on the detail page

A fixed card holds the critical information, and everything else sits in themed tabs below. The summary stays visible as the page grows.

### 5. Links between tools

IDs in the table and the detail view link straight to the related tool. This closes the copy-and-paste loop we saw in the research.

<p class="note">Anytime a level of our catalogue hierarchy is shown, a card gives summary information, links and actions in context. The card changes depending on the information we have and where it appears:</p>

<div class="gallery" markdown="1">
<figure markdown="1">![The hierarchy card, compact](images/bet-management-ui/08.png)</figure>
<figure markdown="1">![The hierarchy card, expanded](images/bet-management-ui/09.png)</figure>
</div>

### 6. Search that prevents mistakes

Inline validation for each type of ID, date rules that make sense ("from" before "to"), a clear warning when results go over the limit, and export.

<figure markdown="1">![Search validation states](images/bet-management-ui/10.png)</figure>

## Design system and impact across tools

New patterns, such as linked cells, grouped cells and error and empty states, went back into our design system so other tools can use them too.

The search was also added to the components library and is used in other tools, with their own filters and context, but the same UI and behaviour.

Another tool I designed, an advanced version of our audit for large data sets, shows more information but has fewer parameters to analyse. The search, the table customisation and the organisation of the UI stay aligned, even though it brings new features and components:

<div class="gallery" markdown="1">
<figure markdown="1">![The audit tool search](images/bet-management-ui/11.png)</figure>
<figure markdown="1">![The audit tool results](images/bet-management-ui/12.png)</figure>
</div>

## Final thoughts

I was able to learn to:

- **Watch people work**: the most important insight, the ID copying, only appeared because I observed real work;
- **Give flexibility with limits**: customisation helps expert users, but some things must stay consistent;
- **Think beyond one tool**: the biggest wins came from connecting tools, not from polishing one screen;
- **Use AI as a first pass, not the final answer**: it sped up the workshop analysis, but the grouping and priorities were my call.

What I would do better:

- Measure search time before and after, to show the impact in numbers.
- Explore role-based default layouts, so new users start with a useful setup.
