"""All the words on the site live here, so you can edit them without touching layout code."""

NAME = "Tyler Connolly"
ROLE = "AI engineer. I build agent systems and the infrastructure under them."
KICKER = "A chronicle of builds"
ROUTE = "Austin → Fayetteville → Austin. There, and back again."

NOW = (
    "Graduating from the University of Arkansas in December 2026 and open to AI engineering, "
    "forward deployed and infrastructure roles starting January."
)

LEAD = "I build things with AI agents, then make them run on their own."
SUB = (
    "A first-person shooter built with Claude Code, a freight risk model on Azure, agents that work "
    "my inbox before I wake up, and the Linux underneath all of it."
)

PROOF = [
    ("Godot 4 · GDScript", "a cyberpunk shooter with a custom time-slow ability"),
    ("3,000,000 rows", "moved from Teradata into Azure SQL for P.A.C.E."),
    ("3 agents, every morning", "scheduled Claude Code runs with logs and failure alerts"),
    ("Debian 13 + Rocky 9", "hardened by an Ansible role, tested with Molecule"),
]

# status: "done" | "road" | "daily"
# images: (file in assets/, caption) pairs, shown as plates under the chapter
CHAPTERS = [
    {
        "title": "P.A.C.E. — Predictive Accessorial Cost Engine",
        "status": "done",
        "when": "Team capstone, 2026",
        "summary": "Predicts the risk and type of an accessorial charge for a freight shipment before "
        "it's dispatched, so logistics teams stop paying for costs they could have seen coming.",
        "points": [
            "Give it a USDOT number or a batch of shipments and it returns a risk score, a predicted "
            "charge type (detention, safety surcharge, compliance fee and more) and a risk label.",
            "The team's model is an FT-Transformer for tabular data, enriched with live FMCSA carrier "
            "data, federal freight indicators, diesel prices and weather.",
            "My part was the data and the cloud: I provisioned and ran Azure SQL, managed firewall "
            "rules and teammate access, and migrated 3 million rows from Teradata.",
            "Generated CTGAN synthetic training data so confidential client records never had to leave.",
            "Built reporting and prediction pages in Streamlit on top of the database, using XGBoost, "
            "Random Forest, K-Means and Isolation Forest, and wired in the Groq API for "
            "privacy-preserving column mapping.",
            "Deployed the Streamlit app and led the final client presentation and live demo.",
        ],
        "stack": ["Python", "PyTorch", "XGBoost", "Streamlit", "Azure SQL", "Teradata", "CTGAN", "Groq API",
                  "GitHub Actions"],
        # The demo at accessorialcostdetectionengine.streamlit.app asked visitors to sign in on 2026-12-12,
        # so its link is off the page. Put ("Live demo", url) back here once the app is public again.
        "links": [
            ("Team repo", "https://github.com/Spring-ISYS-2026-Alpha-Team/Accessorial_Cost_Detection_Engine"),
        ],
        "images": [],
    },
    {
        "title": "Claude agent workflows",
        "status": "daily",
        "when": "Personal, since October 2026",
        "summary": "Agents that run on their own every morning on an always-on PC, plus a version-controlled "
        "Claude Code setup with my own skills and a read-only assistant.",
        "points": [
            "Three scheduled agents: a morning digest that triages Gmail and school Outlook and drafts "
            "replies, a job scout that scores new postings against my profile, and an AI radar that "
            "picks the useful items from Hacker News, GitHub Trending and Hugging Face. Each lands in "
            "my inbox before 6 AM.",
            "One shared bash runner assembles each prompt, logs every run, and emails an alert if an "
            "agent reports FAILED, times out or forgets its status line. The last-run marker only "
            "moves after a success, so nothing gets skipped. Every agent has its own schedule, "
            "timeout and allowed-tool list.",
            "Plain scripts fetch the data first, so agents reason over clean input instead of scraping. "
            "Agents leave notes for their own next run.",
            "Hermes, my Claude Code configuration in git: skills for meeting prep, lecture notes from "
            "captions, a \"what did I miss\" catch-up and Blackboard deadlines, plus a subagent whose "
            "tool allowlist is reads only, so it can draft but never send.",
            "Safety rules ship with every prompt: no secrets in the repo, no destructive commands, and "
            "nothing goes out in my name without a manual approval step.",
        ],
        "stack": ["Claude Code", "Bash", "Node.js", "Python", "Playwright MCP", "Task Scheduler", "MCP"],
        "links": [],  # both repos stay private (Tyler's call, 2026-12-12); the diagram stands in for them
        "images": [],
        "diagram": "runner",
        # (file in assets/, caption): finished outputs shown side by side under the diagram
        "outputs": [
            ("morning-brief-nov19.jpg", "Morning brief, Thursday, November 19"),
            ("morning-brief-dec9.jpg", "Morning brief, Wednesday, December 9"),
        ],
        "outputs_note": "Two finished morning briefs, written and published by a scheduled Claude run before 6 AM. "
        "Inbox and calendar items are redacted; the news, the AI fact and the credits are as delivered. "
        "Use the expand button on an image to see it full size.",
    },
    {
        "title": "Linux, learned by building",
        "status": "road",
        "when": "Ongoing",
        "summary": "Everything above runs on Linux. This is the platform work I practiced along the way, "
        "collected in iac-platform-lab: a small, tested on-prem infrastructure platform.",
        "points": [
            "An Ansible baseline role that hardens Debian 13 and Rocky Linux 9: SSH limits and a login "
            "banner, an nftables firewall that drops by default, auditd rules, automatic security "
            "updates and a service account for rootless containers.",
            "Molecule tests prove the role converges, is idempotent (a second run changes nothing) and "
            "actually passes its checks, plus a Python compliance checker that reports per distro.",
            "Pinned and latest update tracks for open-source chip-design tools, built as rootless Podman "
            "images and compared against known-good results, with GitHub issues opened on regressions.",
            "A PostgreSQL and Grafana pipeline started with one script under Docker or Podman, with "
            "random passwords generated on first run and dashboards verified through Grafana's API.",
            "OpenTofu for Proxmox provisioning, and day-to-day work in WSL Ubuntu: bash with set -euo "
            "pipefail, cron and scheduled tasks, tmux, systemctl and journalctl, SSH keys over passwords.",
        ],
        "stack": ["Ansible", "Molecule", "nftables", "Podman", "OpenTofu", "PostgreSQL", "Grafana", "Bash"],
        "links": [("iac-platform-lab on GitHub", "https://github.com/TylerCannoli/iac-platform-lab")],
        "images": [],
    },
    {
        "title": "Rhett Turn Her",
        "status": "road",
        "when": "Solo Godot game, fall 2026. Playable start to finish, and still growing",
        "summary": "A first-person cyberpunk shooter. Rhett is a retired assassin with cyberware, and "
        "his signature ability, Surge, slows the world to a tenth of its speed while he keeps moving.",
        "points": [
            "Built alone in Godot 4 with GDScript and Jolt physics, with Claude Code as my pair programmer. "
            "Every system gets a written spec before it gets code, and locked story and design choices "
            "live in a dated decisions log.",
            "Surge runs the player on its own clock: hold the right mouse button and the world drops to "
            "about 0.1× while Rhett moves near full speed, on a four-second meter that kills refill.",
            "A neon wireframe look where the edge lines are real geometry, so they glow and reflect in "
            "wet streets. Levels run from a park chase through an alley, a night market, a plaza, a "
            "hotel penthouse and a club.",
            "Automated gdUnit4 test suites and headless checks run from Linux; screenshots and "
            "benchmarks are captured on the Windows build with an RTX GPU.",
            "Characters and props were made with Blender driven by scripts, character animation comes "
            "from Mixamo, and some of the music was generated with Gemini. A devlog tracks every bug "
            "and decision for the documentary about how it was made.",
        ],
        "stack": ["Godot 4", "GDScript", "Jolt", "Blender", "Mixamo", "gdUnit4", "Claude Code", "WSL"],
        "links": [("Code on GitHub", "https://github.com/TylerCannoli/Return-Game")],
        "images": [
            ("rhett-night-market.jpg", "The Night Market, in game"),
            ("rhett-club-surge.jpg", "The club"),
            ("rhett-character.jpg", "A character test in the alley"),
        ],
        # (file in assets/, caption): a short video shown under the plates
        "video": ("rhett-sizzle.mp4", "The reel: the game in motion and how it was built, in 85 seconds"),
    },
]

STATUS = {
    "done": "Finished",
    "road": "On the road",
    "daily": "Runs every day",
}

# The agent-runner diagram under chapter II: four steps left to right, then the two ways a run can end.
RUNNER_LABEL = "How one morning run works: the scheduler starts the runner, scripts fetch the data, the agent reports a status, and a failure sends an alert"
RUNNER_STEPS = [
    ("Task Scheduler", "5:00, 5:20 and 5:40 AM"),
    ("run-agent.sh", "builds the prompt, logs the run"),
    ("Fetch scripts", "clean input before the agent"),
    ("Claude Code", "ends with a status line"),
]
RUNNER_OUTCOMES = [
    ("Status OK", "the last-run marker moves"),
    ("Failed or silent", "an alert email goes out"),
]
RUNNER_CAPTION = "How one morning run works"

# The map's stops, in the order they appear along the road. Keep these short.
MAP_STOPS = ["P.A.C.E.", "agent workflows", "the Linux lab", "Rhett Turn Her"]

WORKSHOP = [
    ("AI and agents", "Claude API and Claude Code, skills and subagents, Model Context Protocol, "
     "scheduled headless agents, Playwright browser automation."),
    ("Linux and infrastructure", "Debian, Rocky Linux and Ubuntu on WSL; Ansible, Molecule, OpenTofu, "
     "Podman and Docker, nftables, systemd, GitHub Actions."),
    ("Data and ML", "Python, pandas, PyTorch, scikit-learn, XGBoost, CTGAN synthetic data, PostgreSQL, "
     "Grafana, Tableau."),
    ("Cloud and databases", "Microsoft Azure and Azure SQL (resources, firewall rules, user access), "
     "Teradata, Streamlit Cloud, REST and OData APIs."),
    ("Games and 3D", "Godot 4 and GDScript, shaders, Blender scripting, gdUnit4."),
    ("Languages", "Python (main), Bash, SQL, GDScript, TypeScript and JavaScript, C#."),
]

ABOUT = [
    "I'm finishing a B.S. in Information Systems at the University of Arkansas's Walton College, "
    "with a concentration in emerging technologies. Most of what I know, I learned by building it "
    "with an AI agent beside me and then making it hold up: tests, logs, rollbacks, and rules about "
    "what an agent may never do on its own.",
    "I like working at the seam between a messy real system and a new tool, which is why AI "
    "engineering, forward deployed and infrastructure roles are the target. Outside work I build "
    "PCs, print and fly drone frames, and write.",
    "Based in Fayetteville, AR until December; Austin, TX after. Open to relocation and remote.",
]

FACTS = [
    ("Education", "B.S. Information Systems, Emerging Technologies, University of Arkansas, December 2026. "
     "Study abroad in Florence, Italy, summer 2024"),
    ("Certified", "Microsoft Excel"),
    ("Working toward", "CompTIA Security+, Azure Fundamentals (AZ-900), Anthropic Academy MCP and API courses"),
]

EMAIL = "connolly.joshua.tyler@gmail.com"
GITHUB = "https://github.com/TylerCannoli"
LINKEDIN = "https://www.linkedin.com/in/tyler-connolly-43baa9249/"
# Drop a resume.pdf next to streamlit_app.py and the download button appears on its own.
RESUME_FILE = "resume.pdf"
