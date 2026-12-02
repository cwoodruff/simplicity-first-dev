"""Front and back matter for the booklet. Plain HTML, styled by book.css."""
import html

TITLE = "Economics<br>of Software<br><span class='r'>Architecture</span>"


def front(edition, draft):
    note = (
        "<p>Draft 2 of the second edition, November 30, 2026. Essay 1 carries the author's rewrite. "
        "Essays 2 to 7 carry revised first-edition text and await the author's rewrite.</p>"
        if draft else ""
    )
    return f"""
<section class="blind cover grid">
  <div class="kicker series">&#9670; Simplicity-First Series</div>
  <div class="kicker dim">Seven Essays on the</div>
  <h1 class="display">{TITLE}</h1>
  <div class="tag">Kill the Bloat.</div>
  <div class="foot"><span>Chris Woodruff</span><span>simplicity-first.dev</span></div>
</section>
<section class="blind half">
  <div class="dia">&#9670;</div>
  <h1 class="display">{TITLE}</h1>
</section>
<section class="blind titlepage">
  <div class="kicker">Simplicity-First Series</div>
  <h1 class="display">{TITLE}</h1>
  <p class="sub">Seven Essays on Why Your Technical Decisions Are Your Biggest Budget Line Item</p>
  <div class="rule"></div>
  <p class="who">Chris Woodruff</p>
  <p class="mono">simplicity-first.dev</p>
</section>
<section class="blind copyright">
  <p><em>Economics of Software Architecture: Seven Essays on Why Your Technical Decisions Are Your Biggest Budget Line Item</em></p>
  <p>Copyright &copy; 2026 Christopher Woodruff. All rights reserved.</p>
  <p>Published by Woody Technology Studio LLC under the Simplicity-First Series.</p>
  <p>This collection assembles the six essays of the Economics of Software Architecture series, originally published at simplicity-first.dev and simplicityfirstphilosophy.substack.com between February and March 2026, together with the companion essay <em>The Governance Trap</em>.</p>
  <p>Figures credited to <em>Software Architecture Made Simple</em> are reproduced from that book, published by Apress in 2026, with permission.</p>
  <p>No portion of this book may be reproduced, distributed, or transmitted in any form without prior written permission, except for brief quotations used in critical reviews and other noncommercial uses permitted by copyright law.</p>
  <p class="small">{edition}. First edition published June 2026. Set in Bebas Neue, Source Sans 3, and JetBrains Mono.</p>
  {note}
  <p class="small">simplicity-first.dev<br>Kill the Bloat.</p>
</section>
"""


def toc(entries):
    def row(n, t, s):
        return (f'<div class="entry"><div class="num">{n:02d}</div><div>'
                f'<div class="t">{html.escape(t)}</div><div class="s">{html.escape(s)}</div></div></div>')
    one = "".join(row(*e) for e in entries[:6])
    two = "".join(row(*e) for e in entries[6:])
    return f"""
<section class="toc">
  <div class="kicker">Contents</div>
  <h1 class="sect">In This <span class="r">Book</span></h1>
  <div class="rule" style="margin:0.18in 0 0"></div>
  <div class="part"><div class="kicker">Front</div><div class="name">Before You Start</div></div>
  <div class="entry"><div class="num">&#9670;</div><div><div class="t">Foreword to the Second Edition &middot; Foreword &middot; The Twenty-Minute Version &middot; Reading Paths</div></div></div>
  <div class="part"><div class="kicker">Part One</div><div class="name">The Economics of Software Architecture</div></div>
  {one}
  <div class="part"><div class="kicker">Part Two</div><div class="name">The Governance Trap</div></div>
  {two}
  <div class="part"><div class="kicker">Part Three</div><div class="name">The Toolkit</div></div>
  <div class="entry"><div class="num">T</div><div><div class="t">Five One-Page Worksheets</div><div class="s">Architecture Tax, Decision Record Cost Fields, Debt Interest, Kill Criteria, Review Board Checklist</div></div></div>
</section>

"""


def part_divider(kicker, title, blurb):
    return f"""
<section class="divider grid">
  <div class="kicker">{kicker}</div>
  <h1 class="display">{title}</h1>
  <p class="blurb">{blurb}</p>
</section>
"""


def back():
    return """
<section class="about">
  <div class="kicker">About the Author</div>
  <h1 class="sect">Chris Woodruff</h1>
  <div class="thin"></div>
  <p>Chris "Woody" Woodruff has been building software since before the first dot-com boom, with a career spanning enterprise web development, cloud architecture, software analytics, and developer relations. He is a Microsoft MVP in .NET and Web Development, founder of Simplicity-First and Woody Technology Studio LLC, and the author of <em>Software Architecture Made Simple</em>, published by Apress in 2026.</p>
  <p>As an Architect, he applies deep technical experience to complex challenges, with particular focus on API design, scalable architectures, and the economics of engineering decisions. He has led engineering teams at Rocket Homes, built event-driven integration platforms, and served as a Developer Advocate at JetBrains. Through his consulting practice he has worked with Microsoft, MLB Advanced Media, and a wide range of teams trying to escape the Complexity Trap.</p>
  <p>Woody co-hosts <em>The Breakpoint Show</em> podcast, speaks at international conferences on software architecture and API design, and writes regularly at simplicity-first.dev and woodruff.dev.</p>
  <div class="connect">
    <div class="kicker">Connect</div>
    <div class="cols">simplicity-first.dev<br>woodruff.dev<br>bsky.app/profile/woodruff.dev<br>mastodon.social/@cwoodruff<br>linkedin.com/in/chriswoodruff</div>
  </div>
</section>
<section class="about">
  <div class="kicker">About Simplicity-First</div>
  <h1 class="sect">Kill the Bloat.</h1>
  <div class="rule" style="margin:0.18in 0 0.4in"></div>
  <p>Simplicity-First is a movement for developers, architects, and engineering leaders who believe software should be clear, maintainable, and built for humans, not for r&eacute;sum&eacute;s. The Simplicity-First philosophy advocates for clear and efficient solutions that eliminate unnecessary complexity, using practical design and sharp engineering practices to equip teams to prioritize simplicity in their projects.</p>
  <p>The work rests on three filters for evaluating every architectural decision:</p>
  <div class="filters">
    <div><div class="n">01</div><div class="h">The 2 AM Test</div>Could a developer understand, troubleshoot, and resolve a production issue in this system at 2 AM, under stress, with limited support?</div>
    <div><div class="n">02</div><div class="h">The Half-Rule</div>Are we building only what we know we need? Build half of what you think you need. Treat the rest as a hypothesis to be tested.</div>
    <div><div class="n">03</div><div class="h">Primary Path First</div>Are we designing for the 95% case or getting distracted by edge cases? Make the 80% path boring, resilient, and fast to understand.</div>
  </div>
  <h2>Next Steps</h2>
  <p>If this book sharpened your view of where the architecture tax shows up in your organization, three concrete next steps are available.</p>
  <div class="step"><div class="d">&#9670;</div><div><strong>Take the Architecture Assessment.</strong> A short diagnostic that maps your current architecture against the three filters and the five categories of architecture tax. <span class="mono">simplicity-first.dev/ArchAssessment</span></div></div>
  <div class="step"><div class="d">&#9670;</div><div><strong>Read the manifesto.</strong> The Simplicity-First Manifesto puts the principles behind these essays in their fullest form. <span class="mono">simplicity-first.dev/manifesto</span></div></div>
  <div class="step"><div class="d">&#9670;</div><div><strong>Read the book.</strong> <em>Software Architecture Made Simple</em>, the full-length book that grew out of these essays, is out now from Apress. <span class="mono">simplicity-first.dev</span></div></div>
  <blockquote><p>We refuse architectures that require heroics. We don't ship features we cannot support in production. We consider debuggability and operability first-class requirements. We keep it simple, keep it clean, and don't let the bloat win.</p></blockquote>
</section>
<section class="blind colophon" style="break-before: page;">
  <div class="dia">&#9670;</div>
  <div class="mono">SIMPLICITY-FIRST SERIES<br>simplicity-first.dev</div>
  <div class="tag">Kill the Bloat.</div>
</section>
"""


ORIGINAL_FOREWORD = open(__file__.replace("matter.py", "foreword_2026_06.html"), encoding="utf-8").read()


def forewords():
    return """
<section class="foreword">
  <div class="kicker">Foreword to the Second Edition</div>
  <h1 class="sect">What Changed</h1>
  <div class="thin"></div>
  <p>I published these essays as a booklet in June 2026, while <em>Software Architecture Made Simple</em> was still in production. The book came out from Apress in the fall, and five of its chapters grew directly out of these pages. Writing the book meant checking every number again. Some held up. Some didn't.</p>
  <p>This edition carries those corrections. Where the book found a better source, the booklet now uses it. Where a figure couldn't be traced, it's gone. A few case studies are told more carefully, the Amazon Prime Video story most of all. That was one team and one monitoring service.</p>
  <p>New in this edition:</p>
  <div class="step"><div class="d">&#9670;</div><div><strong>The twenty-minute version.</strong> One paragraph, one number, and one question per essay, for the reader with a meeting in half an hour.</div></div>
  <div class="step"><div class="d">&#9670;</div><div><strong>Reading paths by role.</strong> Which essays to read first if you're a CTO, a finance partner, a director, or an architect.</div></div>
  <div class="step"><div class="d">&#9670;</div><div><strong>Figures from the book,</strong> reproduced with permission.</div></div>
  <div class="step"><div class="d">&#9670;</div><div><strong>A toolkit</strong> of five one-page worksheets at the back, made to be printed and filled in.</div></div>
  <div class="step"><div class="d">&#9670;</div><div><strong>A note at the end of each essay</strong> for passing it along to the person who signs the budget.</div></div>
  <p>The argument stands where it stood. Architectural decisions are capital allocation decisions dressed in technical language. The book makes that case at length. This booklet is still the short version you can hand to your CFO.</p>
  <p class="sign">Chris Woodruff</p>
  <p class="mono">Wyoming, Michigan &middot; December 2026</p>
</section>
""" + ORIGINAL_FOREWORD


TMV = [
    ("01", "The Architecture Tax",
     "Architecture decisions commit money for years, and almost none of them come with a business case. Infrastructure is the only part of the bill anyone sees. Operations, coordination, cognitive load, and opportunity cost sit below the line.",
     "3.75x to 6x", "the infrastructure premium for distributed microservices over a modular monolith, before any of the hidden costs.",
     "What did our last big design session commit us to spend each year?"),
    ("02", "Opportunity Cost",
     "The largest cost of a complex architecture is the product work it displaces. It never arrives as an invoice, so nobody adds it up.",
     "30%", "the share of sprint capacity going to architecture overhead that should trigger a review.",
     "How many hours did architecture overhead take from our last three sprints?"),
    ("03", "The Principal-Agent Problem",
     "The people who design systems are rewarded for sophistication and rarely stay to run what they built. Everyone in that picture is acting rationally, and the incentives point toward complexity.",
     "69%", "of developers in one survey had been in their current job under two years.",
     "Who proposed our last five major architecture decisions, and who will run those systems in five years?"),
    ("04", "Technical Debt Has an Interest Rate",
     "Technical debt has a principal, an interest rate, a minimum payment, and a default point, and the rate climbs as workarounds pile on workarounds. Teams talk about debt constantly and almost never calculate it.",
     "70%", "where a team that starts at 20% of capacity on debt ends up after ten years of 15% annual growth.",
     "What share of our last three sprints went to debt, and what was it a year ago?"),
    ("05", "The Tragedy of the Cloud Commons",
     "When teams get the benefit of provisioning and a central budget gets the bill, every team over-provisions and the total keeps climbing. FinOps trims the bill. Only architecture lowers the floor.",
     "$44.5 billion", "in enterprise cloud waste projected for 2025 by Harness, about 21% of infrastructure spend.",
     "Can each of our team leads name their monthly cloud cost?"),
    ("06", "The Sunk Cost Architecture",
     "Organizations keep funding failing migrations because of what they have already spent, and that money has no bearing on what comes next. The fix is to write down the conditions for stopping before the work starts.",
     "150%", "a budget overrun that should trigger an automatic review, agreed before the project begins.",
     "Would a new CTO, arriving tomorrow, approve our biggest in-flight initiative?"),
    ("07", "The Governance Trap",
     "Review boards were built to stop expensive complexity and end up approving it, because sophistication reads as rigor and bad approvals never come back to the board. Three process changes fix it, and the same people can stay on the board.",
     "12 months", "after approval, when every proposal should be checked against its original cost estimate.",
     "Has our review board ever seen how one of its approvals turned out?"),
]

PATHS = [
    ("CTO or VP of Engineering", "Essays 1, 3, and 7", "Where the money goes, why the incentives send it there, and what to change in governance.", "Worksheets 1 and 5"),
    ("CFO or finance partner", "Essays 1, 4, and 5", "The cost model, the interest rate on debt, and why the cloud bill grows with nobody's name on it.", "Worksheets 1 and 3"),
    ("Engineering director", "Essays 2, 6, and 7", "The product work you are losing, the projects you can't stop, and the review board that approved them.", "Worksheets 2 and 4"),
    ("Architect or tech lead", "All seven, in order", "If you only read one, read Essay 3. It's about you, and it's on your side.", "Worksheets 2 and 5"),
    ("One essay, one sitting", "Essay 1", "Everything else in the booklet builds on it.", "Worksheet 1"),
]


def before_you_start():
    rows = "".join(
        f'<div class="tmv"><div class="num">{n}</div><div><div class="t">{html.escape(t)}</div>'
        f'<p>{html.escape(para)}</p>'
        f'<p class="big"><span class="fig">{html.escape(num)}</span> {html.escape(numtext)}</p>'
        f'<p class="q"><span class="kicker">Ask</span> {html.escape(q)}</p></div></div>'
        for n, t, para, num, numtext, q in TMV
    )
    paths = "".join(
        f'<div class="path"><div class="who">{html.escape(who)}</div><div class="read">{html.escape(read)}</div>'
        f'<p>{html.escape(why)}</p><div class="mono">Then: {html.escape(tools)}</div></div>'
        for who, read, why, tools in PATHS
    )
    return f"""
<section class="foreword">
  <div class="kicker">Before You Start</div>
  <h1 class="sect">The Twenty-Minute <span class="r">Version</span></h1>
  <div class="thin"></div>
  <p>One paragraph, one number, and one question for each essay. If you read nothing else, take the questions into your next planning meeting.</p>
  {rows}
</section>
<section class="foreword">
  <div class="kicker">Before You Start</div>
  <h1 class="sect">Reading <span class="r">Paths</span></h1>
  <div class="thin"></div>
  <p>Every essay stands on its own. If your time is short, start with the path for your role.</p>
  {paths}
</section>
"""


def bridge():
    return """
<section class="bridge">
  <div class="kicker">Between Essays 3 and 4</div>
  <h1 class="sect">Level and <span class="r">Rate</span></h1>
  <div class="thin"></div>
  <p>The first three essays measure cost as a level: how much the architecture costs this year, how much product work it displaces, and why the people who chose it had good reasons to.</p>
  <p>The next three measure cost as a rate. Essay 4 shows how the bill grows on itself, the way interest grows on a loan. Essay 5 shows why a shared budget keeps growing with nobody's name on it. Essay 6 shows why organizations keep paying after the numbers turn against them.</p>
  <p>A level can be cut in one budget cycle. A rate has to be changed at its source, or it comes back larger the next year. That's why the second half of this argument is about mechanisms more than measurements.</p>
  <p class="mono">In the book: Chapter 7, The Compounding Trap, makes the same turn.</p>
</section>
"""


def _blank_rows(labels, cols):
    cells = "".join("<td></td>" for _ in range(cols))
    return "".join(f"<tr><th>{l}</th>{cells}</tr>" for l in labels)


def toolkit():
    t1 = """
<section class="tool">
  <div class="kicker">Worksheet 1 &middot; From Essay 1</div>
  <h1 class="sect">The Architecture <span class="r">Tax</span></h1>
  <p class="lede">One system, annual figures. A range is fine. Write a low and a high for each line.</p>
  <table class="ws">
    <tr><th class="h">Category</th><th class="h">How to estimate it</th><th class="h n">Low</th><th class="h n">High</th></tr>
    <tr><th>Infrastructure premium</th><td class="how">What this design costs to run, minus what the simplest viable design would cost</td><td></td><td></td></tr>
    <tr><th>Operational overhead</th><td class="how">People-time on pipelines, dashboards, alerts, and incidents that exist only because of the design</td><td></td><td></td></tr>
    <tr><th>Coordination</th><td class="how">Share of payroll spent on cross-team sync, versioning, and integration testing a simpler design wouldn't need</td><td></td><td></td></tr>
    <tr><th>Cognitive load</th><td class="how">Months to productivity times salary, plus early attrition and slower incident recovery</td><td></td><td></td></tr>
    <tr><th>Opportunity cost</th><td class="how">Feature capacity lost to the above, valued at what a feature is worth to you</td><td></td><td></td></tr>
    <tr class="total"><th>Total</th><td class="how"></td><td></td><td></td></tr>
  </table>
  <p>Infrastructure as a share of the total: <span class="blank"></span> %</p>
  <p class="note">If the total would need a CFO's signature as a direct expense, it deserves the same review as one.</p>
</section>"""
    t2 = """
<section class="tool">
  <div class="kicker">Worksheet 2 &middot; From Essays 1 to 3</div>
  <h1 class="sect">Decision Record <span class="r">Cost Fields</span></h1>
  <p class="lede">Add these to your architecture decision record template. Fill them in before the decision, while there's still a choice to make.</p>
  <table class="ws tall">
    <tr><th>Simplest viable alternative</th><td></td></tr>
    <tr><th>Total Cost of Architecture, chosen design (per year)</th><td></td></tr>
    <tr><th>Total Cost of Architecture, simplest alternative (per year)</th><td></td></tr>
    <tr><th>What this work delays</th><td></td></tr>
    <tr><th>Cost of that delay</th><td></td></tr>
    <tr><th>Breakeven date</th><td></td></tr>
    <tr><th>Proposer's expected time in role</th><td></td></tr>
    <tr><th>Review date (no more than 18 months out)</th><td></td></tr>
  </table>
  <p class="note">If the breakeven date falls after the proposer's expected time in role, say so on the record. The organization should know it is betting past the tenure of the person making the bet.</p>
</section>"""
    t3 = """
<section class="tool">
  <div class="kicker">Worksheet 3 &middot; From Essay 4</div>
  <h1 class="sect">Debt <span class="r">Interest</span></h1>
  <p class="lede">You need three sprints of data and a number from a year ago.</p>
  <table class="ws">
    <tr><th class="h">Step</th><th class="h">Entry</th></tr>
    <tr><th>1. Share of each of the last three sprints spent on maintenance, workarounds, rework, and emergency fixes</th><td class="three"><span class="blank s"></span> % &nbsp; <span class="blank s"></span> % &nbsp; <span class="blank s"></span> %</td></tr>
    <tr><th>2. Average of the three: your carrying cost</th><td><span class="blank s"></span> %</td></tr>
    <tr><th>3. Carrying cost times annual team cost: your yearly interest payment</th><td>$ <span class="blank"></span></td></tr>
    <tr><th>4. Same measure, same quarter last year</th><td><span class="blank s"></span> %</td></tr>
    <tr><th>5. Growth from last year to this year: your interest rate</th><td><span class="blank s"></span> %</td></tr>
  </table>
  <p><strong>Project it.</strong> Each year equals the year before times (1 + interest rate).</p>
  <table class="ws proj">
    <tr><th class="h">Now</th><th class="h">Year 1</th><th class="h">Year 2</th><th class="h">Year 3</th><th class="h">Year 4</th><th class="h">Year 5</th></tr>
    <tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>
  </table>
  <p class="note">Example: 30% today, growing 20% a year, becomes 36%, 43%, 52%, 62%, and 75%. To shrink the debt, the share of each sprint you put toward paying it down has to outrun the interest rate.</p>
</section>"""
    t4 = """
<section class="tool">
  <div class="kicker">Worksheet 4 &middot; From Essay 6</div>
  <h1 class="sect">Kill <span class="r">Criteria</span></h1>
  <p class="lede">Fill this in before the migration, rewrite, or platform project starts. Sign it. Revisit it on the review date.</p>
  <table class="ws">
    <tr><th class="h">Trigger</th><th class="h">Suggested default</th><th class="h">Ours</th></tr>
    <tr><th>Budget overrun that forces an executive review</th><td class="how">150% of budget</td><td></td></tr>
    <tr><th>Months without a measured improvement in delivery speed</th><td class="how">6 months</td><td></td></tr>
    <tr><th>Two-system penalty, share of engineering capacity</th><td class="how">Over 30% for two quarters</td><td></td></tr>
    <tr><th>Sunset review date</th><td class="how">18 months or sooner</td><td></td></tr>
    <tr><th>Independent reviewer</th><td class="how">Someone with no part in the original decision</td><td></td></tr>
  </table>
  <p><strong>On the review date, ask:</strong></p>
  <div class="check"><span class="box"></span> Would a new CTO, arriving tomorrow with no history, approve starting this today?</div>
  <div class="check"><span class="box"></span> 2 AM Test: is the new system easier to debug at 2 AM than the old one?</div>
  <div class="check"><span class="box"></span> Half-Rule: is the half already built delivering value on its own?</div>
  <div class="check"><span class="box"></span> Primary Path First: does the new design serve the 95% case better than the old one?</div>
  <p class="note">Leave the money already spent out of every answer. It is gone either way.</p>
  <p class="sig">Agreed by <span class="blank"></span> &nbsp; Date <span class="blank s"></span></p>
</section>"""
    t5 = """
<section class="tool">
  <div class="kicker">Worksheet 5 &middot; From Essay 7</div>
  <h1 class="sect">Review Board <span class="r">Checklist</span></h1>
  <p class="lede">Three changes that need no new members and no policy overhaul. Use this for every proposal.</p>
  <h3>Before the meeting</h3>
  <div class="check"><span class="box"></span> The simplest alternative is written up and attached to the proposal.</div>
  <div class="check"><span class="box"></span> The Total Cost of Architecture is on a slide, for both the proposal and the alternative.</div>
  <h3>In the meeting</h3>
  <div class="check"><span class="box"></span> Asked on the record: could an on-call engineer debug this at 2 AM without the architect's help?</div>
  <div class="check"><span class="box"></span> Asked: is there a version that delivers the core value at half the complexity? If yes, what business need justifies the other half?</div>
  <h3>After approval</h3>
  <div class="check"><span class="box"></span> Twelve-month outcome review scheduled for <span class="blank s"></span></div>
  <table class="ws">
    <tr><th class="h">At twelve months</th><th class="h">Estimate</th><th class="h">Actual</th></tr>
    <tr><th>Annual operating cost</th><td></td><td></td></tr>
    <tr><th>Incidents</th><td></td><td></td></tr>
    <tr><th>Typical time to debug an incident</th><td></td><td></td></tr>
    <tr><th>Weeks for a new engineer to ship to production</th><td></td><td></td></tr>
  </table>
  <p class="note">Send the results to every board member who voted. That feedback loop is the one most boards have never had.</p>
</section>"""
    return t1 + t2 + t3 + t4 + t5
