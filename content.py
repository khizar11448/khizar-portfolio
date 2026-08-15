"""
Site content, kept out of templates so copy can change without touching HTML.
"""

NAME = "Khizar Younas"
CLAIM = (
    "I build the reliable backend infrastructure that makes AI features "
    "actually production-ready — not just demos."
)
EMAIL = "khizaryounas777@gmail.com"
GITHUB = "https://github.com/khizar11448"
LINKEDIN = "https://www.linkedin.com/in/khizar-younas-7b5106345"

NAV = [
    {"label": "~/", "href": "index.html"},
    {"label": "~/work", "href": "work.html"},
    {"label": "~/about", "href": "about.html"},
    {"label": "~/contact", "href": "contact.html"},
]

HOME = {
    "name": NAME,
    "claim": CLAIM,
    "status": "BS Computer Science, UCP Lahore — backend AI engineering intern at Fly Rank.",
    "email": EMAIL,
    "github": GITHUB,
    "linkedin": LINKEDIN,
}

CASES = [
    {
        "slug": "fly-rank",
        "title": "Fly Rank — LLM-backed summarization endpoint",
        "one_liner": "A FastAPI endpoint that turns a raw LLM call into something you can actually run in production.",
        "role": "Backend AI Engineering Intern",
        "context": "Fly Rank internship, backend track",
        "stack": ["FastAPI", "Python", "Groq API", "SQL cache", "Docker"],
        "problem": (
            "A summarization endpoint that just calls an LLM API and returns the result works fine in a demo "
            "and falls over in production: the provider times out or errors, the same document gets summarized "
            "twice at full cost, and nobody can see where the token budget is going."
        ),
        "approach": (
            "Built the endpoint around a provider seam — an abstraction layer between the route and the actual "
            "LLM call — so the provider (Groq today) can be swapped without touching endpoint logic. Added "
            "immediate retry on failure rather than exponential backoff, since the assignment's latency budget "
            "didn't allow long backoff windows. Added a database-backed response cache (not in-memory, so it "
            "survives a restart) keyed on the input, which cut repeat-call cost and latency on duplicate "
            "requests. Every call logs token usage so cost is visible per-request, not just as a monthly bill."
        ),
        "outcome": (
            "A summarization endpoint where a provider outage, a duplicate request, or a runaway cost are all "
            "things the system already accounts for, not things that show up as an incident later."
        ),
        "link": None,
    },
    {
        "slug": "ai-ids",
        "title": "AI-IDS — Graph-based intrusion detection for mobile privacy",
        "one_liner": "An Android app that watches what your apps actually do with their permissions, not just what they ask for.",
        "role": "Final Year Project (BS Computer Science)",
        "context": "University of Central Punjab, Faculty of IT",
        "stack": ["Kotlin", "Jetpack Compose", "FastAPI", "MongoDB", "Redis", "NetworkX", "PyTorch Geometric", "Docker"],
        "problem": (
            "App permission systems tell you what an app can access, not what it does with that access over "
            "time. A flashlight app requesting contacts is a visible red flag; a pattern of quiet, individually "
            "reasonable permission uses that adds up to a privacy problem is not."
        ),
        "approach": (
            "Built \"Graph-Based AI Intrusion Detection System (AI-IDS) for Mobile Privacy Mediation\": an "
            "Android app (Kotlin, Jetpack Compose) that monitors runtime app permission behavior and models it "
            "as a graph — apps, permissions, and access patterns as nodes and edges — so a Graph Neural Network "
            "can learn what normal behavior looks like and flag what doesn't. The backend (FastAPI, MongoDB for "
            "storage, Redis for fast lookups) processes behavior graphs with NetworkX and runs inference with "
            "PyTorch Geometric, containerized with Docker."
        ),
        "outcome": (
            "A working proof-of-concept that flags anomalous permission-usage patterns a static permission list "
            "can't see. Defended with full FYP documentation: proposal, defence slides, and a defence prep guide."
        ),
        "link": None,
    },
    {
        "slug": "hisab-kitaab",
        "title": "Hisab Kitaab — bookkeeping system for a steel mill",
        "one_liner": "Real business software for a real business: income, expenses, invoicing, and inventory in one place.",
        "role": "Independent build",
        "context": "Family business — steel mill",
        "stack": ["React", "FastAPI", "JWT auth", "SQL"],
        "problem": (
            "A steel mill running its books by hand or in scattered spreadsheets has no single place to see "
            "income vs. expenses, outstanding invoices, or what's actually left in inventory."
        ),
        "approach": (
            "Built a full hisab kitaab (bookkeeping) system: a FastAPI backend with JWT authentication and "
            "endpoints for inventory, customers, invoices, expenses, and a dashboard view, backing a React "
            "frontend. Rather than running frontend and backend as two separate services, the backend serves "
            "the built frontend directly — one process, one port, one thing to deploy and keep running instead "
            "of two."
        ),
        "outcome": (
            "A single deployable system covering income/expense tracking, invoicing and payments, inventory, "
            "and reporting — built for a business that actually needs it, not a portfolio-only demo."
        ),
        "link": None,
    },
    {
        "slug": "nova",
        "title": "Nova — AI call agent for a local business",
        "one_liner": "A chatbot a real small business could put in front of real customers, not a chat-widget toy.",
        "role": "Independent build",
        "context": "Pak Sewing Machine (local business)",
        "stack": ["FastAPI", "Groq (Llama 3.3 70B)", "HTML/JS", "ngrok"],
        "problem": (
            "A small local business needs a way to answer customer questions around the clock without hiring "
            "someone to sit by the phone — but most off-the-shelf chatbot tools are either too generic to be "
            "useful or too expensive to justify for a business this size."
        ),
        "approach": (
            "Built \"Nova\" end to end: a FastAPI backend calling Groq's Llama 3.3 70B model, a custom HTML/JS "
            "chat UI (no framework overhead for a single-purpose tool), and ngrok for a public-facing URL "
            "without needing full production hosting for a first version."
        ),
        "outcome": (
            "A complete, working chatbot system for a real business, pushed and versioned at "
            "github.com/khizar11448/ai-call-agent — the shape a small business's first AI assistant should "
            "actually take."
        ),
        "link": "https://github.com/khizar11448/ai-call-agent",
    },
]

WORK = {
    "name": NAME,
    "cases": CASES,
}

ABOUT = {
    "name": NAME,
    "bio": (
        "I'm a BS Computer Science student at the University of Central Punjab (UCP), Faculty of "
        "Information Technology, in Lahore, Pakistan. I work on the backend side of AI products — the "
        "part that has to actually hold up once a demo becomes something people depend on: API design, "
        "caching, retries, cost tracking, auth, the infrastructure work that doesn't show up in a screenshot "
        "but decides whether the product survives contact with real usage."
    ),
    "current": (
        "Currently a backend AI engineering intern at Fly Rank, building FastAPI services that integrate "
        "LLM APIs. Previously interned at DecodeLabs AI."
    ),
    "coursework": [
        "Probability & Statistics — hypothesis testing, regression, a full applied project",
        "Discrete Mathematics — formal logic, rules of inference",
        "Computer Networks — subnetting, routing protocols, TCP congestion control",
        "Theory of Automata — DFAs, CFGs, PDAs, Turing Machines",
        "AI/ML — genetic algorithms applied to TSP and 8-Queens",
        "Compiler Design — grammars, parse trees, derivations",
    ],
    "stack": ["Python", "FastAPI", "React", "Kotlin", "PyTorch", "Docker", "MongoDB", "Redis", "SQL"],
}

CONTACT = {
    "name": NAME,
    "email": EMAIL,
    "github": GITHUB,
    "linkedin": LINKEDIN,
}
