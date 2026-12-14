# Sources for the site's content

Checked 2026-12-12. Each claim on the page comes from one of these.

## P.A.C.E.
- Team repo: https://github.com/Spring-ISYS-2026-Alpha-Team/Accessorial_Cost_Detection_Engine (Tyler's fork is `TylerCannoli/Accessorial_Cost_Detection_Engine`)
  - README: what it outputs (risk score, charge type, per-class probabilities, risk label); the FT-Transformer; enrichment from FMCSA, FRED, EIA and weather; CTGAN; Azure SQL; GitHub Actions CI.
  - Live demo: https://accessorialcostdetectionengine.streamlit.app (on 2026-12-12 it redirected to a Streamlit sign-in page, "You do not have access to this app or it does not exist", so it is not linked from the site)
- Tyler's own role, from what he told Claude: provisioned and ran Azure SQL, firewall rules and teammate access; migrated 3M rows from Teradata; generated CTGAN synthetic data; deployed to Streamlit Cloud; led the final presentation and demo.

- Tyler's resume (pasted 2026-12-12): the Streamlit reporting and prediction pages (XGBoost, Random Forest, K-Means, Isolation Forest) and the Groq API column mapping.

## Resume (`resume.pdf`)
- Rewritten on 2026-12-12 from the resume Tyler pasted (a version tailored to a physical-security job), retargeted to AI engineering, forward deployed and infrastructure roles. Work history, education, study abroad, the Excel certification, the P.A.C.E. and agent bullets and the ERPsim result come from that paste; the Linux lab and game bullets come from the sources below. The SAP configuration project and the ERPsim project were cut to fit one page (both remain in the skills lines).

## Claude agent workflows (private repos)
- Tyler's resume (pasted 2026-12-12): the agents started in October 2026, deliver by email before 6 AM, and each has its own schedule, timeout and allowed-tool list.
- `TylerCannoli/agent-workflows` README: the three agents and their 5:00, 5:20 and 5:40 AM schedules, the `run-agent.sh` runner, `STATUS: OK | PARTIAL | FAILED`, `[Agent Alert]` emails, the last-run marker, `pre_run`/`post_success` hooks, `REMEMBER:` notes, Playwright MCP, and `schedule.sh` registering Windows Task Scheduler jobs.
- The runner drawing under the chapter uses only the facts above: the three start times, the runner, fetch-first scripts, the status line, the last-run marker and the alert email.
- Planning chat: shared safety rules (no secrets, no destructive commands, a manual approval step before anything is sent).
- `TylerCannoli/hermes` README: Claude Code config linked into `~/.claude/`; the skills meeting-prep, lecture-digest, catchup and blackboard; a subagent with a reads-only tool allowlist ("never sends").

- Morning brief images (`assets/morning-brief-nov19.jpg`, `assets/morning-brief-dec9.jpg`): re-rendered on 2026-12-14 from Tyler's own "Morning Brief" artifacts of Nov 19 and Dec 9, 2026 (published by a scheduled Claude run at about 5:50 AM). News, fact and credits sections are as delivered; inbox and calendar items are redacted with neutral placeholder text under grey bars.

## Linux, learned by building
- `TylerCannoli/iac-platform-lab` (public, README says work in progress):
  - `ansible/roles/baseline/`: SSH limits and a banner, an nftables default-drop firewall, auditd rules, auto-updates (`20auto-upgrades`, `dnf-automatic`), the `svc-platform` user with subuid ranges for rootless containers; `vars/Debian.yml` and `vars/RedHat.yml`.
  - `molecule/default/`: converge, idempotence and verify (`.github/workflows/baseline.yml`); `compliance/check_baseline.py`.
  - `eda/`: debian13 and rocky9 tracks, each pinned and latest; Podman Containerfiles; `run_checks.py` against `expected.json`; `open_regression_issues.sh`.
  - `pipeline/`: compose with PostgreSQL and Grafana, `demo.sh` (`set -euo pipefail`, random passwords in a git-ignored `.env`, Docker or Podman), `verify_grafana.py`.
  - `.github/workflows/opentofu.yml`: `tofu fmt` and `validate`.
- Everyday Linux (WSL Ubuntu, tmux, cron and scheduled tasks, systemctl and journalctl, SSH keys): from the agent-workflows setup and the Ozark IC interview prep chats.

## Rhett Turn Her
- `TylerCannoli/Return-Game` (public; in Godot the project is still named "first-go"):
  - `CLAUDE.md`: Godot 4.7.2, GDScript, Jolt; the level route from the park through the club; gdUnit4 tests; headless checks in WSL; Windows build for screenshots.
  - `DECISIONS.md` #2, #20 and #23: Surge (world ~0.1×, player ~0.9×, ~4 s meter, kills refill, right mouse button).
  - `docs/devlog.md`: neon edge lines are real geometry, so they glow and reflect in wet floors.
  - Plates in `assets/` are from `docs/screenshots/`: `market-wet-asphalt-ingame.png`, `2026-11-02-club-surge.png`, `2026-11-02-angular-clean-action.png`.
- Tyler, 2026-12-12: he built the game alone; Mixamo supplied the character animation; Gemini generated the music for the prologue and some other areas; the game is still being worked on but is in a fully working state.
- `assets/rhett-sizzle.mp4`: the 85-second sizzle reel, cut on 2026-12-12 from Tyler's own screen recordings of the game plus scenery captures and Blender turntables (`Game-documentary` repo, `blender/assemble.py`).
- `docs/reference/game-screenshot-candidates.jpg` shows nine more screenshots that would work as replacements.
