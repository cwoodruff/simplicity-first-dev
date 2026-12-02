# The Architecture Tax

*Why Your Technical Decisions Are Your Biggest Budget Line Item*

In the book: Chapter 4 of *Software Architecture Made Simple*, which also takes in Essay 2.

## The Whiteboard That Costs More Than Your Office

A team of senior engineers are gathered round a whiteboard making decisions on service decomposition, database design and deployment topology. In 45 minutes they will have committed the organization to an infrastructure pattern which will cost between $200 and $65k per month to run. No one in the room has a spreadsheet open. No one has spoken to finance. No one has put together a business case. No one has done a total cost of ownership calculation over the life of the system.

This is the norm. This is how the industry works.

If someone in the organization was going to put forward a $500k annual spend without a business case, a cost/benefit analysis and executive sign-off they'd be out the door. Architects, meanwhile, are making decisions of a very similar scale in whiteboard sessions, in design documents and in Slack threads with absolutely no financial analysis whatsoever.

That gap between how organizations govern their financial decisions and how they govern their architectural decisions is the subject of this essay. It's the first essay in the collection and it starts with a claim which should make every engineering leader feel quite uncomfortable:

**Architectural decisions are the largest unmanaged cost center in most software organizations. They are capital allocation decisions dressed in technical language.**

These decisions have a massive impact on infrastructure spend, team size, operational overhead, time to market and the maintenance burden for years to come. A single whiteboard session can lock an organization into a spend trajectory that is many times the salary of every single person in the room. And the industry treats those decisions as being purely technical with no economic consequence whatsoever.

The failure is down to the profession. The architects in that room did exactly what they were trained to do. There is no professional standard for linking architectural decisions to financial outcomes. There's no training in it. There's no toolset. There's no reporting. There's no accountability.

Look at the numbers. They're round figures drawn from typical deployments. A modular monolith on a single server and single database is running at circa $200/month at the small team level. Throw in the microservices infrastructure (API gateway, load balancer, service mesh, distributed logging, etc.), and you're looking at $750-$1,000/month for the same level of functionality. At the enterprise level, the divergence is even greater. The monolith is at circa $15k/month. The same functionality distributed as microservices is $40k-$65k/month when you include the platform teams and the cost of coordination. That's a 3.75x to 6x premium on the infrastructure alone, and the total cost is massively higher.

<!-- FIGURE: book Figure 4.1, the same capability priced twice -->

## The Hidden Economics of Architecture

Architecture decisions generate costs across a number of categories that the organization doesn't track, doesn't link back to the technical root causes and doesn't manage as a portfolio. Infrastructure is the only cost category that the organization can actually see. Everything below that is invisible.

<!-- FIGURE: book Figure 4.2, the iceberg with one category above the dashboard line -->

### Infrastructure Costs: The Visible Fraction

The visible cost is absolutely staggering. The Harness FinOps in Focus 2025 report projected $44.5bn of wasted enterprise cloud spend for that year (i.e. 21% of total enterprise cloud infrastructure spend). If you add in idle resources, misconfigurations and resources with no owner then the wider waste figure from the major industry surveys is between 27% and 35% of total cloud spend.

The FinOps movement has arisen to deal with this waste and has actually made some real headway. Organizations with mature FinOps programs have reported cost reductions of 25% to 30% while at the same time increasing actual usage.

FinOps is treating the symptom. The root cause is upstream of that, and FinOps simply doesn't get to it.

The symptom is waste in the infrastructure we've got. The root cause is the architectural decisions that were made when that infrastructure was originally created. Right-sizing instances and negotiating reserved capacity is all very well, but it's a marginal improvement. The order of magnitude decisions are made upstream: when you choose microservices over a monolith, Kubernetes over a managed app service, event sourcing over simple CRUD. Those upstream decisions define the shape and scale of your cloud bill. That's what FinOps then spends their entire careers trying to work within.

<!-- FIGURE: book Figure 4.3, FinOps reaches the bill and never the architecture -->

Think of it as the difference between tactical and strategic cost management. FinOps is tactical (it's about making the best of what you've got). Architecture economics is strategic (it's about asking whether it should exist at all).

The disconnect is absolutely fundamental. In the same Harness survey 52% of engineering leaders point to the gap between the FinOps team and the developers as the key driver of waste. Only 33% of developers can tell whether their workloads are over or under-provisioned and 55% say their purchase commitments are entirely guesswork. The people making the architectural decisions have no feedback loop at all to the financial impact of those decisions.

### The Operational Ledger: Costs That Never Appear on Invoices

The infrastructure bills are the obvious tip of the iceberg. Under the surface are the operational costs that are generated by the architecture decisions and which organizations simply don't link back to the architectural root cause.

**The per-service tax.** Every service you add to an architecture requires its own CI/CD pipeline, its own monitoring dashboards, its own alerting rules, its own log aggregation config, its own health checks, its own scaling policies, its own secrets management and its own network security rules. A modular monolith needs one of each. A 30 service microservices architecture needs 30 of each. You're running 30 systems. Each one of those systems requires attention, requires maintenance and consumes the cognitive overhead of the people who would much rather be building features.

**The coordination tax.** As the service count increases, the coordination overhead increases non-linearly. A change in one service invariably requires a change in others. API versioning becomes a constant negotiation between teams. Integration testing becomes a combinatorial nightmare. Think of a team that tracks where its engineering time goes for a quarter and finds the split distributed teams find again and again: over 40% on integration and coordination, about a fifth on environment and tooling issues and less than a third on actual feature work. Let that number sink in. Less than a third of engineering time is spent on the actual work that engineers are hired to do.

**The maintenance multiplier.** Over decades of software engineering research the maintenance cost has been shown to take up the vast majority of a system's lifetime cost and most studies fall in the 60% to 90% range. The architecture decisions made in the very first weeks and months of a project set the maintenance cost profile for the entire life of the system. Architecture that makes modification difficult is a constant drain on the organization's ability to respond to market changes. A complex distributed system is more expensive to build in the first instance and it is more expensive to maintain, to debug and to evolve every year after that. Industry analysts have for a long time estimated that organizations spend well over half of their technology budgets on simply keeping the existing systems going.

### The Cognitive Load Tax

The most expensive cost of architecture is the one that never shows up on any report at all: the cognitive load placed on the humans who have to understand, run and evolve the system.

Every over-engineered system hits a point where no-one can possibly hold it in their head any more. That includes the architect and the senior engineer who's been there from day one. From that point on, every change is a partial change, made by someone who doesn't actually understand what they're doing. Bugs get in. Regressions get through. The system starts to behave in all sorts of mysterious ways that no-one can explain. I call that the cognitive load bankruptcy threshold. Once you've crossed that line the economics of the system are fundamentally different.

The symptom is very much in the classic shape. A new hire takes three months before they can actually make a production change without hand holding and some of them simply walk away before they get to that point. The company pays the recruitment cost, pays three months of reduced output and then starts the clock all over again with a replacement. That's the architecture tax in terms of recruitment cost, lost productivity and the drain on institutional knowledge.

Cognitive load has a direct bearing on the financial bottom line and can be quantified. Longer onboarding time = salary x number of months of reduced productivity. Attrition costs = recruitment spend + lost institutional knowledge. Incident duration = MTTR increased by the degree of system incomprehensibility. Change velocity is reduced as the system becomes more complex (features per quarter go down as complexity goes up). All of these are tangible, calculable line items that should be part of any proper cost/benefit analysis of architectural complexity. They aren't.

## The Evidence: Case Studies in Architecture Economics

The abstract argument becomes very concrete if you look at the organizations that have actually measured their architecture tax and then done something about it.

### Amazon Prime Video: One Service, 90% Cheaper

Amazon Prime Video's Video Quality Analysis team built a monitoring tool using a distributed architecture (AWS Step Functions orchestrating a number of serverless components) which was absolutely textbook cloud native. It was also a complete financial disaster.

The system hit a very hard scaling limit at about 5% of the expected load. Two cost drivers were absolutely dominant: Step Functions charging you per state transition for every stream you analyzed and the inter-component data transfer which required a lot of read/write activity to S3. The team hit its account limits well before it reached the capacity of the architecture.

The whole lot of the components were moved into a single process running on EC2 and ECS. Data movement went from S3 round trips to in process memory. Step Functions were replaced with a very lightweight orchestration layer. The net effect was a 90%+ reduction in infrastructure cost for that service, the ability to handle thousands of streams and a more resilient architecture, thanks to the simpler design.

Keep the scope absolutely straight as this story is very commonly retold incorrectly. One team did consolidate one of the monitoring services. Prime Video as a whole did not walk away from microservices.

Just sit with that number. This is Amazon's own team. They have the world's deepest cloud expertise. If the people who built AWS can't get around the architecture tax, what on earth are you going to do?

The lesson is not about serverless or distributed systems at all. The architecture decision came with a cost that was simply not accounted for. A one page business case comparing the distributed approach to the single process alternative would have revealed the cost difference before a single line of code was written.

### 37signals: $2 Million per Year by Doing the Math

37signals (the company behind Basecamp and HEY) were paying around $3.2m per year to AWS in 2022. The prevailing view in the industry was that the cloud was the only sensible thing to do. CTO David Heinemeier Hansson did something that very few engineering organizations would do; he ran the numbers and then he moved the whole company to owned hardware.

Cloud spend fell from $3.2m to around $1.3m per year (almost $2m in annual savings). The $700k spent on Dell hardware was fully recouped in 2023. The remainder of the $1.3m went almost entirely to S3 storage under a contract which hadn't yet expired. Their plan for the end of that contract was 18 petabytes of Pure Storage across two data centers at an up front cost of approximately one year of S3 which would bring the ongoing storage cost down to a very small fraction of what it had been. By their own published estimate the total exit savings would be well over $10m over five years. Ops team size remained unchanged.

37signals treated infrastructure as a financial decision. The cloud was a great fit for them in the early days when their workloads were all over the place and you simply didn't know what scale you were going to need. As their workloads became more stable and more predictable later on, the cloud premium didn't buy them anything they couldn't provide themselves. The 'architecture tax' was the unspoken assumption that cloud default was the cheapest option. The savings came from doing the arithmetic and challenging that assumption.

### Segment: The Human Cost of 140 Services

Segment grew past 140 microservices. Running that infrastructure took most of the time of three full-time engineers, who spent their days just trying to keep the machine running while the product sat there.

After Segment merged those services back into a single deployable system the output went up. In the final full year under the microservices model they shipped 32 improvements to their shared libraries. The year after the consolidation they shipped 46. The constant paging was over and one engineer could now deploy in minutes what previously had taken a coordinated effort across 140 services.

Three engineers at a fully loaded cost of $150k to $200k equates to $450k to $600k per year in direct architecture cost. The larger of the two was the opportunity cost (the features not built, the customers not served, the competitive advantage not gained). Essay 2 goes into opportunity cost in much more detail.

### The Retreat in the Survey Data

The same pattern is evident in the other companies too. The CNCF 2024 Cloud Native Survey found service mesh adoption dropping from 50% in 2023 to 42% in 2024 with operational overhead being the cited reason. Service mesh was the tooling that microservices at scale were supposed to need. Teams adopted it because that was the tooling you needed for microservices at scale, found that the operational overhead was the thing that was killing them and went back on it.

Here's the detail that really does it. A lot of organizations that are running microservices still release all their services in one go, as part of one coordinated deployment, the old monolith way. They're paying the full microservices price in terms of infrastructure, coordination and cognitive overhead. They're getting absolutely nowhere in terms of the benefits of independent deployment. They've effectively built a distributed monolith, and a good number of them are completely unaware of it.

## Why Architecture Escapes Financial Scrutiny

If the architecture tax is so large and so very tangible in the end, why is it the one that consistently evades the economic analysis that an organization would apply to any other major expenditure? The answer is four interlocking failures.

### The Language Gap

Architects talk in terms of services, events, queues, containers, orchestrators. Finance talks in terms of dollars, margins and return on investment. There's no translation between the two. If an architect says "we need a message queue for eventual consistency" no-one in the room is going to ask "what does that cost per year and what is the return on that investment?" The technical jargon effectively puts the architectural decision into a different category and so it's immune to financial analysis.

The issue is framing and framing is fixable. The moment you reframe "should we use microservices?" as "should we be spending 3.75x to 6x more on infrastructure, hiring a platform team and accepting that less than a third of our engineering time will be spent on actual feature work?" the conversation is completely different. That reframing simply doesn't happen because the two groups don't share a common vocabulary.

<!-- FIGURE: book Figure 4.6, the same decision asked in the language of a budget review -->

### The Distributed Decision Problem

No single person approves the architecture the way a CFO approves a capital expenditure. The architecture is the result of hundreds of small decisions accumulated over time: a library picked here, a service boundary drawn there, a database chosen in one sprint, a caching layer in the next. Each individual decision is so small that you wouldn't think it warranted any kind of financial analysis at all. The total sum of it all is a multi-million dollar commitment that no one has ever authorized as a whole.

Team A adds a service. Team B adds a message queue. Team C adds a cache layer. Each one of those is a perfectly valid thing to do in isolation. Each one would pass architecture review. Each one has a perfectly reasonable justification in its PR. The end result is an architecture that's several times more expensive than a simpler architecture would have been and no-one can actually point to the point at which the organization decided to spend that money.

Essay 5, The Tragedy of the Cloud Commons, takes this up. When the cost is spread out and incremental, no-one actually feels the cost of it.

### The Absence of Architecture Cost Accounting

Organizations have all sorts of systems in place to track the cost of procurement, the cost of headcount and the cost of cloud infrastructure. They have absolutely nothing to track the cost of architectural complexity. There's no line item for the coordination overhead that's created by service decomposition. There's no line item for the cognitive load that architectural decisions impose. There's no report that says "this quarter we spent $340k in engineer hours just to maintain an architecture that a simpler architecture would not have required".

Until architecture has a cost accounting system it will remain invisible to the financial controls that apply to every other category of spend. You can't manage what you don't measure. And at the moment nobody is measuring this.

### The Prestige Problem

Complex architectures give you social status. The architect who builds a twelve service event driven system is going to get more conference talks, more respect from their peers and more impressive things on their CV than the architect who just ships a well-structured monolith. The incentives are completely misaligned in a way that's almost perfectly engineered to produce expensive architectures.

The architect's personal motivations (career progression, intellectual challenge, desire for recognition) are in direct conflict with the organization's interest in the lowest total cost of ownership for the delivered value. That's why so many intelligent people end up making very expensive architectural decisions. They know better. The system they operate within rewards complexity and is completely unconcerned with cost. Essay 3 on the Principal-Agent problem looks at that in some detail.

## Toward an Architecture Tax Reduction Plan

The prognosis is poor. The solution is straightforward. If the architecture tax exists simply because no one measures it, the solution is to start measuring it. If it continues to exist because there's no link between technical decisions and financial outcomes, the solution is to build that link into the way teams make decisions.

What we have below is a starting point really. Enough to prove that the problem is in fact solvable and to give the teams something they can go and implement on Monday morning.

### The Architecture Business Case

Every architectural decision above a certain complexity threshold must be accompanied by a one page business case. It's simple really: the proposed architecture, the simplest alternative, the cost of that alternative (in terms of infrastructure, operations and cognitive load) and the specific business case for the additional complexity.

Treat the page as a thinking tool. If you can't articulate why the complex option is worth 3.75x to 6x more than the simple option then you shouldn't be considering the complex option. The act of writing the business case will kill a lot of bad decisions before they even get to the stage of being made. That's the whole point.

### Total Cost of Architecture

Procurement has Total Cost of Ownership. Architecture needs Total Cost of Architecture (TCA). The concept includes five categories:

**Direct infrastructure costs:** compute, storage, networking and the managed services that the architecture needs.

**Operational costs:** monitoring, deployment tooling, incident response and the day to day work of keeping the thing alive.

**Coordination costs:** cross-team coordination/synchronization, API versioning, integration testing and the meetings that distributed architectures inevitably generate.

**Cognitive costs:** onboarding time, increased incident mean time to recovery and reduced change velocity as the system exceeds what the human brain can cope with.

**Opportunity costs:** the features we didn't build, the markets we didn't enter, the competitive advantages we didn't gain simply because our engineers were spending their time maintaining the architecture instead of building value.

Each component can be estimated. A very rough estimate is vastly better than no estimate at all. A team that knows their architecture tax is "somewhere between $500k and $1.2m per year" is in a completely different position to a team that has never asked the question. There's a one-pager in the toolkit at the back of the booklet for running all five of them.

### The Simplicity-First Filters as Cost Controls

The three Simplicity-First filters (introduced in Software Architecture Made Simple in Chapters 3, 8 and 10) are economic instruments when you look at them through a financial lens.

**The 2 AM Test as an operational cost predictor.** An architecture that fails the 2 AM Test (can a tired, stressed, unfamiliar engineer troubleshoot it at 2 AM?) will incur higher incident costs, longer recovery times and greater on-call burden. These are all quantifiable costs which you can work out prior to the architecture even being built. If you can't debug it at 2 AM you're going to pay for that complexity every time something goes wrong.

**The Half-Rule as capital discipline.** Build half of what you think you need. Treat the other half as a hypothesis. That's venture capital thinking applied to architecture really. Every team has a complexity budget and if you overbuild early you're going to spend that budget on problems that you've made up in your head. The Half-Rule is there to protect the budget for the problems that you actually do have.

**Primary Path First as an investment prioritization.** Invest in the path that serves 95% of users. Put the edge cases on a budget. That's portfolio management really: the bulk of your resources go to the activity that has the highest value, with the edge cases being the ones you put on the back burner.

### Architecture Decision Records with Cost Annotations

Lots of teams are already using Architecture Decision Records to record what the decisions were and why. The addition we're making is a cost annotation. The estimated TCA of the approach we've chosen against the simplest viable alternative. Over time, this builds up an institutional record of architectural cost decisions which can be reviewed, learned from and used to inform future estimates. It also creates accountability. The next time you're on the whiteboard, there's a record of what the last one actually cost.

## The Environmental Architecture Tax

The architecture tax is also paid in carbon.

The energy research is all over the place really. A study from Aalborg University (in the Journal of Object Technology) actually found that microservices use circa 20% more CPU and 44% more energy than the equivalent monolith. A more controlled migration study from Berry et al in 2024 found the answer is actually dependent on how the application is replicated and in some cases the microservices actually win. The Aalborg result is the one that's relevant to the typical enterprise scenario where you're going to be over-provisioning. The mechanism is pretty straightforward either way really: every extra network hop, every extra instance of infrastructure, every idle container is going to be burning energy 24 hours a day.

The organizations paying the highest architecture tax in $ terms are the same organizations paying the highest architecture tax in carbon terms. The cloud waste that Harness measured in the tens of billions is wasted money and it's also wasted electricity (the electricity used to power servers that are doing absolutely nothing useful).

This is the one instance where cost reduction and environmental responsibility are in fact aligned. A simpler architecture leads to reduced infrastructure spend and reduced energy consumption at the same time. It's the same case, just measured in different currencies.

## What Comes Next

This essay has made the case that architectural decisions are the single biggest unmanaged cost center in most software organizations, that those costs cover infrastructure, operations, coordination, cognition and opportunity and that the profession simply doesn't have the tools and practices in place to link technical decisions to financial outcomes. The essays that follow look at those specific economic blind spots in more detail.

**Essay 2: Opportunity cost is the cost architects never count.** The architecture tax has a shadow twin: the cost of what you didn't build. Every hour you spend maintaining unnecessary complexity is an hour that could have been spent on features, on learning what the user actually wants, on building competitive advantage.

**Essay 3: The Principal-Agent Problem.** Architects are making decisions on behalf of others. Their incentives are misaligned with the interests of the organization. This essay uses the principal-agent theory to explain why intelligent people end up making such expensive architectural decisions.

**Essay 4: Technical debt has an interest rate.** The industry uses the term "technical debt" very loosely. This essay takes the metaphor seriously. What is the interest rate? When do the minimum payments stop covering the interest? What does a debt ceiling look like in architectural terms?

**Essay 5: The Tragedy of the Cloud Commons.** When infrastructure costs are shared out, no one feels the impact of their individual spend. Teams end up over-provisioning because the cost is borne by someone else. This essay uses the principles of commons economics to explain why cloud bills go through the roof.

**Essay 6: The Sunk Cost Architecture.** Organizations cannot abandon failing architectural investments because of what they have already spent. The sunk cost fallacy explains why migrations stall, rewrites never complete, and teams keep investing in systems that everyone acknowledges have failed.

**Essay 7: The Governance Trap.** Review boards were designed to prevent this kind of spending and the same incentives are at work within them. This essay sets out why that is the case and what a properly redesigned board would look like.

### Calculate Your Own Architecture Tax

Here's a challenge to close on. Take your current monthly infrastructure bill. Work out what % of that would disappear with a simpler architecture. Add to that the engineering hours you'd save on the coordination and maintenance that a simpler architecture would remove, at your loaded hourly rate. Multiply that by 12 and that's your annual architecture tax.

If it's large enough to require CFO approval as a direct expenditure then it's large enough to merit the same level of scrutiny as any other expenditure of that size.

The profession has gone on for too long without any financial accountability. That's what these essays are all about.

### Passing This to Your VP?

Paste this into the email:

> This essay argues that our architecture decisions are spending decisions which nobody prices. It sets out five cost categories and a one page business case which we could in principle try on our next design review. Sections one and two are quite sufficient to make the argument.
