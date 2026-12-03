using Microsoft.AspNetCore.Mvc.RazorPages;

namespace SimplicityFirst.Pages;

// ====================================================================
// MEDIA KIT CONTENT
// All copy for /media-kit lives in this file. Edit the values below;
// the page markup (MediaKit.cshtml) only renders them.
//
// Anything in [TODO: ...] is a placeholder waiting for real content.
// Anything with IsDraft = true was drafted for you to review; set it
// to false once you've confirmed the wording and the badge disappears.
// ====================================================================

public record Bio(string Label, string Text);
public record Headshot(string PreviewSrc, string DownloadHref, string Alt, string Caption);
public record Talk(string Title, string Abstract, IReadOnlyList<string> Formats, bool IsDraft);
public record Offer(string Name, string Summary);
public record Credential(string Title, string Detail);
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
            "Chris Woodruff, known as Woody, is the author of Software Architecture Made Simple (Apress, 2026) and the founder of Simplicity-First. He helps engineering leaders price architectural complexity before they agree to it. He is a Microsoft MVP and a .NET Foundation board member, and he lives in West Michigan."),
        new("100 words",
            "Chris Woodruff, known as Woody, is the author of Software Architecture Made Simple (Apress, 2026) and the founder of Simplicity-First, a consulting practice in West Michigan. His argument is short: complexity has a price, and the person who pays it is rarely the person who chose it. He works with CTOs and engineering directors to make that price visible while a different choice is still cheap. The book gives teams three filters: the 2 AM Test, the Half-Rule, and Primary Path First. Woody is a Microsoft MVP and a .NET Foundation board member. He speaks at NDC, VSLive, KCDC, and CodeMash."),
        new("200 words",
            "Chris Woodruff, known as Woody, is the author of Software Architecture Made Simple (Apress, 2026) and the founder of Simplicity-First, a consulting practice in West Michigan.\n\n" +
            "The book started with the worst system he ever built. As a senior architect at a K-12 analytics company, he drew a reporting platform with eleven boxes on the diagram, and he could defend every one. It shipped three months late and over budget. He left shortly before it went live, and the outage came later, during fall enrollment count week, when school districts lock in the counts their funding depends on. Other people paid for his diagram. He has worked on that gap ever since.\n\n" +
            "Today Woody helps CTOs and engineering leaders put a number on complexity before they approve it. His Total Cost of Architecture model covers five costs, from the cloud invoice to the roadmap work that never happens. His three filters (the 2 AM Test, the Half-Rule, and Primary Path First) give a team something to run in a design review.\n\n" +
            "He is a Microsoft MVP and sits on the .NET Foundation board, and he served on the boards of INETA and PASS before that. He speaks at NDC, VSLive, KCDC, and CodeMash."),
    ];

    // --- 3. Headshots ------------------------------------------------
    // Placeholder files live in wwwroot/media-kit/. Replace them, and
    // update the paths here if the file names or extensions change.
    public IReadOnlyList<Headshot> Headshots { get; } =
    [
        new("/media-kit/headshot-1.png", "/media-kit/headshot-1-hires.png",
            "Placeholder for headshot 1 of Chris Woodruff",
            "[TODO: headshot 1, replace placeholder files]"),
        new("/media-kit/headshot-2.png", "/media-kit/headshot-2-hires.png",
            "Placeholder for headshot 2 of Chris Woodruff",
            "[TODO: headshot 2, replace placeholder files]"),
    ];

    // --- 4. Speaking -------------------------------------------------
    public IReadOnlyList<Talk> Talks { get; } =
    [
        new("The Architecture Tax: Pricing the Complexity You Already Pay For",
            "Every extra service, layer, and dependency costs your team time, money, and sleep. This talk shows how to put a number on that cost and decide which complexity is worth keeping.",
            ["Keynote", "45-minute session", "Half-day workshop"], IsDraft: true),
        new("The 2 AM Test: Designing Systems a Tired Engineer Can Fix",
            "If a stressed engineer cannot trace and fix a problem quickly, the system is not simple yet. This talk walks through the 2 AM Test, the Half-Rule, and Primary Path First as filters for everyday design decisions.",
            ["Keynote", "45-minute session", "Half-day workshop"], IsDraft: true),
        new("Modular Monoliths Over Microservice Sprawl",
            "Many teams adopt microservices before they have the problems microservices solve. This talk shows how to build a modular monolith with clear seams, and how to tell when splitting out a service will pay off.",
            ["Keynote", "45-minute session", "Half-day workshop"], IsDraft: true),
        new("AI With a Human in the Loop: Simplify, Don't Hide",
            "AI tools can generate complexity faster than any team can review it. This talk shows how to point AI-assisted work at clarity, with review habits that keep the system understandable.",
            ["Keynote", "45-minute session", "Half-day workshop"], IsDraft: true),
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
        new("Microsoft MVP", ".NET and Web Development"),
        new(".NET Foundation", "Board member"),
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
}
