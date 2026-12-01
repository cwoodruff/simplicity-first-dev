"""Front and back matter for the booklet. Plain HTML, styled by book.css."""
import html

TITLE = "Economics<br>of Software<br><span class='r'>Architecture</span>"


def front(edition, draft):
    note = (
        "<p>Draft build of November 30, 2026. Essay 1 carries second-edition text. "
        "Essays 2 to 7 still carry first-edition text and are under revision.</p>"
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
  <div class="part"><div class="kicker">Part One</div><div class="name">The Economics of Software Architecture</div></div>
  {one}
  <div class="part"><div class="kicker">Part Two</div><div class="name">The Governance Trap</div></div>
  {two}
</section>
<section class="foreword">
  <div class="kicker">Foreword</div>
  <h1 class="sect">Capital Allocation in a Whiteboard</h1>
  <div class="thin"></div>
  <p>A team of senior engineers stands around a whiteboard. In forty-five minutes, they will commit the organization to an infrastructure pattern that will cost between two hundred dollars and sixty-five thousand dollars per month to operate.</p>
  <p>Nobody in the room has a spreadsheet open. Nobody has consulted finance. Nobody has written a business case. Nobody has calculated the total cost of ownership over the system's expected lifespan.</p>
  <p>If anyone in the same organization proposed a five hundred thousand dollar annual expenditure without a business case, a cost-benefit analysis, and executive sign-off, they would be shown the door. Yet architects make decisions of equivalent or greater magnitude in whiteboard sessions, design documents, and Slack threads with no financial analysis at all.</p>
  <p>That gap is the subject of this book.</p>
  <p>The seven essays collected here apply economic reasoning to the practice of software architecture. The first six form a sequence that builds a single cumulative argument. The <em>Architecture Tax</em> establishes the cost. <em>Opportunity Cost</em> measures what gets lost. <em>The Principal-Agent Problem</em> explains why the wrong decisions get made. <em>Technical Debt</em> shows how the consequences compound. <em>The Cloud Commons</em> reveals why collective over-consumption persists. <em>The Sunk Cost Architecture</em> answers the question every preceding essay leaves open: if everyone can see the bill, why can nobody stop the spending?</p>
  <p>The seventh essay, <em>The Governance Trap</em>, extends the argument one layer up. Architecture Review Boards were built to prevent the very complexity they now manufacture. The same misaligned incentives that operate at the keyboard operate in the boardroom. Naming that pattern is the work of the closing essay.</p>
  <p>Each essay stands on its own. Each gains depth from the others. Read them in order for the cumulative argument. Read them out of order for the lens you need on Monday morning. Hand them to your CFO when the cloud bill arrives.</p>
  <p>The profession has operated without financial accountability for too long. These essays aim to change that.</p>
  <p class="sign">Chris Woodruff</p>
  <p class="mono">Wyoming, Michigan &middot; June 2026</p>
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
