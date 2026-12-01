# The Architecture Tax

*Why Your Technical Decisions Are Your Biggest Budget Line Item*

In the book: Chapter 4 of *Software Architecture Made Simple*, which also takes in Essay 2.

## The Whiteboard That Costs More Than Your Office

A team of senior engineers stands around a whiteboard. They are making decisions about service decomposition, database architecture, and deployment topology. In forty-five minutes, they will commit the organization to an infrastructure pattern that will cost between $200 per month and $65,000 per month to operate. Nobody in the room has a spreadsheet open. Nobody has consulted finance. Nobody has written a business case. Nobody has calculated the total cost of ownership over the system's expected lifespan.

This is ordinary. This is how the industry works.

If anyone in the organization proposed a $500,000 annual expenditure without a business case, a cost-benefit analysis, and executive sign-off, they would be shown the door. Yet architects make decisions of equivalent or greater magnitude in whiteboard sessions, design documents, and Slack threads with no financial analysis at all.

That gap between how organizations govern financial decisions and how they govern architectural decisions is the subject of this essay. It is the first essay in this collection, and it begins with a claim that should make every engineering leader uncomfortable:

**Architectural decisions are the largest unmanaged cost center in most software organizations. They are capital allocation decisions dressed in technical language.**

These decisions determine infrastructure spend, team size, operational overhead, time-to-market, and maintenance burden for years. A single whiteboard session can lock an organization into a cost trajectory that dwarfs the salary of every person in the room. And the industry treats these choices as purely technical, with no economic consequence.

The failure belongs to the profession, and the architects in that room did the job they were trained to do. The profession has no standard practice for connecting architectural choices to financial outcomes. No training. No tools. No reporting. No accountability.

Consider the numbers. They are round figures drawn from typical deployments, and they hold across a wide range of teams. A modular monolith runs on a single server and database for roughly $200 per month at the small-team scale. Add microservices infrastructure (API gateways, load balancers, service mesh, distributed logging) and the bill climbs to $750 to $1,000 per month for equivalent functionality. At enterprise scale, the gap widens further: a monolith costs around $15,000 per month; the same capability distributed across microservices runs $40,000 to $65,000 per month when you include platform teams and coordination overhead. That is a 3.75x to 6x cost premium, and it is only the infrastructure line. The full cost is far larger.

<!-- FIGURE: book Figure 4.1, the same capability priced twice -->

## The Hidden Economics of Architecture

Architecture decisions generate costs across several categories that organizations do not track, do not connect to their technical root causes, and do not manage as a portfolio. Infrastructure is the one cost category organizations can see. Everything beneath it is invisible.

<!-- FIGURE: book Figure 4.2, the iceberg with one category above the dashboard line -->

### Infrastructure Costs: The Visible Fraction

Even the visible costs are alarming. The Harness FinOps in Focus 2025 report projected $44.5 billion in wasted enterprise cloud spending for that year, which it put at 21% of enterprise cloud infrastructure spend. Count idle resources, misconfigurations, and resources with no clear owner, and the major industry surveys put the broader waste figure between 27% and 35% of total cloud spending.

The FinOps movement has emerged to address this waste, and it has made real progress. Organizations with mature FinOps practices report cutting costs by 25% to 30% while increasing actual usage.

FinOps works on the symptom. The cause sits upstream, where FinOps never reaches.

The symptom is waste in existing infrastructure. The cause is the architectural decisions that created that infrastructure in the first place. Right-sizing instances and negotiating reserved capacity is useful but marginal. The order-of-magnitude decisions happen upstream: when someone chooses microservices over a monolith, Kubernetes over a managed app service, or event sourcing over simple CRUD. Those upstream decisions determine the shape and scale of the cloud bill. FinOps teams then spend their careers trying to reduce costs within constraints that architecture set years earlier.

<!-- FIGURE: book Figure 4.3, FinOps reaches the bill and never the architecture -->

Think of it as the difference between tactical and strategic cost management. FinOps is tactical: make the best of what exists. Architecture economics is strategic: question whether it should exist at all.

And the disconnect runs deep. In the same Harness survey, 52% of engineering leaders cite the gap between FinOps teams and developers as the primary cause of waste. Only 33% of developers can see whether their workloads are over-provisioned or under-provisioned, and 55% say their purchasing commitments come down to guesswork. The people making the architectural decisions have no feedback loop connecting those decisions to their financial consequences.

### The Operational Ledger: Costs That Never Appear on Invoices

Infrastructure bills are the visible tip. Beneath the surface sit the operational costs that architecture decisions generate but that organizations rarely connect back to their architectural root cause.

**The per-service tax.** Every service added to an architecture requires its own CI/CD pipeline, monitoring dashboards, alerting rules, log aggregation configuration, health checks, scaling policies, secrets management, and network security rules. A modular monolith needs one of each. A thirty-service microservices architecture needs thirty of each. The team is running thirty systems, and each one demands attention, maintenance, and cognitive overhead from people who would prefer to be building features.

**The coordination tax.** As service count grows, coordination overhead grows faster than linearly. Cross-service changes require synchronized deployments. API versioning becomes a negotiation between teams. Integration testing becomes a combinatorial problem. Picture a team that tracks where its engineering hours go for one quarter and finds the split distributed teams find again and again: more than 40% on integration and coordination, about a fifth on environment and tooling issues, and less than a third on feature work. Let that number settle. Less than a third of engineering time spent on what engineers were hired to do.

**The maintenance multiplier.** Across decades of software engineering research, maintenance takes most of a system's lifetime cost, and most studies land between 60% and 90% of the total. Architecture decisions made in the first weeks or months set the maintenance cost trajectory for years. Architecture that makes modification difficult is a continuous tax on the organization's ability to respond to market changes. A complex distributed system costs more to build, and it costs more again every year to maintain, debug, and evolve. Industry analysts have long estimated that organizations spend well over half of their technology budgets keeping existing systems running.

### The Cognitive Load Tax

The most expensive cost that architecture generates is the one that never appears on any report: the cognitive load imposed on the humans who must understand, operate, and evolve the system.

Every over-engineered system reaches a moment when nobody can hold it in their head anymore. That includes the architect who designed it and the senior engineer who has been there since the beginning. From that point forward, every change is a partial change, made by someone who does not fully understand the implications. Bugs get introduced. Regressions slip through. The system develops mysterious behaviors that nobody can explain. I call this the cognitive load bankruptcy threshold, and once a team crosses it, the economics of the system change permanently.

The symptom has a familiar shape. A new hire needs three months before they can make a production change without hand-holding, and some of them leave before they reach that point. The company pays the recruiting cost, pays three months of reduced output, and then starts the clock over with a replacement. That is the architecture tax measured in recruiting costs, lost productivity, and institutional knowledge drain.

Cognitive load translates directly to financial consequences that can be estimated. Extended onboarding time: salary multiplied by months of reduced productivity. Attrition costs: recruiting spend plus lost institutional knowledge. Incident duration: mean time to recovery extended by system incomprehensibility. Change velocity reduction: features per quarter declining as system complexity grows. Each of these is a calculable line item that should appear in any honest cost-benefit analysis of architectural complexity. None of them do.

## The Evidence: Case Studies in Architecture Economics

The abstract argument gets concrete when you look at organizations that measured their architecture tax and then did something about it.

### Amazon Prime Video: One Service, 90% Cheaper

Amazon Prime Video's Video Quality Analysis team built a monitoring tool using a distributed architecture: AWS Step Functions orchestrating serverless components. The architecture was textbook cloud-native. It was also financially ruinous.

The system hit a hard scaling limit at around 5% of expected load. Two cost drivers dominated: Step Functions charging per state transition for every stream analyzed, and inter-component data transfer requiring frequent reads and writes to S3. The architecture ran into account limits long before it reached its design capacity.

The team moved all components into a single process running on EC2 and ECS. Data transfer moved from S3 round-trips to in-process memory. A lightweight orchestration layer replaced Step Functions. The result was an infrastructure cost reduction of more than 90% for that service, capacity to handle thousands of streams, and improved resilience from the simpler architecture.

Keep the scope straight, because this story gets retold badly. One team consolidated one monitoring service. Prime Video as a whole did not abandon microservices.

Sit with the number anyway. This is Amazon's own team. They have access to the world's deepest cloud expertise. If the people who built AWS cannot avoid the architecture tax, what chance does your team have?

The lesson goes past any verdict on serverless or distributed systems. The architectural choice carried a financial cost that nobody calculated before making the decision. A one-page business case comparing the distributed approach against a single-process alternative would have revealed the cost differential before a single line of code was written.

### 37signals: $2 Million per Year by Doing the Math

37signals, the company behind Basecamp and HEY, paid about $3.2 million per year on AWS in 2022. The industry narrative said the cloud was the only responsible choice. CTO David Heinemeier Hansson did something almost no engineering organization does: he ran the numbers, and then he moved the company onto owned hardware.

Cloud spending dropped from $3.2 million to about $1.3 million per year: almost $2 million in annual savings. The roughly $700,000 spent on Dell hardware was recouped during 2023. The remaining $1.3 million went almost entirely to S3 storage under a contract that had not yet expired. The company's plan for the end of that contract was 18 petabytes of Pure Storage across two data centers, at an upfront cost near one year of S3, which would cut the ongoing storage bill to a fraction of what it had been. By their own published estimate, the full exit saves well over $10 million across five years. The operations team stayed the same size.

37signals treated infrastructure as a financial decision. The cloud served them well in their early years, when workloads were unpredictable and scale was uncertain. Later their workload became stable and predictable, and the cloud premium no longer bought them anything they could not provide themselves. The architecture tax was the implicit assumption that cloud-default was the cheapest option. The savings came from questioning that assumption with arithmetic.

### Segment: The Human Cost of 140 Services

Segment grew past 140 microservices. Keeping that infrastructure running took most of the time of three full-time engineers, who spent their days firefighting the machine while the product waited.

After Segment merged those services back into a single deployable system, output rose. In the last full year under microservices, the team shipped 32 improvements to its shared libraries. In the year after consolidation, it shipped 46. The constant paging stopped, and one engineer could deploy in minutes what had once required coordinating across 140 services.

Three engineers at $150,000 to $200,000 fully loaded cost represent $450,000 to $600,000 per year in direct architecture tax. The larger cost was the opportunity cost: the features not built, the customers not served, the competitive advantage not gained. Essay 2 examines opportunity cost in detail.

### The Retreat in the Survey Data

The same pattern shows up beyond these three companies. The CNCF 2024 Cloud Native Survey found service mesh adoption falling from 50% in 2023 to 42% in 2024, with respondents citing operational overhead. Service mesh was the tooling that microservices at scale seemed to demand. Teams adopted it because the architecture appeared to require it, discovered that the operational cost outweighed the benefit, and walked it back.

And here is the detail that turns the knife. Many organizations running microservices still release all of their services together, in one coordinated deployment, the way a monolith ships. They are paying the full microservices premium: the infrastructure cost, the coordination overhead, the cognitive load. They are collecting almost none of the advertised benefit of independent deployment. They have built a distributed monolith, and many of them do not know it.

## Why Architecture Escapes Financial Scrutiny

If the architecture tax is so large and so measurable after the fact, why does it avoid the economic analysis that organizations apply to every other major expenditure? The answer lies in four interlocking failures.

### The Language Gap

Architects speak in technical abstractions: services, events, queues, containers, orchestrators. Finance speaks in dollars, margins, and return on investment. Neither group translates for the other. When an architect says "we need a message queue for eventual consistency," nobody in the room asks "what does that cost per year and what is the return on that investment?" The technical vocabulary insulates architectural decisions from financial scrutiny by making them appear to belong in a different category entirely.

The problem is framing, and framing can be fixed. The moment you reframe "should we use microservices?" as "should we spend 3.75x to 6x more on infrastructure, hire a platform team, and accept that less than a third of engineering time will go to feature work?" the conversation changes. That reframing almost never happens, because the two groups do not share a vocabulary.

<!-- FIGURE: book Figure 4.6, the same decision asked in the language of a budget review -->

### The Distributed Decision Problem

No single person approves the architecture the way a CFO approves a capital expenditure. Architectural decisions accumulate through hundreds of small choices: a library selection here, a service boundary there, a database choice in this sprint, a caching layer in the next. Each individual decision seems too small to warrant financial analysis. The aggregate is a multi-million-dollar commitment that nobody authorized as a whole.

Team A adds a service. Team B adds a message queue. Team C adds a cache layer. Each choice is defensible in isolation. Each passes architecture review. Each has a reasonable justification in its pull request. The cumulative effect is an architecture that costs several times what a simpler alternative would have cost, and nobody can point to the moment when the organization decided to spend that money.

Essay 5, The Tragedy of the Cloud Commons, picks this up. When costs are distributed and incremental, nobody feels the full weight of the spending.

### The Absence of Architecture Cost Accounting

Organizations have sophisticated systems for tracking procurement costs, personnel costs, and cloud infrastructure costs. They have no system for tracking the cost of architectural complexity. There is no line item for "coordination overhead created by service decomposition." There is no metric for "cognitive load imposed by architectural choices." There is no report that says "this quarter, we spent $340,000 in engineer-hours maintaining architecture that a simpler design would not have required."

Until architecture has a cost accounting system, it will remain invisible to the financial controls that govern every other category of organizational spending. You cannot manage what you do not measure. And right now, nobody is measuring this.

### The Prestige Problem

Complex architectures confer social status. The architect who designs a twelve-service event-driven system earns more conference talks, more respect from peers, and more impressive resume entries than the architect who ships a well-structured monolith. The incentives are misaligned in a way that is almost perfectly designed to produce expensive architectures.

The architect's personal incentives (career advancement, intellectual stimulation, peer recognition) pull against the organization's financial interest in the lowest total cost of ownership for delivered value. This misalignment explains why smart people consistently make expensive architectural choices. They know better. The system around them rewards complexity and is indifferent to cost. Essay 3, on the Principal-Agent Problem, examines this misalignment in detail.

## Toward an Architecture Tax Reduction Plan

The diagnosis is bleak. The prescription can be simple. If the architecture tax exists because nobody measures it, the fix starts with measurement. If it persists because nobody connects technical decisions to financial outcomes, the fix requires building that connection into how teams make decisions.

What follows is a starting point: enough to demonstrate that the problem is solvable and to give teams something they can apply on Monday morning.

### The Architecture Business Case

Every architectural decision above a defined complexity threshold should require a one-page business case. The document is simple: the proposed architecture, the simplest viable alternative, the cost difference between them across infrastructure, operations, and cognitive load, and the specific business justification for the additional complexity.

Treat the page as a thinking tool. If you cannot articulate why the complex option is worth 3.75x to 6x more than the simple option, you should not choose the complex option. The act of writing the business case will kill many bad decisions before they are made. That is the point.

### Total Cost of Architecture

Procurement has Total Cost of Ownership. Architecture needs Total Cost of Architecture (TCA). The concept includes five categories:

**Direct infrastructure costs:** compute, storage, networking, and the managed services that the architecture requires.

**Operational costs:** monitoring, deployment tooling, incident response, and the ongoing work of keeping the system alive.

**Coordination costs:** cross-team synchronization, API versioning, integration testing, and the meetings that distributed architectures generate.

**Cognitive costs:** onboarding time, incident mean-time-to-recovery extension, and change velocity reduction as the system exceeds what humans can hold in their heads.

**Opportunity costs:** the features not built, the markets not entered, the competitive advantages not gained because engineers were maintaining architecture instead of creating value.

Each component can be estimated. A rough estimate is far better than no estimate. A team that knows their architecture tax is "somewhere between $500,000 and $1.2 million per year" is in a radically better position than a team that has never asked the question. The toolkit at the back of this booklet has a one-page worksheet for running all five.

### The Simplicity-First Filters as Cost Controls

The three Simplicity-First filters, introduced in *Software Architecture Made Simple* in Chapters 3, 8, and 10, work as economic instruments when you view them through a financial lens.

**The 2 AM Test as operational cost predictor.** Architecture that fails the 2 AM Test (can a tired, stressed, unfamiliar engineer troubleshoot it at two in the morning?) will generate higher incident costs, longer recovery times, and greater on-call burden. These are calculable costs that can be estimated before the architecture is built. If you cannot debug it at 2 AM, you will pay for that complexity every time something goes wrong.

**The Half-Rule as capital discipline.** Build half of what you think you need. Treat the rest as a hypothesis. This is venture capital thinking applied to architecture: small bets, validated by evidence, before committing to scale. Every team has a complexity budget, and when they overbuild early, they spend that budget on imaginary problems. The Half-Rule protects the budget for problems you know are real.

**Primary Path First as investment prioritization.** Invest in the path that serves 95% of users. Put edge cases on a budget. This is portfolio management: the most resources go to the highest-value activity, ahead of speculative edge cases that may never materialize.

### Architecture Decision Records with Cost Annotations

Many teams already use Architecture Decision Records to capture what was decided and why. The addition is simple: a cost annotation. Estimated TCA of the chosen approach versus the simplest viable alternative. Over time, this creates an institutional record of architectural cost decisions that can be reviewed, learned from, and used to calibrate future estimates. It also creates accountability. When the next whiteboard session happens, there is a record of what the last one actually cost.

## The Environmental Architecture Tax

The architecture tax is also paid in carbon.

The research on energy is mixed, and it is worth stating plainly. A comparative study from Aalborg University, published in the Journal of Object Technology, found microservices using roughly 20% more CPU and 44% more energy than an equivalent monolith. A more controlled migration experiment by Berry and colleagues in 2024 found the answer depends on how the application is replicated, and in some configurations microservices came out ahead. The Aalborg result fits the common enterprise case, where over-provisioning is the default. The mechanism is easy to follow either way: every unnecessary network hop, every duplicated infrastructure component, every idle container burns energy twenty-four hours a day.

The organizations paying the highest architecture tax in dollars are the same organizations paying the highest architecture tax in carbon. The cloud waste that Harness measured in the tens of billions is wasted money, and it is also wasted electricity, generated to run servers that are doing no useful work.

This is the rare case where cost reduction and environmental responsibility point in the same direction. Simplifying architecture reduces infrastructure spending and energy consumption simultaneously. The business case and the sustainability case are the same case, measured in different currencies.

## What Comes Next

This essay has argued that architectural decisions represent the largest unmanaged cost center in most software organizations, that these costs span infrastructure, operations, coordination, cognition, and opportunity, and that the profession lacks the tools and practices to connect technical decisions to financial outcomes. The essays that follow explore specific economic blind spots in detail.

**Essay 2: Opportunity Cost Is the Cost Architects Never Count.** The architecture tax has a hidden twin: the cost of what you did not build. Every hour spent maintaining unnecessary complexity is an hour taken from features, from learning what users want, and from competitive advantage.

**Essay 3: The Principal-Agent Problem.** Architects make decisions that others pay for. Their incentives are misaligned with the organization's interest. This essay applies principal-agent theory to explain why smart people make expensive architectural choices.

**Essay 4: Technical Debt Has an Interest Rate.** The industry uses "technical debt" loosely. This essay takes the metaphor seriously: what is the interest rate? When do minimum payments stop covering the accrual? What does a debt ceiling look like in architectural terms?

**Essay 5: The Tragedy of the Cloud Commons.** When infrastructure costs are pooled, nobody feels the weight of their individual spending. Teams over-provision because the cost is absorbed elsewhere. This essay applies commons economics to explain why cloud bills spiral.

**Essay 6: The Sunk Cost Architecture.** Organizations cannot abandon failing architectural investments because of what they have already spent. The sunk cost fallacy explains why migrations stall, rewrites never complete, and teams keep investing in systems that everyone acknowledges have failed.

**Essay 7: The Governance Trap.** Review boards were built to stop this spending, and the same incentives operate inside them. This essay explains why, and what a redesigned board looks like.

### Calculate Your Own Architecture Tax

Here is a challenge to close on. Take your current monthly infrastructure bill. Estimate the percentage that would disappear with a simpler architecture. Add the engineering hours spent on coordination and maintenance that a simpler architecture would eliminate, valued at a loaded hourly rate. Multiply by twelve months. That number is your annual architecture tax.

If it is large enough to require CFO approval as a direct expenditure, then it is large enough to deserve the same scrutiny as any other expenditure of that magnitude.

The profession has operated without financial accountability for too long. These essays aim to change that.

### Passing This to Your VP?

Paste this into the email:

"This essay argues that our architecture choices are spending decisions nobody prices. It gives five cost categories and a one-page business case we could try on our next design review. The first two sections are enough to get the argument."
