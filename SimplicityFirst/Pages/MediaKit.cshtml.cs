using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

namespace SimplicityFirst.Pages;

// ====================================================================
// MEDIA KIT CONTENT
// All copy for /media-kit lives in this file. Edit the values below;
// the page markup (MediaKit.cshtml) only renders them.
//
// Anything in [TODO: ...] is a placeholder waiting for real content.
// ====================================================================

public record Bio(string Label, string Text);
public record Headshot(string Src, string Alt, string Caption, int Width, int Height);
public record Talk(
    string Slug,
    string Title,
    string Subtitle,
    string Format,
    string Audience,
    string ImageSrc,
    string ShortDescription,
    string LongerDescription,
    IReadOnlyList<string> FullDescription,
    IReadOnlyList<string> Takeaways);
public record Offer(string Name, string Summary);
public record Credential(string Title, string Detail, string? Url = null);
public record Isbn(string Format, string Number);

public class MediaKitModel : PageModel
{
    // --- Contact (used for every inquiry link on the page) -----------
    public string ContactEmail => "cwoodruff@live.com";
    public string SpeakingMailto => $"mailto:{ContactEmail}?subject=Speaking%20inquiry";

    // --- 1. Positioning line -----------------------------------------
    public string Positioning =>
        "Chris Woodruff helps engineering leaders price and cut architectural complexity, so their teams ship faster on systems they can understand.";

    // --- 2. Bios (third person) --------------------------------------
    public IReadOnlyList<Bio> Bios { get; } =
    [
        new("50 words",
            "Chris Woodruff, known as Woody, is the author of Software Architecture Made Simple (Apress, 2026) and the founder of Woody Technology Studio LLC. He helps engineering leaders price architectural complexity before they approve it. He is a Microsoft MVP and a .NET Foundation board member, and lives in West Michigan."),
        new("100 words",
            "Chris Woodruff, known as Woody, is the author of Software Architecture Made Simple (Apress, 2026) and the founder of Woody Technology Studio LLC, a consulting practice in West Michigan. His argument is short: complexity has a price, and the person who pays it rarely chose it. He works with CTOs and engineering directors to make that price visible while a different choice is still cheap. The book gives teams three filters: the 2 AM Test, the Half-Rule, and Primary Path First. Woody is a Microsoft MVP and a .NET Foundation board member. He speaks at NDC, VSLive, KCDC, and CodeMash."),
        new("200 words",
            "Chris Woodruff, known as Woody, is the author of Software Architecture Made Simple (Apress, 2026) and the founder of Woody Technology Studio LLC, a consulting practice in West Michigan.\n\n" +
            "The book started with the worst system he ever built. As a senior architect at a K-12 analytics company, he drew a reporting platform with eleven boxes, and he could defend every one. It shipped three months late and over budget. He left shortly before it went live, and the outage came later, during fall enrollment count week, when school districts lock in the counts their funding depends on. Other people paid for his diagram. He has worked on that gap ever since.\n\n" +
            "Today Woody helps CTOs and engineering leaders put a number on complexity before they approve it. His Total Cost of Architecture model covers five costs, from the cloud invoice to the roadmap work that never happens. His three filters (the 2 AM Test, the Half-Rule, and Primary Path First) give a team something to run in design reviews.\n\n" +
            "He is a Microsoft MVP and sits on the .NET Foundation board, and previously served on the boards of INETA and PASS. He speaks at NDC, VSLive, KCDC, and CodeMash."),
    ];

    // --- 3. Headshots ------------------------------------------------
    // Files live in wwwroot/images/. The same file is shown and offered
    // for download; Width/Height must match the file's pixel size.
    public IReadOnlyList<Headshot> Headshots { get; } =
    [
        new("/images/Chris-Woodruff-head-1000.png",
            "Head-and-shoulders portrait of Chris Woodruff, smiling, wearing black-framed glasses and a dark short-sleeve shirt",
            "Headshot", 1000, 1000),
        new("/images/Chris-Woodruff-01-1000.png",
            "Three-quarter-length portrait of Chris Woodruff standing, smiling, in a dark short-sleeve shirt and jeans",
            "Full length", 1000, 1500),
    ];

    // --- 4. Speaking -------------------------------------------------
    // Each talk card opens a modal with the full details. The modal is
    // loaded by htmx from OnGetTalk below (partial: Shared/_TalkDetail.cshtml).
    // Featured images are 1200 x 630 and live in wwwroot/images/.
    public IReadOnlyList<Talk> Talks { get; } =
    [
        new(
            Slug: "nobody-priced-the-diagram",
            Title: "Nobody Priced the Diagram",
            Subtitle: "What your architecture costs after the invoice arrives",
            Format: "Keynote",
            Audience: "CTOs, VPs of Engineering, engineering directors, architects",
            ImageSrc: "/images/Talk_1_Nobody_Priced_the_Diagram.png",
            ShortDescription: "Every architecture decision has a price, and most of it never shows up on an invoice. This keynote shows leaders how to put a number on complexity before they approve it.",
            LongerDescription: "I once drew a diagram with eleven boxes on it. It got approved, shipped three months late, and failed during the one week its users couldn't afford an outage. I never paid for that diagram. Other people did. This keynote is about that gap. I walk through the five costs of any architecture, show why the largest ones are invisible on the day of the decision, and give leaders a way to price a design while saying no is still cheap.",
            FullDescription: [
                "\"This adds complexity\" loses every argument, because it sounds like taste. \"This adds $200,000 a year in coordination cost and delays the roadmap by a quarter\" survives the meeting, because it sounds like money. Most teams can't make the second statement, so the expensive design keeps winning.",
                "I start with the worst system I ever built: eleven boxes, every one of them defensible, and a bill that landed on someone else's desk. From there I introduce the Total Cost of Architecture, which covers infrastructure, operations, coordination, cognitive load, and opportunity cost. Only the first one arrives as an invoice. I explain why a capable architect still picks the costly option, since the person who decides is rarely the person who pays. Then I use published cases to show what consolidation saved real teams. One team at Amazon Prime Video made a single monitoring service more than 90 percent cheaper. Segment folded more than 140 services into one.",
            ],
            Takeaways: [
                "The five cost categories, and a clear view of which ones your current reporting can't see.",
                "A way to turn \"this feels complicated\" into a dollar figure an executive will weigh.",
                "One question for your next design review: who pays for this, and did they agree to it?",
            ]),
        new(
            Slug: "design-review-prisoners-dilemma",
            Title: "Your Design Review Is a Prisoner's Dilemma",
            Subtitle: "Why smart teams build systems nobody wanted",
            Format: "Keynote",
            Audience: "Architects, tech leads, engineering managers, developers",
            ImageSrc: "/images/Talk_2_Your_Design_Review_Is_a_Prisoners_Dilemma.png",
            ShortDescription: "Six engineers start with a simple design and leave with four microservices and an event bus. Nobody wanted that. Game theory explains why it happens, and how to change the rules so simple wins.",
            LongerDescription: "Every question in the room was reasonable. Every addition was defensible. Forty-five minutes later, a three-week project had become a three-month one, and nobody in the room wanted the result. Coding standards won't fix this, because they ask people to lose on purpose. This keynote uses game theory to explain why capable engineers over-build together, and it shows three filters that change what winning looks like in a design review.",
            FullDescription: [
                "Six engineers stand at a whiteboard with a clean design. Forty-five minutes later it has four microservices, an event bus, and a saga orchestrator. Ask any of them privately and they'd have picked the simpler version.",
                "Game theory has names for what happened. In a prisoner's dilemma, building simple makes you look lazy when the next team builds more, so everyone builds more. In a Nash equilibrium, no single team gains by simplifying alone when dozens of other services depend on its contracts. Advice like \"just simplify\" asks players to lose on purpose, and people don't do that for long.",
                "The fix is to change the rules. I show how three filters do it. The 2 AM Test makes operability the thing that earns respect. The Half-Rule takes the option to over-build off the table before the temptation shows up. Primary Path First turns a contest of edge cases into a shared ranking. I close with AI, a player that never gets paged and never maintains what it writes.",
            ],
            Takeaways: [
                "An explanation of over-building that blames the incentives, so you can stop arguing about discipline.",
                "Three filters you can bring to your next review, each one a change to the rules of the room.",
                "A way to hold AI tools to the same rules as every other player in the room.",
            ]),
        new(
            Slug: "eleven-boxes-in-an-afternoon",
            Title: "Eleven Boxes in an Afternoon",
            Subtitle: "AI writes complexity faster than your team can read it",
            Format: "60-minute talk",
            Audience: "Developers, architects, tech leads",
            ImageSrc: "/images/Talk_3_Eleven_Boxes_in_an_Afternoon.png",
            ShortDescription: "AI amplifies whatever discipline a team already has. A team that can't manage complexity now produces it faster and with more confidence. This talk shows how to make the same tools work for simplicity.",
            LongerDescription: "It took me months to design the worst system I ever built. A model could hand me the same eleven boxes in an afternoon. What AI shortens is the time it takes to produce complexity. In this talk I run the same design request with and without constraints, show where those constraints have to live so the model sees them first, and use AI for the job it rarely gets asked to do: finding code to delete.",
            FullDescription: [
                "Before AI, a developer might over-build one service in a sprint. With AI, the same developer can over-build five in an afternoon. The model did what it was asked. Nobody asked it for a system a tired engineer could debug.",
                "This talk is practical. I ask an AI tool for the same order management system twice, once with no constraints and once with the three Simplicity-First filters in the opening prompt, and we compare the two designs side by side. I show why asking a model to cut its own output in half works badly: it is working from context it wrote, full of the assumptions that produced the excess. Constraints belong in the first prompt and in the instruction files your tools already read, such as copilot-instructions.md or CLAUDE.md.",
                "Then I turn the tool around. AI is very good at subtraction when you ask for it: unused abstractions, dead code, orphaned dependencies, and the number of files a single request touches.",
            ],
            Takeaways: [
                "A place to put your constraints so the model reads them before it designs anything.",
                "Prompts that use AI to remove code, with examples you can run against your own repository.",
                "Four measures that tell you whether AI is helping: deployment frequency, onboarding time, time to recover, and dependency count.",
            ]),
        new(
            Slug: "the-2-am-test",
            Title: "The 2 AM Test",
            Subtitle: "Three questions that settle a design review",
            Format: "60-minute talk",
            Audience: "Developers, architects, tech leads, on-call engineers",
            ImageSrc: "/images/Talk_4_The_2_AM_Test.png",
            ShortDescription: "A system is simple if a tired, stressed, unfamiliar engineer can understand it well enough to fix it quickly. This talk turns that sentence into three questions for any design review.",
            LongerDescription: "\"Elegant\" can't survive a disagreement, and neither can \"clean.\" Two good engineers will argue about those words forever, and the senior one wins. This talk replaces taste with a definition you can test, then gives you three filters built on it: the 2 AM Test, the Half-Rule, and Primary Path First. I show each one on real code in C# and ASP.NET Core, on a proposal that hasn't been built and on a system already in production.",
            FullDescription: [
                "Most design reviews are settled by seniority. Someone calls a design clean, someone else calls it over-built, and the person with the bigger title decides. I want to give you something better to argue with.",
                "It starts with one definition: a system is simple if a tired, stressed, unfamiliar engineer can understand it well enough to fix it quickly. You have probably tested that definition already, on call, whether you wanted to or not.",
                "Three filters follow from it. The 2 AM Test asks whether someone who didn't build this could fix it under stress. The Half-Rule says to build half of what you think you need and treat the rest as a hypothesis. Primary Path First makes the 95 percent case boring and puts the edge cases behind seams. I run each filter two ways: on a proposal nobody has built, and on a live system. The examples use C# 14 and ASP.NET Core 10, and the argument holds in any stack. Simple doesn't mean small, either. Shopify's merchants did $11.5 billion over Black Friday and Cyber Monday in 2024 on a modular monolith.",
            ],
            Takeaways: [
                "A definition of \"simple\" that you can test, which ends the argument about taste.",
                "Three filters, each written as a question you can ask about a proposal or a running system.",
                "A way to record a design promise: a named mechanism, a named measurement, and a review date 90 days out.",
            ]),
    ];

    public IReadOnlyList<string> PastStages { get; } =
    [
        "[TODO: past stages, one entry per event]",
    ];

    // --- 5. Work with me ---------------------------------------------
    // Assessment summary is taken from the existing /ArchAssessment page.
    public string AssessmentSummary =>
        "A fixed-scope review of a live system. It finds the bottlenecks, names the complexity, and leaves the team with a simpler path it can carry out. Pricing starts at $12,000 and is published on the assessment page. If the assessment does not surface at least five findings the team was not already aware of, there is no charge.";

    public IReadOnlyList<Offer> NextSteps { get; } =
    [
        new("Complexity Audit", "[TODO: Complexity Audit description and scope]"),
        new("Simplification Sprint", "[TODO: Simplification Sprint description and scope]"),
        new("Advisory Retainer", "[TODO: Advisory Retainer description and scope]"),
    ];

    // --- 6. Credentials ----------------------------------------------
    public IReadOnlyList<Credential> Credentials { get; } =
    [
        new("Microsoft MVP", ".NET and Web Development",
            "https://mvp.microsoft.com/en-US/MVP/profile/74f49478-532e-4f60-abc7-6c98a795b521"),
        new(".NET Foundation", "Board member",
            "https://dotnetfoundation.org/about/board-of-directors"),
        new("Apress author", "Software Architecture Made Simple (2026)"),
    ];

    // --- 7. The book -------------------------------------------------
    public string BookTitle => "Software Architecture Made Simple";
    public string BookSubtitle => "A 'Simplicity-First' Approach to Software in the Age of Complexity";
    public string BookCoverSrc => "/images/book-cover.jpg";
    public string BookCoverDownload => "/media-kit/book-cover-hires.jpg";
    public string BookDescription =>
        "Software Architecture Made Simple is a practical guide for developers, architects, and tech leaders who want systems people can understand, change, and trust. It covers where complexity comes from, what it costs, modular monoliths over microservice sprawl, scaling, legacy modernization, the link between simple software and green software, and how to use AI with a human in the loop. Published by Apress in 2026, 703 pages, in softcover and eBook.";

    // ISBNs and links match the ones already published on the home page.
    public IReadOnlyList<Isbn> Isbns { get; } =
    [
        new("Softcover", "979-8-8688-2775-4"),
        new("eBook", "979-8-8688-2776-1"),
    ];
    public string ApressUrl => "https://link.springer.com/book/10.1007/979-8-8688-2776-1";
    public string AmazonUrl => "https://a.co/d/02Ohqcuv";

    // --- 8. Interview questions --------------------------------------
    public IReadOnlyList<string> InterviewQuestions { get; } =
    [
        "What is the 2 AM Test, and why did you build the book around it?",
        "Where does most unnecessary complexity in software come from?",
        "How can an engineering leader put a dollar figure on architectural complexity?",
        "When do microservices make sense, and when are they a mistake?",
        "What is the Half-Rule of Simplicity?",
        "Why do smart teams keep choosing complex designs?",
        "How does simpler software lead to lower cloud costs and lower carbon emissions?",
        "How should teams use AI coding tools without making their systems harder to understand?",
        "What is the first thing you look at when you assess an existing system?",
        "What is one change a team can make this week to cut complexity?",
    ];

    // --- 9. Free booklet ---------------------------------------------
    public string BookletTitle => "The Economics of Software Architecture";
    public string BookletDescription =>
        "A free collection of essays on what architecture decisions cost and how to make the case for simpler systems.";
    public string BookletHref => "/docs/Economics_of_Software_Architecture_Digital_V2.pdf";

    public void OnGet()
    {
    }

    // htmx: GET /media-kit?handler=Talk&slug=... returns the modal body.
    public IActionResult OnGetTalk(string slug)
    {
        var talk = Talks.FirstOrDefault(t => t.Slug == slug);
        return talk is null ? NotFound() : Partial("_TalkDetail", talk);
    }
}
