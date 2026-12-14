# CLAUDE.md

Guidance for Claude Code working in this repo. Read this first, then `content.py`, then `streamlit_app.py`.

## What this is
Tyler Connolly's personal portfolio site, built in **Streamlit** (Python). It's written as an old travel journal, "A chronicle of builds", with a quiet Lord of the Rings mood and no props. Tyler's own trip (Austin → Fayetteville → Austin, "there, and back again") is drawn as an ink map, each project is a stop on that map and a chapter below it, and a **Lamplight** switch turns the page dark.

Audience: hiring managers for AI engineering, forward deployed engineering and infrastructure roles. It needs to read as a serious portfolio first and themed second.

## Files
| Path | What it is |
|---|---|
| `streamlit_app.py` | Layout, all CSS, the ornament and the map SVG. No prose lives here. |
| `content.py` | **Every word on the page**: hero, four chapters, map stops, skills, about, contact. Edit text here only. |
| `assets/` | Game screenshots shown as "plates" under a chapter (JPEG, ≤1200 px wide), `rhett-sizzle.mp4`, the 85-second reel (720p, 27 MB) shown under the game's plates, and `morning-brief-*.jpg`, two finished morning briefs shown under the agent-runner drawing. |
| `.streamlit/config.toml` | Base theme (parchment colors) and headless server setting. |
| `requirements.txt` | `streamlit>=1.40`. Built and tested on Streamlit 1.68. |
| `resume.pdf` | The public one-page resume behind the "Resume (PDF)" button. Built from `tools/resume.html` with `python tools/build_resume.py`. |
| `tools/screenshot.py` | Playwright check: desktop, phone and Lamplight screenshots plus page errors. |
| `docs/reference/` | Screenshots of the approved design (parchment, Lamplight, mobile) and the game screenshot sheet. **Match these.** |
| `docs/SOURCES.md` | Where every fact on the page came from. Check it before changing a claim. |

## Run and check
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py            # http://localhost:8501
python tools/screenshot.py                # after any visual change; look at the images
```
- **Restart Streamlit after editing `content.py`.** Streamlit reruns the main script on save, but an imported module stays cached, and you get `AttributeError: module 'content' has no attribute ...`.
- `docs/reference/_check/` is scratch output; don't commit it.

## The theme rules (Tyler approved these; keep them)
1. **Subtle, not over the top.** The mood comes from paper, ink, serif type, roman numerals, a hand-drawn map and journal wording. No costumes, no fantasy clip art, no swords or rings.
2. **Nothing copyrighted from the books or films.** Don't add quotes, poems or song lines (not even one line, for example the famous "wander" line or the ring verse), Tengwar or Elvish script, film stills, logos, or the Tolkien fonts. Fan-made "Elvish" fonts also count. Short allusions in our own words are fine: "There, and back again", "The Road So Far", "Send Word", "Letters, ravens and pull requests all welcome", "The road continues".
3. **All artwork is original.** The map is our own SVG of Tyler's real road, not Middle-earth. Keep it that way.
4. **Content first.** Every themed label must still say plainly what the section is.

### Section names
- Hero: kicker "A chronicle of builds", then name, role and route line.
- **I. The Road So Far** has the map plus chapters I–IV (projects).
- **II. The Workshop** has skills, laid out as a two-column ledger.
- **III. Of the Author** is the about section, with a facts sidebar.
- **IV. Send Word** is contact: an email line, then GitHub, LinkedIn, and Resume or Email buttons.
- Chapter statuses are Finished (green), On the road (red) and Runs every day (gold).
- The colophon reads "Set down in Fayetteville, 2026. The road continues."

## Design tokens
Colors are CSS variables. `PARCHMENT` and `LAMPLIGHT` in `streamlit_app.py` each define the full set, and the toggle swaps which one is injected.

| Token | Parchment | Lamplight | Used for |
|---|---|---|---|
| `--page` | `#F3EBD8` | `#1B1612` | background |
| `--page-2` | `#EADFC5` | `#251E18` | "Where I am now" box, image mats |
| `--ink` | `#2A2119` | `#EADFC6` | main text |
| `--faded` | `#6B5D4C` | `#B3A488` | secondary text, captions |
| `--rule` | `#C9B892` | `#4A3D2F` | lines, borders, chips |
| `--gold` | `#A27C2E` | `#D6AE56` | kicker, chapter numbers, ornament |
| `--green` | `#33503F` | `#9DBB9F` | links, "Read the chapter", Finished |
| `--red` | `#7C2F26` | `#D9826F` | numerals, drop cap, the road, On the road |

- **Type:** headings and small caps use **Cinzel** (Google Fonts) with letter-spacing; body text uses **EB Garamond**, with Georgia as the fallback. Both load with `@import` at the top of `BASE_CSS`.
- **Layout:** a single centered column with `max-width: 820px`. Streamlit's header, menu, toolbar and footer are hidden.
- **Ornament:** a small diamond between two fading rules, which separates every section.
- **Lead line:** the first letter is a red Cinzel initial at 1.6em, inline (not floated; floating broke the next block).
- **Mobile (≤640px):** the proof grid and ledger go to one column, and the map gets `min-width: 640px` inside a horizontal scroller with a "Swipe to see the whole map" hint.

## The map (`MAP_SVG` in `streamlit_app.py`)
- `viewBox="0 0 800 310"` with a double frame, compass at top-left, hills labeled "the Ozarks" at top-right, a two-line river, and scattered trees.
- The solid red road goes out from **Austin (110,240)** to **Fayetteville (652,92)**. The dashed faded road home loops back and is labeled "the road home, and what comes next".
- The four stops `{s0}`–`{s3}` are filled from `content.MAP_STOPS`, in chapter order. Stops 0–2 sit on the outbound road at (290,195), (470,172) and (560,112). Stop 3 (the newest work) sits on the road home at (698,128), with its label right-aligned at x=692 so it doesn't cross the dashed line.
- Colors come from CSS classes (`.road`, `.home`, `.water`, `.dot`, `.town`, `.ink`, `.faint`), so Lamplight recolors the map automatically.
- If you add or reorder chapters, update `MAP_STOPS` and check that no label hits a line (`python tools/screenshot.py`).

## Streamlit gotchas we already hit
- **`st.html` strips `<svg>`.** Text and CSS go through `st.html`. Drawings go through the `svg()` helper, which uses `st.markdown(..., unsafe_allow_html=True)` and flattens every line, because indented lines would become markdown code blocks.
- **Each `st.html` call is its own block**, so a float or margin doesn't carry into the next call.
- **Don't set `font-family` on every `span`.** Streamlit draws the expander arrow with a Material Symbols icon font. Overriding spans printed the literal text `_arrow_right`.
- **Specificity:** Streamlit styles `.stApp p`. Our rules use `.stApp p.lead`, `.stApp ul.proof` and similar, with `!important` where Streamlit sets the same property.
- **Expanders:** the summary needs `background: transparent !important`, or it shows a light bar in Lamplight.
- **Lamplight** is an `st.toggle` with `key="lamp"`. It's read from `st.session_state` at the top of the script so the right palette loads before anything renders.
- **Resume:** if `resume.pdf` sits next to `streamlit_app.py`, the third Send Word button becomes a download button. Otherwise it's "Email me".
- Images and buttons use `width="stretch"`; Streamlit 1.68 warns that `use_container_width` is deprecated.
- This PC has no system Python. The project's own environment is `.venv` (made with `uv`): `.venv/Scripts/python.exe -m streamlit run streamlit_app.py`.

## Content: the four chapters (in this order, which matches the map)
1. **P.A.C.E., the Predictive Accessorial Cost Engine** (Finished). A team capstone. Tyler's own credit is the Azure SQL setup, firewall rules and access, the 3M-row Teradata migration, CTGAN synthetic data, the Streamlit deploy, and leading the client demo. The model description (an FT-Transformer plus live FMCSA, FRED, EIA and weather data) comes from the team README, so don't claim the model as Tyler's solo work. Links: the team repo only. The live demo (accessorialcostdetectionengine.streamlit.app) asked visitors to sign in when checked on 2026-12-12, so its link was taken off the page; put it back in `content.py` if the app is made public again.
2. **Claude agent workflows** (Runs every day). Covers the `agent-workflows` repo (morning-digest, job-scout and ai-radar on Windows Task Scheduler, the shared `run-agent.sh` runner, STATUS lines, failure-alert emails) and `hermes` (Claude Code config, four skills, a read-only subagent). **Both repos are private and stay private (Tyler's call, 2026-12-12), so there are no links.** A drawing of one morning run (`runner_svg()` in `streamlit_app.py`, labels in `content.RUNNER_*`) stands in for them, followed by two finished morning briefs (the chapter's `outputs` in `content.py`). Those are re-rendered from Tyler's Nov 19 and Dec 9 brief artifacts with every inbox and calendar item replaced by grey bars; the real private text is not in the images or the repo. Keep any new example redacted the same way: no names of employers, people, salaries, addresses or email links.
3. **Linux, learned by building** (On the road; the repo README says work in progress). Covers `iac-platform-lab`: the Ansible baseline role for Debian 13 and Rocky 9 (SSH, nftables, auditd, auto-updates, a rootless-container service user), Molecule tests, pinned and latest chip-design tool tracks in rootless Podman, the Postgres and Grafana pipeline, OpenTofu for Proxmox, plus everyday WSL Ubuntu work.
4. **Rhett Turn Her** (On the road: still being worked on, but playable start to finish; built solo). The Godot 4 cyberpunk FPS in the `Return-Game` repo, with three plates and the sizzle reel (a chapter's `video` entry in `content.py`). Surge facts (world at ~0.1×, the player near full speed, a ~4 s meter that kills refill, right mouse button) come from the repo's `DECISIONS.md` #2, #20 and #23.

Deliberately left out (Tyler's call, 2026-12-12): SAP S/4HANA, Job Bunny, the mystery-game capstone, the Kohl's job line. Don't bring them back without asking.

## Contact details on the page
Email `connolly.joshua.tyler@gmail.com`, GitHub `TylerCannoli`, LinkedIn `tyler-connolly-43baa9249`. **Never put his phone number on the site.** It's public. That includes `resume.pdf`: the public copy has no phone number, and `build_resume.py --phone` makes a private copy outside the repo.

## Deploy
Streamlit Community Cloud: share.streamlit.io → Create app → repo `TylerCannoli/personal-website`, branch `main`, file `streamlit_app.py` → choose a custom subdomain. It redeploys on every push to `main`. Live at https://tylercannoli-personal-website-streamlit-app-jafhsa.streamlit.app/ . A plain `curl` of a Streamlit app gets a 303 to a login path even when the app is public; check with a real browser (Playwright) instead.

## Open items
- [x] `resume.pdf` added (2026-12-12). It is built from `tools/resume.html` by `tools/build_resume.py`; edit the HTML, rebuild, and keep it to one page.
- [x] Rhett Turn Her stays "On the road": Tyler says it is still being worked on but fully working (2026-12-12). The sizzle reel is on the page.
- [ ] Location: the resume Tyler pasted on 2026-12-12 said "relocating to Dallas, TX", while the site's route and About text say Austin. The resume on the site says only "open to relocation and remote". Ask Tyler which is right before touching the map.
- [x] `agent-workflows` and `hermes` stay private (2026-12-12).
- [ ] P.A.C.E. live demo: make the Streamlit app public again, then restore its link.
- [x] Deployed to Streamlit Cloud on 2026-12-12: https://tylercannoli-personal-website-streamlit-app-jafhsa.streamlit.app/ (checked signed out: it loads with no errors). The address is the auto-generated one; a shorter custom subdomain can be set in the app settings on share.streamlit.io.
- [x] A diagram for the agent runner (2026-12-12).
- [ ] Optional: a P.A.C.E. dashboard screenshot as a plate (needs the demo to be reachable, or a screenshot from Tyler).

## Working rules
- Commit as Tyler with his no-reply address: `TylerCannoli@users.noreply.github.com`. His personal Gmail must not appear in commit history.
- Keep every claim traceable to `docs/SOURCES.md`. When unsure, ask Tyler rather than inventing numbers.
- After any visual change, run `tools/screenshot.py`, look at all three images, and compare them with `docs/reference/`.
