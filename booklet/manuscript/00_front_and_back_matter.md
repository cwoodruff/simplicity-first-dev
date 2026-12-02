<!-- PDF page 1 -->

◆ S I M P L I C I T Y - F I R S T S E R I E S

S E V E N E S S A Y S O N T H E

Economics of Software Architecture

Kill the Bloat.

Chris Woodruff simplicity-first.dev

<!-- PDF page 2 -->

◆

Economics of Software Architecture

<!-- PDF page 3 -->

S I M P L I C I T Y - F I R S T S E R I E S

Economics of Software Architecture

Seven Essays on Why Your Technical Decisions Are Your Biggest Budget Line Item

Chris Woodruff

simplicity-first.dev

<!-- PDF page 4 -->

Economics of Software Architecture: Seven Essays on Why Your Technical Decisions Are Your Biggest Budget Line Item

Copyright © 2026 Christopher Woodruff. All rights reserved.

Published by Woody Technology Studio LLC under the Simplicity-First Series.

This collection assembles the six essays of the Economics of Software Architecture series, originally published at simplicity-first.dev and simplicityfirstphilosophy.substack.com between February and March 2026, together with the companion essay The Governance Trap.

No portion of this book may be reproduced, distributed, or transmitted in any form without prior written permission, except for brief quotations used in critical reviews and other noncommercial uses permitted by copyright law.

First edition. Set in Bebas Neue, Source Sans 3, and JetBrains Mono.

simplicity-first.dev Kill the Bloat.

<!-- PDF page 5 -->

C O N T E N T S

In This Book

The Economics of Software Architecture P A R T O N E 01 The Architecture Tax Why Your Technical Decisions Are Your Biggest Budget Line Item 02 Opportunity Cost Is the Cost Architects Never Count The Invisible Cost of Building the Wrong Thing 03 The Principal-Agent Problem Why Architects Optimize for Their Careers, Not Your Codebase 04 Technical Debt Has an Interest Rate Taking the Metaphor Seriously with Real Math 05 The Tragedy of the Cloud Commons Why Teams Over-Provision When Somebody Else Pays the Bill 06 The Sunk Cost Architecture Why Teams Can't Stop Investing in What Isn't Working The Governance Trap P A R T T W O 07 The Governance Trap How Architecture Review Boards Manufacture the Complexity They Were Built to Prevent

<!-- PDF page 6 -->

F O R E W O R D

Capital Allocation in a Whiteboard

A team of senior engineers stands around a whiteboard. In forty-five minutes, they will commit the organization to an infrastructure pattern that will cost between two hundred dollars and sixty-five thousand dollars per month to operate.

Nobody in the room has a spreadsheet open. Nobody has consulted finance. Nobody has written a business case. Nobody has calculated the total cost of ownership over the system's expected lifespan.

If anyone in the same organization proposed a five hundred thousand dollar annual expenditure without a business case, a cost-benefit analysis, and executive sign-off, they would be shown the door. Yet architects make decisions of equivalent or greater magnitude in whiteboard sessions, design documents, and Slack threads with no financial analysis at all.

That gap is the subject of this book.

The seven essays collected here apply economic reasoning to the practice of software architecture. The first six form a sequence that builds a single cumulative argument. The **Architecture Tax** establishes the cost. **Opportunity Cost** measures what gets lost. **The Principal-Agent Problem** explains why the wrong decisions get made. **Technical Debt** shows how the consequences compound. **The Cloud Commons** reveals why collective over-

<!-- PDF page 7 -->

consumption persists. **The Sunk Cost Architecture** answers the question every preceding essay leaves open: if everyone can see the bill, why can nobody stop the spending?

The seventh essay, **The Governance Trap**, extends the argument one layer up. Architecture Review Boards were built to prevent the very complexity they now manufacture. The same misaligned incentives that operate at the keyboard operate in the boardroom. Naming that pattern is the work of the closing essay.

Each essay stands on its own. Each gains depth from the others. Read them in order for the cumulative argument. Read them out of order for the lens you need on Monday morning. Hand them to your CFO when the cloud bill arrives.

The profession has operated without financial accountability for too long. These essays aim to change that.

Chris Woodruff

Wyoming, Michigan · June 2026

<!-- PDF page 8 -->

P A R T O N E

The Economics of Software Architecture

Six essays. One argument. Architectural decisions are capital allocation decisions dressed in technical language. Until the profession treats them that way, the bill keeps growing and nobody feels responsible.

<!-- PDF page 96 -->

P A R T T W O

The Governance Trap

Architecture Review Boards were built to prevent the very complexity they now manufacture. The seventh essay extends the series argument from economics into governance, where the same misaligned incentives operate one layer up.

<!-- PDF page 108 -->

A B O U T T H E A U T H O R

Chris Woodruff

Chris “Woody” Woodruff has been building software since before the first dot-com boom, with a career spanning enterprise web development, cloud architecture, software analytics, and developer relations. He is a Microsoft MVP in .NET and Web Development, founder of Simplicity- First and Woody Technology Studio LLC, and the author of **Software Architecture Made Simple**, forthcoming in the Simplicity-First Series.

As an Architect, he applies deep technical experience to complex challenges, with particular focus on API design, scalable architectures, and the economics of engineering decisions. He has led engineering teams at Rocket Homes, built event-driven integration platforms, and served as a Developer Advocate at JetBrains. Through his consulting practice he has worked with Microsoft, MLB Advanced Media, and a wide range of teams trying to escape the Complexity Trap.

Woody co-hosts **The Breakpoint Show** podcast, speaks at international conferences on software architecture and API design, and writes regularly at simplicity-first.dev and woodruff.dev.

C O N N E C T

simplicity-first.dev mastodon.social/@cwoodruff

woodruff.dev linkedin.com/in/chriswoodruff

bsky.app/profile/woodruff.dev

<!-- PDF page 109 -->

A B O U T S I M P L I C I T Y - F I R S T

Kill the Bloat.

Simplicity-First is a movement for developers, architects, and engineering leaders who believe software should be clear, maintainable, and built for humans, not for résumés. The Simplicity-First philosophy advocates for clear and efficient solutions that eliminate unnecessary complexity, using practical design and sharp engineering practices to equip teams to prioritize simplicity in their projects.

The work rests on three filters for evaluating every architectural decision:

01 02 03 The 2 AM Test The Half-Rule Primary Path First

Could a developer Are we building only what we Are we designing for the 95% understand, troubleshoot, know we need? Build half of case or getting distracted by and resolve a production what you think you need. edge cases? Make the 80% issue in this system at 2 AM, Treat the rest as a hypothesis path boring, resilient, and fast under stress, with limited to be tested. to understand. support?

Next Steps

If this book sharpened your view of where the architecture tax shows up in your organization, three concrete next steps are available.

<!-- PDF page 110 -->

◆ Take the Architecture Assessment. A short diagnostic that maps your current architecture against the three filters and the five categories of architecture tax. simplicity-first.dev/ArchAssessment

◆ Read the manifesto. The Simplicity-First Manifesto puts the principles behind these essays in their fullest form. simplicity-first.dev/manifesto

◆ Get notified when the book ships. Software Architecture Made Simple, the full-length book that grew out of these essays, ships in 2026. One email, no fluff.

**We refuse architectures that require heroics. We don’t ship features we cannot support in production. We consider debuggability and operability first-class requirements. We keep it simple, keep it clean, and don’t let the bloat win.**

<!-- PDF page 111 -->

◆

S I M P L I C I T Y - F I R S T S E R I E S s i m p l i c i t y - f i r s t . d e v

Kill the Bloat.
