# The Governance Trap

*How Architecture Review Boards Manufacture the Complexity They Were Built to Prevent*

In the book: Chapter 19 of *Software Architecture Made Simple*, which carries a shorter version of this argument.

The meeting starts at 10 a.m. on a Tuesday. Seven people sit around a table. The architect at the front of the room has spent three weeks building the proposal. Forty slides. Service diagrams with fifteen labeled boxes. A sequence diagram that took two days to draw. An event schema with six message types. A monitoring plan referencing four separate observability tools.

The problem being solved is this: a team needs to add a reporting module to an existing application. The data already lives in a single database. The users are internal. Peak load is forty concurrent sessions.

The board reviews the proposal for fifty minutes. Board members ask hard questions about schema versioning, circuit breaker configuration, and service discovery. They ask about retry budgets and idempotency. Nobody asks whether fifteen services are necessary. Nobody asks whether the reporting module could live inside the existing application. Nobody asks what the simplest version of this feature would look like and why it was rejected.

The proposal passes. The board moves on to its next agenda item, satisfied that it has done its job.

Three years from now, the team maintaining that reporting system will spend more time coordinating deployments across six services than they spend writing features. An on-call engineer will spend four hours debugging a production incident that turns out to be a misconfigured message queue retry limit.

The original architect will have moved to a new company by then.

Nobody will trace the incident back to the conference room where it was approved.

## The Board Was Built to Prevent This

Every organization that creates an Architecture Review Board has the same intention: experienced architects reviewing proposals before they get built, catching decisions that will cost the organization years of operational drag. The ARB is supposed to be the firewall between good intentions and expensive outcomes.

The ARB is failing at exactly that job. And the reason it fails has nothing to do with the quality of the people in the room.

The ARB fails because of its incentive structure. The mechanism itself, regardless of who occupies it, produces the opposite of what it was designed to produce. And the economic logic behind that failure is the same logic that explains why architects over-engineer in the first place.

## A Second Principal-Agent Problem

The principal-agent problem, documented by Michael Jensen and William Meckling in their [1976 foundational paper on the Theory of the Firm](https://papers.ssrn.com/sol3/Papers.cfm?abstract_id=94043), describes the gap between what a principal wants and what an agent is rewarded for delivering. When those two things point in different directions, the agent's behavior follows the incentive and leaves the intention behind.

In the context of software architecture, the original principal-agent problem works like this: the organization (principal) wants simple, maintainable systems. The architect (agent) is rewarded for the sophistication of their proposals, the breadth of their technical vocabulary, and the impressiveness of their conference talk subjects. The incentive and the outcome point in opposite directions, so architects build for careers ahead of operations.

The ARB is the mechanism that was supposed to close that gap. Experienced reviewers would catch proposals that build for career value ahead of operational value. The organization would get what it actually needed.

The problem is that ARB members are also agents. They have their own principals, their own incentive structures, and their own career calculations. And those calculations, when you trace them honestly, produce a board that rewards the same behavior the architect was already rewarded for producing.

The nested structure looks like this. The organization (with the principal at the top) wants simple systems. The ARB (agent of the organization, and principal to the architect) is supposed to enforce that want. The architect (agent of the ARB) submits proposals designed to survive review. At every layer of this structure, the signal that travels most clearly is: sophistication is the currency of legitimacy. The board cannot prove its value by approving a straightforward solution. The architect cannot prove their competence by proposing one.

[Michael Spence's 1973 paper on job market signaling](https://scispace.com/pdf/job-market-signaling-2iwadeguzk.pdf) explains why this arms race persists even when both sides can see it. Costly signals are valuable precisely because they are costly. A proposal with fifteen service diagrams, detailed failure mode analysis, and a comprehensive operational runbook took weeks to produce. That cost is the signal. A Razor Pages application with a single database cannot produce the same volume of documentation. The simpler solution appears less considered, though it is no less correct.

[Fritzsch and colleagues documented this empirically in their 2021 ICSE study of Resume-Driven Development](https://dl.acm.org/doi/abs/10.1109/ICSE-SEIS52602.2021.00011), surveying 591 software professionals. Architects select technologies for career positioning. The ARB is the audience for that positioning. The board exists to catch the behavior, but the board members are performing the same behavior one level up.

## Three Ways the ARB Makes Things Worse

These are structural outcomes of the incentive design, and they show up on well-run boards too.

### The sophistication heuristic

Board members cannot evaluate every proposal from first principles. They manage cognitive load by using patterns as proxies. A proposal with detailed service decomposition, explicit failure modes, and a monitoring plan signals that the architect thought carefully about the problem.

A proposal with one application and a database signals that the architect did not try hard enough.

This heuristic is understandable and completely backward. The hardest architectural decision in any system is the decision to keep things simple. Simplicity requires confidence and a willingness to be questioned. Complexity provides cover. A board member who sees a complex proposal has twenty things to ask about. A board member who sees a simple proposal has to argue for its rejection on first principles, which is a much harder intellectual position to defend in a room full of peers.

The board cannot prove its worth by approving a straightforward solution. It can only prove its worth by interrogating a distributed system. So the incentive selects for complexity before a single vote is cast.

### The rejection cost asymmetry

Approving a complex proposal that fails later costs the board nothing directly. The failure lands on implementation teams. The post-mortem blames the technology choice, the migration plan and the team capacity. The ARB's approval is buried in a slide deck nobody reads during the incident.

Rejecting a proposal that would have succeeded creates immediate, visible cost. The project is delayed. The architect is frustrated. The business partner who needed the feature is told to wait three more months while the architect revises. The board is blamed for obstruction.

[Daniel Kahneman and Amos Tversky's work on loss aversion](http://www.dklevine.com/archive/refs47656.pdf) shows that losses feel roughly twice as significant as equivalent gains. Applied to an ARB member's decision calculus: the loss from a bad rejection is immediate and attributed. The loss from a bad approval is delayed and diffuse. Rational board members facing this asymmetry approve more than they should. They ask harder questions than they need to and still vote yes.

The approval is the rational response to an asymmetric cost structure, and rigor has nothing to do with it.

### Homogeneous reviewer bias

ARBs are built from the most senior architects that an organization has. Senior architects reached seniority by mastering the patterns that were valued when they were mid-career. In most organizations built in the last fifteen years, that means distributed systems, event-driven architectures, and service decomposition at scale. The board has a stake in complexity. Its members were promoted for mastering it.

When a simple proposal arrives for review, board members experience a kind of professional dissonance. They have spent careers learning patterns that the proposal does not use. The patterns it does use are the ones they mastered a decade ago and left behind. Validating the simple solution means accepting that the patterns they moved past are still the right answer for many problems.

Asking a distributed systems architect to approve a monolith is asking them to validate a career path they did not choose. Most boards will not make that argument out loud. They will find technical objections instead. The result looks like a rigorous review, and underneath it is an understandable defense of a career's worth of learning.

## The Gap in the Review

The proposals that reach an ARB are the decisions that architects chose to submit, which makes them an unrepresentative sample. And architects, operating under the sophistication heuristic, pre-filter for proposals that will receive board engagement.

What the ARB never sees: the decision to add a message queue where a database table would do. The decision to split a service that did not require splitting. The decision to adopt a new observability tool when the existing one was adequate. The decision to build a custom configuration service when environment variables would have worked.

These are the decisions that accumulate into what the first essay in this collection called the Architecture Tax: the recurring cost that organizations pay every year for complexity that was chosen when it was never required. The ARB reviews individual proposals and misses the portfolio. Each proposal looks defensible in isolation. The combined effect looks like an accident.

The board's scope is structurally limited to proposals sophisticated enough to merit formal review. The decisions that most need governance are the ones made in backlogs and team discussions, well before any presentation reaches a conference room.

## Who Gets to Sit on the Board

ARB membership is typically a career honor with no defined accountability attached. Board members are rewarded for the quality of their scrutiny, and the quality of the systems that result goes unmeasured.

There is no feedback loop connecting a board member's approval record to the operational health of the systems they approved. The board member who asked hard questions about eventual consistency in a proposal five years ago has no connection, in any formal sense, to the three-hour incident that the system caused last quarter. The questions looked rigorous. The outcome was not their problem.

The third essay in this collection argued that architects who design systems should be on-call for the systems they design, because skin in the game changes the cost function. The same logic applies to governance. If ARB members were accountable for the operational cost of the systems they approved, they would review for operational cost. The board member who approved a fourteen-service architecture would feel that decision when the on-call rotation calls at 2 a.m.

The standard ARB model does not include that accountability. So the board pursues legible rigor ahead of operational outcome.

## The Redesigned ARB

Governance should stay. Architectural oversight exists for good reasons: catch decisions that will hurt the organization, prevent local choices made at the expense of the whole, and give teams a body of expertise they can consult before committing to expensive choices.

The goal is to redesign the incentive structure so that simplicity becomes the path of least resistance for both proposers and reviewers. The board should produce good outcomes because the mechanism rewards good outcomes, with no reliance on individual board members being unusually disciplined.

### Require the simplest alternative in every submission

Every proposal submitted to an ARB must include a documented simplest alternative: the minimum system that would meet the stated requirements. The board evaluates both. The complex proposal must demonstrate, in writing, that the additional cost and complexity are justified by specific requirements that the simple alternative cannot meet.

This shifts the burden of proof. The current default is that complexity is approved if no reviewer actively contests it. The new default is that complexity must justify itself against a simpler baseline. The architect who wants to build fourteen services has to argue, in front of the board, why the one-service alternative would fail. That is a much harder argument than simply presenting the complex system as the obvious choice. Many architects, forced to make that argument in writing before the meeting, will simplify their proposals before they submit.

### Add a Total Cost of Architecture calculation to every proposal

The first essay in this collection introduced the Total Cost of Architecture: the infrastructure, operations, coordination, cognitive load, and opportunity cost that a system consumes over its lifetime. Board members cannot vote to approve without acknowledging the TCA. The cost must be on the slide, where nobody can skip it.

When the board sees that a fourteen-service architecture costs the organization an estimated $180,000 per year in operational overhead plus six months of additional onboarding time for every new engineer, the question changes from "is this technically correct?" to "is this worth what it costs?" Many proposals will fail that question. That is the intended outcome.

### Apply the 2 AM Test as a formal board standard

The Simplicity-First 2 AM Test asks one question: could an on-call engineer debug this system at 2 a.m. without the help of the architect who built it? If the answer is no, the system is operationally fragile regardless of its technical sophistication.

The board should ask this question out loud, on the record, for every proposal. The architect must answer it. A board that cannot get an honest yes to the 2 AM Test should not approve the proposal. This converts an abstract principle into a repeatable, enforceable standard that does not depend on any individual board member's judgment.

### Build an outcome accountability loop

Board members who approve proposals should be assigned to a twelve-month operational review. The review examines incident frequency, time-to-debug for real incidents, engineer onboarding time, and operational cost compared to the TCA estimate in the original proposal. Board members who consistently approve systems with high incident rates and slow resolution times receive that data. Board members who approve systems that operate well receive recognition for it.

Treat this as a feedback loop that does not currently exist, with nothing punitive in it. When board members can see the connection between their approval record and operational outcomes, their review criteria will shift. The questions they ask will change. The sophistication heuristic will compete with operational evidence. That competition is the point.

### Apply the Half-Rule to proposals

The Half-Rule, one of the three Simplicity-First filters, asks whether you can build half of what you think you need and still deliver real value. Applied at the ARB level: if a reviewer can identify a version of the proposal that delivers the core value at half the complexity, the proposal returns to the architect with a requirement to justify the second half. What specific business need makes the additional complexity necessary? If no answer exists in concrete business terms, the scope reduces.

This mechanism asks the board for one structural question, and nobody has to become a simplicity advocate. The justification burden falls on the architect, where it belongs.

## What to Do Before the Mechanism Changes

The incentive structures described in this essay are real, and they will not change because one essay named them. If you present to an ARB today, you are operating inside a system that currently rewards the behavior that produces bad outcomes.

Bring the simple alternative yourself, before the board asks for it. Present it first. Show that you considered it seriously and explain, in business terms, why it falls short. This pre-empts the sophistication heuristic by demonstrating rigor toward simplicity. The board cannot penalize you for showing that you thought carefully about the simplest path and chose a more complex one because the requirements demanded it.

Quantify the complexity cost in your proposal. Put the TCA estimate on a slide. Show the operational overhead, the monitoring requirements and the onboarding time. When a board member has to acknowledge $200,000 per year in operational costs to approve your proposal, they are on record with that number. That changes how they vote and how they will review similar proposals in the future.

Ask the 2 AM Test in the room. Out loud. Ask it of your own proposal before the board asks it of you: "Could an on-call engineer debug this system at 2 a.m. without my help?" Answer honestly. If the answer is no, say what would have to change for the answer to be yes and whether those changes are part of the proposal.

If you run an ARB or have the authority to change how it operates, the three most impactful changes require no board composition changes and no policy overhaul. Require the simplest alternative documentation on every submission. Add TCA calculations to the approval checklist. Schedule twelve-month outcome reviews for every proposal that passes.

All of these changes alter what the board is rewarded for, and none of them asks the board to hold different opinions. That distinction matters.

## The Principal-Agent Problem Does Not Stop Here

The third essay in this collection argued that the principal-agent problem explains why smart architects build expensive systems: the incentive structure rewards complexity and penalizes simplicity, so architects build for careers ahead of operations.

The ARB was supposed to be the answer to that argument. Experienced governance, above the level of the individual architect, reviews decisions before they become permanent.

The ARB turns out to be another instance of the same problem, one level up. The board members are also agents. They face the same signaling pressures, the same asymmetric cost structure, and the same absence of accountability for long-term outcomes.

The Complexity Trap runs on rational actors responding to misaligned incentives. It needs no villains. The architect who presents a complex system is rational. The board member who approves it is rational. The organization that charters the board and trusts it to solve a problem the board was never equipped to solve is operating on a structural misunderstanding.

Fix the mechanism. The right people are already in the room.

### Passing This to Your VP?

Paste this into the email:

> This essay argues that our review board approves complexity because of how it is rewarded, and that the people on it are doing a rational job. It proposes three changes that need no new members: a simplest-alternative page, a cost estimate on every proposal, and a twelve-month outcome review. The last section before the close lists them.
