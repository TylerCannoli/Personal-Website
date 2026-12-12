# Tyler Connolly — A Chronicle of Builds

My personal site, built with [Streamlit](https://streamlit.io). It's written like an old travel journal: an ink-drawn map of my own road (Austin → Fayetteville → Austin) with each project as a stop along it (P.A.C.E., my Claude agent workflows, my Linux infrastructure lab and the Rhett Turn Her game), plus chapters, a workshop of tools, and a "Lamplight" switch that turns the page dark for evening reading.

**Live site:** https://tylercannoli-personal-website-streamlit-app-jafhsa.streamlit.app/

## Run it locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Edit the words

Everything you read on the page lives in `content.py`: the projects (chapters), the stops on the map, skills, about text and links. To show screenshots under a chapter, put them in `assets/` and list them in that chapter's `images`. `streamlit_app.py` is only layout and style.

To add a resume, put `resume.pdf` next to `streamlit_app.py`. A "Resume (PDF)" download button replaces "Email me" automatically.

## Deploy (free)

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. Click **Create app** → choose this repo, branch `main`, main file `streamlit_app.py`.
3. Under **App URL**, pick a custom subdomain (for example `tylerconnolly.streamlit.app`) and deploy.

## Files

| File | What it is |
|---|---|
| `streamlit_app.py` | Page layout, styles, and the hand-drawn map (inline SVG) |
| `content.py` | All text, links and map stops |
| `assets/` | Game screenshots shown as plates under a chapter, and the game's 85-second reel |
| `.streamlit/config.toml` | Base theme colors |
| `requirements.txt` | Python dependencies |
| `resume.pdf` | The resume behind the "Resume (PDF)" button, built from `tools/resume.html` |

The theme is an homage in mood only. All artwork, the map and the writing are original.
