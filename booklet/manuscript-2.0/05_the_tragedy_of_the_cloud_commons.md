# The Tragedy of the Cloud Commons

*Why Teams Over-Provision When Somebody Else Pays the Bill*

In the book: Chapter 6 of *Software Architecture Made Simple*, The Cloud Commons.

## The Bill Nobody Owns

A CFO reviews the quarterly cloud bill. It is 34% over budget. Again. She asks the VP of Engineering who is responsible. The VP points to the platform team. The platform team points to the product teams. Each product team points to traffic spikes, new feature launches, and "necessary headroom." Nobody is lying. Nobody is responsible. And the bill keeps growing.

The failure is in the structure. Discipline has little to do with it.

The Harness FinOps in Focus 2025 survey shows how little the decision makers can see. Only 33% of developers can tell whether their own workloads are over-provisioned or under-provisioned, and 55% say purchasing commitments are based on guesswork. The people making provisioning decisions cannot see the financial consequences of those decisions. And without that feedback loop, they provision as if cost does not exist.

In 1968, ecologist Garrett Hardin published "The Tragedy of the Commons" in Science. His central observation: when a shared resource has no individual cost for consumption, rational actors will collectively over-consume it until the resource is degraded or destroyed. Each herder adds one more sheep to the commons because the benefit (one more sheep's worth of grazing) is private, while the cost (degradation of the pasture) is shared among all herders. Every individual decision is rational. The collective outcome is catastrophic.

Cloud infrastructure in most organizations operates as a commons. The platform budget is the shared pasture. Each team is a herder. Over-provisioning is the extra sheep. The benefit of over-provisioning (performance headroom, reduced risk of your service failing, faster scaling if traffic spikes) accrues to the individual team. The cost (a larger cloud bill) is absorbed by the organization. Every team's incentive is to over-provision. And because the cost is invisible at the team level, there is no natural feedback mechanism to counteract it.

<!-- FIGURE: book Figure 6.1, pasture and cloud side by side -->

**The cloud was supposed to make infrastructure cheaper. It made infrastructure invisible. And invisible turns out to be more expensive than cheap.**

Essay 1 in this series quantified the architecture tax. Essay 2 measured the opportunity cost. Essay 3 identified the principal-agent dynamics. Essay 4 showed how technical debt compounds. This essay shifts from the individual to the collective: why do teams collectively over-consume shared resources even when every team believes it is behaving responsibly? The answer is commons economics. And the $44.5 billion in cloud waste that Harness projected for 2025 is the aggregate evidence.

## The Commons Structure of Cloud Infrastructure

Hardin's model requires five conditions for a commons tragedy. All five exist in typical cloud infrastructure.

First, a shared resource with a carrying capacity. In cloud terms, this is the platform budget or the organization's cloud spending tolerance. It is finite, though the cloud itself can keep growing. Second, multiple actors consuming the resource. Product teams, platform teams, data teams, ML teams, each with their own workloads and their own provisioning decisions. Third, private benefit from consumption. Over-provisioning gives your team performance headroom, reduces the risk of your service being the one that fails, and provides faster scaling when traffic arrives. These benefits accrue to the team that provisions. Fourth, socialized cost of consumption. The bill goes to a central budget, and the team that spun up the instances never sees it. Fifth, no effective feedback mechanism connecting consumption to cost at the actor level. Most developers cannot tell you what their team's cloud bill is. They have never seen it.

When all five conditions are present, over-consumption is a structural inevitability, whatever the behavior of any one team. Telling teams to "be more careful with cloud spend" is the equivalent of asking Hardin's herders to voluntarily reduce their flocks. It fails for the same reason: the incentive structure rewards the opposite behavior.

### The Rational Over-Provisioner

Consider the calculus from an individual team lead's perspective. You must choose between provisioning for expected load (risk of service degradation if traffic spikes) and provisioning for peak load plus headroom (higher cost, but your team is never the one that caused the outage). The cost of over-provisioning is absorbed by the organization. The cost of under-provisioning is borne by you personally: your service goes down, your on-call gets paged, your SLA is missed, your reputation suffers. The rational choice is always to over-provision.

The data confirms the behavior. By industry rightsizing benchmarks, thirty-five to forty-five percent of VMs and containers run above their required size, contributing 8-12% excess cost. Non-production environments left running after hours and weekends add another 4-8%. Orphaned storage artifacts (unused disks, snapshots, backups that nobody remembers provisioning) add 3-6%. Each item was provisioned by a team that made a rational individual decision. Nobody intended the $44.5 billion aggregate outcome.

### The Elastic Pasture Problem

Unlike Hardin's original commons, which was fixed in size, the cloud commons is elastic. When spending increases, the pasture never runs out, and the only signal is a bigger bill. This removes the natural crisis point that forces collective action in physical commons. The grass never disappears. The invoice just grows. The cloud equivalent of "the pasture is barren" is "the CFO is frustrated," which is a weaker signal that arrives later and lands on the wrong people. By the time leadership notices the bill, the provisioning decisions that caused it are months old and buried in thousands of Terraform files and Kubernetes manifests.

<!-- FIGURE: book Figure 6.4, physical commons crash, cloud commons keeps growing -->

**Telling teams to "be more careful with cloud spend" is the equivalent of asking herders to voluntarily reduce their flocks. It fails for the same reason: the incentive structure rewards the opposite behavior.**

## Why FinOps Treats Symptoms and Leaves the Structure

The FinOps movement deserves credit. Organizations with mature FinOps practices report cutting costs by 25% to 30% while increasing actual usage. FinOps created the vocabulary, the organizational roles, and the tooling to make cloud costs visible. That is a necessary precondition for solving the commons problem.

But FinOps operates within the architecture that already exists. It right-sizes instances, negotiates reserved capacity, identifies idle resources, and terminates orphaned volumes. This is tactical cost management: making the best of what has been built. It does not question whether the architecture should have been built that way in the first place.

The order-of-magnitude decisions happen upstream, at the whiteboard: when someone chooses microservices over a modular monolith, Kubernetes over a managed app service, or event sourcing over a straightforward database. Those upstream decisions determine the shape and scale of the cloud bill for years. FinOps teams then spend their careers trying to reduce costs within constraints that architecture set long before they arrived. This is the distinction between tactical and strategic cost management. FinOps is tactical. Architecture economics is strategic.

The disconnect is measurable. In the Harness survey, 52% of engineering leaders cite the gap between FinOps teams and developers as the primary cause of waste. The people writing the Terraform files and Kubernetes manifests have no feedback loop connecting those configuration choices to their financial consequences.

### The Showback Illusion

Many organizations implement showback as a first step toward cost accountability: teams see their costs without paying them. The theory is that visibility drives behavior change. The evidence is mixed at best. Showback is sometimes called "shameback" for a reason: teams see the numbers, feel briefly uncomfortable, and then return to the same provisioning patterns because nothing in their incentive structure has changed. Seeing a cost you do not bear is not the same as bearing a cost you can see. The feedback loop must connect to something the team values (their budget, their headcount allocation, their feature velocity) to change provisioning behavior. Information without consequence is not an incentive.

## The Four Failures of Chargeback

The most common proposed solution to the commons problem is chargeback: charge each team for their cloud consumption directly. In theory, this closes the feedback loop. In practice, it fails at four levels.

### The Attribution Problem

Chargeback requires attributing costs to specific teams. In practice, this is extraordinarily difficult. Cloud environments with poor tagging and ownership tracking waste more. Shared services (networking, monitoring, security, load balancers, API gateways) cannot be cleanly attributed to a single team. Kubernetes clusters host multiple team workloads with shared node costs that defy clean division. The attribution problem means that even organizations with chargeback models often leave a large share of their bill in a "shared infrastructure" bucket that nobody owns. The commons is recreated inside the chargeback system.

### The Gaming Problem

When costs are charged back, teams learn to game the allocation rules. They shift workloads to shared infrastructure to avoid direct charges. They tag resources ambiguously. They schedule intensive jobs on shared compute during off-hours. The chargeback system creates its own principal-agent problem (a callback to Essay 3): teams become agents who work the cost reporting system instead of reducing actual consumption. The measurement system changes the behavior it is trying to measure, in a direction nobody intended.

### The Granularity Problem

Chargeback is only effective at the granularity where decisions are made. If chargeback operates at the department level, individual team leads have no incentive to reduce their team's consumption because the cost is shared across the department. If chargeback operates at the team level, individual engineers still have no skin in the game. The feedback loop must reach the person making the provisioning decision. In most organizations, that person is a developer writing a Terraform file or a Kubernetes manifest, and they have no idea what their configuration choices cost.

### The Architecture Ceiling

The most fundamental limitation: chargeback can only reduce costs within the architecture's constraints. If the architecture requires 47 microservices with individual databases, API gateways, and service mesh overhead, the minimum cost is the minimum cost of running 47 microservices. No amount of right-sizing, reserved instances, or spot orchestration will bring a microservices bill down to a monolith bill. The architecture is the cost floor. Chargeback operates above the floor. Architecture economics operates on the floor itself.

<!-- FIGURE: book Figure 6.5, FinOps works above the floor architecture sets -->

The 37signals case study is the proof. They skipped right-sizing and left the cloud. Annual infrastructure spend fell from about $3.2 million in 2022 to roughly $1.3 million by 2024 because the architecture changed. Cost management had nothing to do with it. An Azure consolidation case in *Software Architecture Made Simple* tells the same story at a smaller scale: folding seven services into three took the monthly cost from a range of $2,800 to $5,200 down to $350 to $600. The savings came from architectural simplification.

**Chargeback can only reduce costs within the architecture's constraints. The architecture is the cost floor. FinOps operates above the floor. Architecture economics operates on the floor itself.**

## The Vendor Amplification Effect

Cloud vendors are the entity that profits when the commons is over-consumed. Every idle instance, every over-provisioned VM, every orphaned volume generates revenue for the vendor. In 2025 the big providers posted record cloud revenue. Microsoft Azure and Google Cloud both grew more than 25% year over year, and the global cloud infrastructure market passed $100 billion in a single quarter for the first time. This growth rate depends on continued customer consumption growth. From the vendor's perspective, over-consumption is good business.

The amplification happens through defaults. Cloud service default configurations consistently bias toward over-provisioning. Default instance sizes are larger than most workloads need. Default autoscaling policies are conservative (scale up quickly, scale down slowly). Default storage tiers are premium. Default retention policies keep data indefinitely. Each default is defensible individually ("we default to the configuration least likely to cause a customer outage"), but collectively they create an environment where the path of least resistance is over-consumption. A developer who accepts all defaults provisions a system that costs 2-3x more than necessary. Changing the defaults requires knowledge, time, and initiative that the commons structure does not reward.

Essay 3 examined how vendor certifications create architects who recommend vendor products. In the commons context, the designs those certifications teach tend to maximize vendor consumption. The architect is rewarded (career advancement from sophisticated cloud architecture), the vendor is rewarded (higher consumption), and the organization bears the cost (the inflated cloud bill charged to the central budget). The commons structure makes this three-party misalignment invisible, because the cost is socialized and the benefit is private.

## Governing the Commons: Mechanism Design for Cloud Infrastructure

In 2009, Elinor Ostrom won the Nobel Prize in Economics for demonstrating that commons tragedies are not inevitable. Communities can successfully manage shared resources without privatization or top-down regulation, but only when the governance structure meets specific conditions. The solution is to govern the commons, and it can stay a commons.

Ostrom identified eight principles for successful commons management. The most relevant for cloud infrastructure: clearly defined boundaries (who can consume and how much), rules matched to local conditions (team-level budgets in place of organization-wide mandates), monitoring by the participants themselves (in place of external auditors who arrive after the fact), graduated sanctions (small consequences for small overruns, larger consequences for persistent over-consumption), and accessible conflict resolution.

### Team-Level Cloud Budgets with Architectural Constraints

The most direct mechanism: give each team a cloud budget that they own and that comes out of their allocation. This goes past showback (seeing costs) and past chargeback (accounting costs to their department after the fact). It is a fixed allocation that the team controls and that constrains their architectural choices in real time. When the team runs a Terraform plan, the estimated cost is visible before deployment. When the team exceeds their budget, the overage reduces their capacity for other spending.

The architectural constraint is the critical addition. The budget should be set with reference to the simplest viable architecture for the team's service. If a modular monolith on a managed app service can deliver the required functionality for $500 per month, the team's budget should reflect that baseline, whatever the twelve-service Kubernetes deployment the team currently runs happens to cost. The budget becomes a forcing function for architectural simplification. The team can still choose the complex architecture, but they bear the cost difference themselves.

<!-- FIGURE: book Figure 6.6, governed commons returns cost to the team -->

### Cost Per Feature as the Unit Economic Metric

Few organizations track cloud costs at the unit level. Without unit economics, teams cannot evaluate whether their infrastructure spending is proportional to the value they deliver. The metric that closes the feedback loop: cost per feature shipped.

If Team A spends $40,000 per month on infrastructure and ships 4 features per quarter, their cost per feature is $30,000. If Team B spends $4,000 per month and ships 6 features per quarter, their cost per feature is $2,000. That 15x difference should prompt a conversation about whether Team A's architecture is justified. Cost per feature is a rough metric. It is a directionally correct signal that makes infrastructure costs visible in business terms. And directionally correct beats invisible every time.

### Architectural Simplification as the Primary Cost Lever

Right-sizing and reserved capacity trim the bill. Simplifying the architecture resets it. The case studies are consistent across every essay in this collection. One team at Amazon Prime Video consolidated a monitoring service from distributed to single-process and cut its infrastructure cost by more than 90%. 37signals left the cloud and cut annual spend from about $3.2 million to roughly $1.3 million. Segment consolidated more than 140 microservices and gave three engineers back to the product. The Azure consolidation case in the book folded seven services into three and took the monthly bill from thousands of dollars to hundreds.

The largest cost reduction in every case came from architectural simplification. Cost management within the existing architecture could not have reached it. The Simplicity-First filters applied as commons governance tools: The 2 AM Test asks whether the architecture can be debugged without the platform team's help, which directly reduces shared infrastructure dependencies. The Half-Rule asks whether half the provisioned resources would meet actual demand, which directly addresses over-provisioning. Primary Path First asks whether the 95% case needs the infrastructure built for the 5% case, which directly addresses speculative capacity that sits idle and costs money.

### Sunset Clauses for Cloud Resources

Every provisioned resource should have an expiration date. If a resource cannot demonstrate active utilization at its review date, it is terminated automatically. This is the sunset clause from Essay 3 applied to infrastructure. The mechanism addresses the orphaned resource problem: a significant portion of the $44.5 billion in cloud waste consists of resources that nobody uses and nobody has decommissioned. The sunset clause transforms cloud provisioning from "provision and forget" to "provision and justify." Think of it as a commons governance mechanism more than a cost reduction technique: it keeps the pasture from silently degrading.

**Right-sizing and reserved capacity trim the bill. Simplifying the architecture resets it. The biggest cost lever is architecture.**

## The Environmental Commons

Cloud waste is also energy waste and carbon waste. One comparative study, from Aalborg University, found microservices drawing roughly 20% more CPU and 44% more energy than a monolith doing equivalent work. Essay 1 covers the caveats on that research.

The $44.5 billion in cloud waste represents electricity consumed by servers doing no useful work, generating heat and carbon for nothing. Every idle instance, every over-provisioned VM, every orphaned storage volume burns power twenty-four hours a day. The environmental commons and the financial commons are the same commons, measured in different units. Organizations that solve the financial commons problem through architectural simplification reduce their carbon footprint at the same time. This is the rare case where cost reduction and environmental responsibility point in the same direction.

## What Comes Next

This essay has argued that cloud infrastructure operates as a commons where rational individual provisioning decisions produce irrational collective outcomes. FinOps addresses the symptoms and leaves the incentive structure in place. Chargeback fails at the attribution, gaming, granularity, and architecture-ceiling levels. Ostrom's governance principles, applied through team-level budgets, unit economics, architectural simplification, and sunset clauses, offer a structural alternative.

But there is one more economic blind spot in how the industry makes architectural decisions. Even when organizations recognize that their architecture is too expensive (Essay 1), that the opportunity cost is enormous (Essay 2), that incentives are misaligned (Essay 3), that debt is compounding (Essay 4), and that the commons is being over-consumed (this essay), they still cannot change course. They cannot abandon the migration that is failing. They cannot stop the rewrite that will never finish. They cannot decommission the architecture that everyone agrees has failed.

The reason is the sunk cost fallacy. And it is the subject of Essay 6.

## Audit Your Own Commons

Here is the diagnostic exercise, paralleling the calculations from Essays 1-4.

Pull your organization's cloud bill. Identify the percentage that is attributed to specific teams with clear ownership. Identify the percentage sitting in shared, unattributed buckets. Now ask each team lead: do they know their monthly cloud cost? Can they name their three most expensive resources? Do they know the cost per feature they ship?

If the answers are mostly "no," your cloud infrastructure is a commons. And commons, absent governance, are over-consumed. People are careful. The structure makes over-consumption the rational choice anyway.

The architecture tax is what you pay. Opportunity cost is what you lose. Misaligned incentives are why you keep paying and losing. Compound interest is the mechanism that makes it unsustainable. And the commons is the reason the bill keeps growing while nobody feels responsible. Fix the commons governance, and the spending will follow.

### Passing This to Your VP?

Paste this into the email:

> This essay argues that our cloud bill grows because teams get the benefit of provisioning and the company gets the cost. It proposes team-owned cloud budgets, cost per feature as the metric, and expiry dates on resources. The audit at the end takes one meeting to run.
