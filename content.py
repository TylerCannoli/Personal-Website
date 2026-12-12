"""All the words on the site live here, so you can edit them without touching layout code."""

NAME = "Tyler Connolly"
ROLE = "AI engineer. I build agent systems and the infrastructure under them."
KICKER = "A chronicle of builds"
ROUTE = "Austin → Fayetteville → Austin. There, and back again."

NOW = (
    "Shipping Job Bunny v1 and finishing an AI-built game for my December capstone. "
    "Graduating December 2026, open to roles starting January."
)

LEAD = "I build AI agents that actually ship, and the data systems they run on."
SUB = (
    "Multi-agent applications on the Claude API, Azure data infrastructure, machine learning "
    "models and SAP S/4HANA configuration. Information Systems at the University of Arkansas, "
    "looking for AI engineering and forward deployed engineering work."
)

PROOF = [
    ("3,000,000 rows", "migrated from Teradata to Azure SQL"),
    ("Orchestrator + workers", "Claude Opus directing Sonnet agents over MCP"),
    ("FI · MM · SD", "SAP S/4HANA configured across four company codes"),
]

# status: "done" | "road" | "course"
CHAPTERS = [
    {
        "title": "P.A.C.E. — Predictive Accessorial Cost Engine",
        "status": "done",
        "when": "Capstone, 2026",
        "summary": "Freight logistics analytics platform that predicts accessorial shipping costs. "
        "I owned the models' data and the whole Azure side.",
        "points": [
            "XGBoost and Random Forest regression to forecast accessorial costs; K-Means for shipment "
            "segmentation; Isolation Forest for anomaly detection.",
            "Provisioned and ran Azure SQL, firewall rules, resource groups and teammate access for a "
            "four-person team.",
            "Migrated 3 million rows from Teradata and generated CTGAN synthetic training data so "
            "confidential records never left the client.",
            "Added an LLM (Groq API) step that maps incoming columns to the schema without sending raw data out.",
            "Deployed to Streamlit Cloud; led the final client presentation and live demo.",
        ],
        "stack": ["Python", "Streamlit", "Azure SQL", "XGBoost", "scikit-learn", "CTGAN", "Groq API"],
        "links": [("Code on GitHub", "https://github.com/TylerCannoli/Accessorial_Cost_Detection_Engine")],
    },
    {
        "title": "Job Bunny",
        "status": "road",
        "when": "Personal, 2026",
        "summary": "Desktop AI companion that finds and verifies job listings and drafts application "
        "answers. A Claude Opus orchestrator hands work to Sonnet agents.",
        "points": [
            "Tauri + React + TypeScript desktop app with a SQLite store and a TypeScript backend.",
            "Orchestrator/worker pattern: Opus plans and verifies, Sonnet workers scrape, check and draft.",
            "Tools exposed over the Model Context Protocol so other AI clients can call them.",
            "Treats every job posting as untrusted input: scraped content is isolated, tools get "
            "least-privilege permissions, and nothing is submitted without a human clicking approve.",
        ],
        "stack": ["Tauri", "React", "TypeScript", "SQLite", "Claude API", "MCP"],
        "links": [("Code on GitHub", "https://github.com/TylerCannoli/Job-bunny")],
    },
    {
        "title": "An AI-produced 3D mystery game",
        "status": "road",
        "when": "Capstone, 2026",
        "summary": "An investigative mystery in a plague-struck Mediterranean city, built by a pipeline "
        "of Claude agents acting as developer, art director and storyboarder. Documented as a film.",
        "points": [
            "An orchestrator model directs agents that write code, generate assets and storyboard "
            "scenes inside a game engine; I act as producer and co-writer.",
            "Scope: four in-game days, twelve locations, twenty named characters.",
            "The deliverable is a documentary on the production process, presented to faculty as a "
            "model for AI-run creative production.",
        ],
        "stack": ["Game engine", "Claude agents", "AI asset tools"],
        "links": [],
    },
    {
        "title": "SAP S/4HANA business process integration",
        "status": "course",
        "when": "ERP course, 2026",
        "summary": "Configured Financial Accounting, Materials Management and Sales & Distribution for "
        "a simulated food manufacturer across four company codes.",
        "points": [
            "Organizational structure, business partners, customer and vendor master data, shipping "
            "points, reconciliation accounts.",
            "Separately, ran data analysis and reporting for a five-person team through an ERPsim "
            "Manufacturing simulation.",
        ],
        "stack": ["SAP S/4HANA", "FI", "MM", "SD", "ERPsim"],
        "links": [],
    },
]

STATUS = {
    "done": "Finished",
    "road": "On the road",
    "course": "Coursework",
}

WORKSHOP = [
    ("AI and agents", "Claude API, Claude Code, orchestrator/worker multi-agent design, Model Context "
     "Protocol, Skyvern browser automation, Groq API, prompt and skill authoring."),
    ("Languages", "Python (main), TypeScript, JavaScript, SQL, C#."),
    ("Data and ML", "XGBoost, Random Forest, K-Means, Isolation Forest, CTGAN synthetic data, pandas."),
    ("Cloud and databases", "Microsoft Azure, Azure SQL, Supabase/Postgres, SQLite, Teradata, Streamlit Cloud."),
    ("Web and apps", "Next.js, React, Tailwind, Tauri, ASP.NET Core, Streamlit, Three.js."),
    ("Enterprise", "SAP S/4HANA FI, MM and SD configuration; ERPsim."),
]

ABOUT = [
    "I'm finishing a B.S. in Information Systems at the University of Arkansas's Walton College, "
    "with a concentration in emerging technologies. Most of what I've learned that matters, I learned "
    "by building: a freight analytics platform on Azure, agent systems on the Claude API, and an SAP "
    "configuration from an empty client.",
    "I like working at the seam between a messy real system and a new tool, which is why forward "
    "deployed and AI engineering roles are the target. Outside work I build PCs, print and fly drone "
    "frames, and write.",
    "Based in Fayetteville, AR until December; Austin, TX after. Open to relocation and remote.",
]

FACTS = [
    ("Education", "B.S. Information Systems, Emerging Technologies, University of Arkansas, December 2026"),
    ("Working toward", "Azure Fundamentals (AZ-900), Anthropic Academy MCP and API courses, CompTIA Security+"),
    ("Currently", "Sales associate at Kohl's while finishing the degree"),
]

EMAIL = "connolly.joshua.tyler@gmail.com"
GITHUB = "https://github.com/TylerCannoli"
LINKEDIN = "https://linkedin.com/in/tyler-connolly-43baa9249"
# Drop a resume.pdf next to streamlit_app.py and the download button appears on its own.
RESUME_FILE = "resume.pdf"
