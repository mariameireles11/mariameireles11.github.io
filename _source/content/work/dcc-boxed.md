---
title: "DCC Boxed"
order: 6
icon: "🔋"
tags: "Energy · Learning tool · Still live"
card_meta: "Critical Software · Energy"
card_title: "Energy learning tool"
card_line: "A learning tool for the UK smart-meter network, still offered today."
cover: "images/dcc-boxed/cover.png"
meta: "Critical Software · 2020–2021 · Energy"
headline: "Teaching smart-meter communication"
subtitle: "An educational tool that mimics part of a smart-meter technology end-to-end system."
context: "A learning tool that mimics the end-to-end communication of a national smart-meter network"
role: "UX/UI Designer, from user interviews to sitemap, prototypes and style guide"
team: "A business PO, a tech PO and a technical manager who had never worked on a project with a UI, plus developers"
timeline: "3 months"
outcome: "The first web interface for the system, and it's still offered by DCC today."
next: "research-hub"
---

I worked at Critical Software for almost two years. My last project was this tool, a system that allowed users of a smart meter grid to learn how communication works.

<p class="note">For confidentiality reasons, I can't share people's names or any information about how the system works behind the scenes.</p>

**The government of a country invested in a secure infrastructure built and maintained to implement smart meters in all of its territory.** A wireless network (with very high-security standards) connects smart meters to energy suppliers, network operators and other authorised service users.

What it does:

- Operate reliably for all consumers regardless of their energy supplier;
- Provide smart metering data to network operators to support the digitisation of the energy industry and the development of a smart grid;
- Allow authorised third parties to provide consumers with the information they have requested, such as how they can reduce their energy usage.

<div class="callout plain" markdown="1">
🔋 It's still live: [DCC Boxed on the Smart DCC website](https://www.smartdcc.co.uk/our-smart-network/network-products-services/dcc-boxed/)
</div>

<figure markdown="1">![The DCC Boxed web interface](images/dcc-boxed/01.png)</figure>

## The learning tool

**Main goal:** mimic the smart meter infrastructure's end-to-end system.

Learning how to use it with less effort: *users can turn on the system and start using it with a friendly web interface that hides the technical complexity of common operations.*

At the time, learning the system was full of bureaucratic and technical obstacles to getting started.

### Understanding the system

To be able to "box" the smart meter infrastructure, it was necessary first to understand it:

1. Onboarding meeting with tech and business specialists;
2. Training on the smart meter business;
3. Reading and studying some amazing but very technical books;
4. Finding a balance between a complex system and the current system infrastructure.

### Current system infrastructure

After getting to know the entire system and business, it was essential to understand how it works, so we could mimic the main and most important features.

Imagine you have several smart meters in your house; they are connected to the same network. This is controlled by a small device, a hub, responsible for communicating with the outside network.

This network is connected to a central place that manages all communications and is responsible for security, which users use to send requests and receive responses.

Security is key to such a major infrastructure with sensitive and critical data. Users need to have the "correct" keys to use the gateway.

<figure markdown="1">![Diagram of the smart meter infrastructure: meters, hub, network and gateway](images/dcc-boxed/02.png)</figure>

## Workflow

This was the *first attempt to create a web interface* that wasn't just a terminal interface or a basic GUI for the users. Adding to this challenge, *none of the technical managers or product owners had ever worked on a project with a user interface*, let alone user experience. And the major constraint: *no time*, we only had 3 months to deliver this product.

We started by sharing how each of us planned to work: the process, tasks and deliverables. We came up with a roadmap for the 3 months of work.

1. **Interviews with users.**
2. **Sitemap and wireframes**, iterated in meetings with the business and technical POs to define the main structure and features.
3. **Weekly meetings with the POs** to:
    1. Show prototypes or design solutions;
    2. Discuss prototypes from a business, tech and design perspective;
    3. Define changes and corrections to the designs;
    4. Discuss new features or pages;
    5. Define features or pages to solve and show the next week (from the UX perspective\*).
4. **Open chat and spontaneous meetings** for business, tech and design questions between me, the technical manager, the POs and developers.

<p class="note">*The tech PO aligned these features with backend developers and tech managers, and the business PO prepared new discussions for the next week and delivered the prototypes to the client.</p>

<figure markdown="1">![The project workflow](images/dcc-boxed/03.png)</figure>

## Process

### 1. Users

Interviews were done via Teams with some users. Luckily for us, some people inside our company were also users and had even more extensive training.

I tried to understand:

1. **Their learning process and training** (how they did it, pains and solutions);
2. **How they use the infrastructure, and their main tasks;**
3. **Their understanding of the infrastructure.**

One of the most significant constraints was that the client did not know who they would sell the web interface to. We focused on the large group of users who need a lot of technical knowledge (the longest learning curve) and use the tool for a limited number of actions, but very frequently:

*People who work for energy suppliers, network operators, and people who work with the smart devices physically.*

### 2. Sitemap and wireframes

With the results in mind, and after meeting with the POs and the technical manager, I started thinking about the sitemap and wireframes to visually organise the main parts of the infrastructure and the tasks performed.

<figure markdown="1">![The sitemap](images/dcc-boxed/04.png)</figure>

<div class="gallery" markdown="1">
<figure markdown="1">![Wireframe of the gateway and security pages](images/dcc-boxed/05.png)</figure>
<figure markdown="1">![Wireframe of the devices network pages](images/dcc-boxed/06.png)</figure>
</div>

<div class="callout" markdown="1">
<span class="callout-label">💡 Decision</span>

A sitemap that starts from the user and the gateway, **instead of** following the infrastructure from the meter, **because** that's how users think about their tasks.
</div>

The sitemap tried to **reproduce the communication logic of the infrastructure, but from our users' perspective**. Instead of going from the smart meter to the user, we start with the user and the gateway, then the security layer, and then the devices' network.

When you select a part of the infrastructure, the default sub-page is the one where users can perform the most common task.

<figure markdown="1">![The navigation structure](images/dcc-boxed/07.png)</figure>

### 3. Prototypes

After defining the sitemap and the main visual structure that could mimic the infrastructure, I developed a style guide based on the company's graphic identity.

Starting to prototype was vital to visualise how the tasks would be performed. Every week I delivered new iterations of these pages.

Some **business and tech challenges came up during the meetings that created design problems for me to solve through prototypes**, like:

- Technological limitations on the devices;
- Differences between tech and business copy;
- Different types of states related to devices;
- Balancing the visual hierarchy of the information shown on the physical devices' displays, the extra technical information this product needed, organised by users' needs;
- Different inputs for different requests.

<div class="cols" markdown="1">
<div markdown="1">
#### DUIS interface

**Send service requests**

<div class="callout" markdown="1">
<span class="callout-label">💡 Decision</span>

A wizard with 3 cards **instead of** one long form, **because** each service request needs different inputs.
</div>

The first card is a form with general information, the same for all service requests, that asks which service request the user wants to submit. The second card is a form for that specific request, and the last card is the response.

**Search for logs**

A single card with a search and the last 10 log entries. Users used to search by pressing "Ctrl-F" on a big, unorganised list of response logs. The search is based on what users usually look for, plus a date range.
</div>
<div markdown="1">
<figure markdown="1">![Send service requests](images/dcc-boxed/08.png)</figure>
<figure markdown="1">![Search for logs](images/dcc-boxed/09.png)</figure>
</div>
</div>

<div class="cols" markdown="1">
<div markdown="1">
#### SMKI

**Generate a security certificate**

A simplified form with the portal area and certificate (text or file) to submit the certificate.

**Search for a security certificate**

As with the logs search, the logic follows the most common "Ctrl-F" searches.
</div>
<div markdown="1">
<figure markdown="1">![SMKI security certificates](images/dcc-boxed/10.png)</figure>
</div>
</div>

<div class="cols" markdown="1">
<div markdown="1">
<figure markdown="1">![Managing the HAN](images/dcc-boxed/11.png)</figure>
</div>
<div markdown="1">
#### HANs

**Manage the HAN**

A HAN can have many different device types. They are usually grouped by Comms Hub, or you can have Hand Held Terminals. When iterating, we found it was important to see devices that are not grouped yet, and Comms Hubs that are not configured, so users can add new devices and Comms Hubs.

**Manage every device connected to the HAN**

Every device should have its own page. But there can be many device types, so we reduced them to 10 (devices and Comms Hubs).
</div>
</div>

<figure markdown="1">![A device page](images/dcc-boxed/12.png)</figure>

### 4. Feedback

Business and tech feedback came weekly, in a meeting with the POs and tech experts.

Since real users were not available, I used guerrilla testing to check each solution's usability before the meetings, and I set up a design crit with the other designer in the same division (and opened it to all the company's designers).

*Sometimes more than one solution was possible, so I used A/B tests for usability and 5-second tests for visual impact at any point in the process.*

Based on this feedback, the prototypes improved continuously.

<div class="cols three" markdown="1">
<div markdown="1">
**1. Guerrilla testing**

Grab a potential user on Teams (someone working on a related project, or a user within the company), take 10 to 15 minutes of their time, and give them tasks to perform. Update the solution if needed.
</div>
<div markdown="1">
**2. Design crit**

Present the week's challenge and the solution, explaining why and how it was chosen. Hear feedback and update the solution if needed.
</div>
<div markdown="1">
**3. PO and tech meetings**

Present the final solution and defend the decision, improving it with business and tech feedback.
</div>
</div>

<figure markdown="1">![The weekly feedback loop: guerrilla tests, design crit and PO meetings](images/dcc-boxed/13.png)</figure>

## Final thoughts

I was lucky to be involved in a project where I could improve my communication skills and bring Design to a group of people who had never worked with it.

I was able to learn to:

- **Find a balance between different specialised languages**: teach and learn words, expressions and processes;
- **Compromise on documentation**: the documentation I was given wasn't designer-friendly, so I learned to read it and taught how design deliverables work;
- **Let user research decide the best copy to use**: our way of solving differences between business and tech copy;
- **Correct language and graphics are a vital part of technical training**: sometimes standard UI patterns aren't the right solution;
- **To teach, let users experiment** instead of telling them what to do.

What I would do better:

- Know my users better with more user research, especially in the early stages.
- Be more involved with the dev team.
- Take more time to learn about training processes.
- Improve my design communication. It was a real challenge at the beginning of the project.
