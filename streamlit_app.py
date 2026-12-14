"""Tyler Connolly — personal site, written as a small chronicle.

Run locally:  streamlit run streamlit_app.py
Edit words in content.py; this file is layout only.
"""

from html import escape
from pathlib import Path

import streamlit as st

import content as c

st.set_page_config(page_title=f"{c.NAME} · A chronicle of builds", page_icon="📜", layout="centered")

HERE = Path(__file__).parent
NUMERALS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

# ---------------------------------------------------------------- style
PARCHMENT = """
:root{
  --page:#F3EBD8; --page-2:#EADFC5; --ink:#2A2119; --faded:#6B5D4C; --rule:#C9B892;
  --gold:#A27C2E; --green:#33503F; --red:#7C2F26; --vignette:rgba(120,90,40,.10);
}
"""
LAMPLIGHT = """
:root{
  --page:#1B1612; --page-2:#251E18; --ink:#EADFC6; --faded:#B3A488; --rule:#4A3D2F;
  --gold:#D6AE56; --green:#9DBB9F; --red:#D9826F; --vignette:rgba(0,0,0,.45);
}
"""

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap');

html, body, .stApp, [data-testid="stAppViewContainer"]{
  background:var(--page) !important; color:var(--ink);
}
.stApp{
  background-image:radial-gradient(ellipse at center, transparent 55%, var(--vignette) 100%) !important;
  background-attachment:fixed !important;
}
header[data-testid="stHeader"], #MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"]{display:none !important}
.block-container{max-width:820px !important; padding-top:2.2rem !important; padding-bottom:4rem !important}

.stApp, .stApp p, .stApp li, .stApp label, .stMarkdown{
  font-family:"EB Garamond", Georgia, serif; color:var(--ink);
}
.stApp p, .stApp li{font-size:1.14rem; line-height:1.6}
a{color:var(--green) !important; text-decoration:none; border-bottom:1px solid var(--rule)}
a:hover{border-bottom-color:var(--gold)}

.stApp p.kicker{font-family:Cinzel, serif; letter-spacing:.22em; text-transform:uppercase; font-size:.78rem; color:var(--gold) !important; margin:0}
.name{font-family:Cinzel, serif; font-weight:600; font-size:clamp(2.4rem, 6.5vw, 3.7rem); line-height:1.05; margin:.35rem 0 .2rem; color:var(--ink); letter-spacing:.01em}
.role{font-size:1.28rem; color:var(--faded); margin:0; font-style:italic}
.route{font-family:Cinzel, serif; font-size:.82rem; letter-spacing:.08em; color:var(--faded); margin:.9rem 0 0}

.ornament{display:flex; align-items:center; gap:14px; margin:2.2rem 0 1.6rem; color:var(--gold)}
.ornament::before, .ornament::after{content:""; flex:1; height:1px; background:linear-gradient(90deg, transparent, var(--rule), transparent)}
.ornament svg{width:46px; height:14px; flex:none}

.stApp p.lead{font-family:"EB Garamond", serif; font-size:clamp(1.6rem, 3.6vw, 2.15rem) !important; line-height:1.22 !important; margin:0; font-weight:500}
.stApp p.lead::first-letter{font-family:Cinzel, serif; font-size:1.6em; line-height:1; color:var(--red); margin-right:.04em}
.stApp p.sub{color:var(--faded) !important; margin:1rem 0 0 !important; clear:both}
.stApp ul.proof{display:grid; grid-template-columns:repeat(2,1fr); gap:18px; margin:1.6rem 0 0; padding:0 !important; list-style:none}
.proof li{font-size:1rem !important; color:var(--faded); line-height:1.4 !important; border-top:1px solid var(--rule); padding-top:.6rem}
.proof b{display:block; color:var(--ink); font-family:Cinzel, serif; font-weight:600; font-size:.95rem; letter-spacing:.02em}

.now{background:var(--page-2); border:1px solid var(--rule); border-radius:3px; padding:.9rem 1.1rem; margin:1.6rem 0 0; font-size:1.05rem}
.stApp .now b{font-family:Cinzel, serif; font-size:.78rem; letter-spacing:.16em; text-transform:uppercase; color:var(--gold); display:block; margin-bottom:.2rem}

nav.toc{display:flex; flex-wrap:wrap; gap:.4rem 1.6rem; margin:1.5rem 0 0}
nav.toc a{font-family:Cinzel, serif; font-size:.85rem; letter-spacing:.06em; border:0; color:var(--ink) !important}
nav.toc a span{color:var(--red); margin-right:.35rem}
nav.toc a:hover{color:var(--green) !important}

h2.part{font-family:Cinzel, serif; font-weight:600; font-size:1.55rem; margin:0 0 .3rem; color:var(--ink); letter-spacing:.02em; scroll-margin-top:24px}
h2.part span{color:var(--red); margin-right:.5rem}
.stApp p.partnote{color:var(--faded) !important; font-style:italic; margin:0 0 1.2rem !important}

.mapwrap{overflow-x:auto; -webkit-overflow-scrolling:touch}
.map{width:100%; height:auto; display:block; margin:.4rem 0 1.4rem}
.map .ink{stroke:var(--ink); fill:none}
.map .faint{stroke:var(--faded); fill:none}
.map .road{stroke:var(--red); fill:none; stroke-width:2.2; stroke-dasharray:1 0}
.map .home{stroke:var(--faded); fill:none; stroke-width:1.6; stroke-dasharray:5 6}
.map .water{stroke:var(--green); fill:none; stroke-width:1.4; opacity:.7}
.map .dot{fill:var(--page); stroke:var(--red); stroke-width:2}
.map .town{fill:var(--red)}
.map text{font-family:Cinzel, serif; fill:var(--ink); font-size:13px; letter-spacing:.06em}
.map text.small{font-family:"EB Garamond", serif; font-style:italic; fill:var(--faded); font-size:13px; letter-spacing:0}
.map .frame{stroke:var(--rule); fill:none}
.figwrap{overflow-x:auto; -webkit-overflow-scrolling:touch}
.map .box{stroke:var(--rule); fill:var(--page-2); stroke-width:1}
.map .arrow{stroke:var(--faded); fill:none; stroke-width:1.2}
.map .ok{stroke:var(--green)} .map .bad{stroke:var(--red)}
.stApp p.platecap{font-style:italic; color:var(--faded) !important; font-size:.95rem !important; text-align:center; margin:.1rem 0 .6rem !important}
[data-testid="stVideo"] video{border:1px solid var(--rule); padding:5px; background:var(--page-2); border-radius:2px}

.chapter{border-top:1px solid var(--rule); padding:1.2rem 0 .3rem}
.chapter .row{display:flex; justify-content:space-between; gap:1rem; align-items:baseline; flex-wrap:wrap}
.stApp .chapter span.num{font-family:Cinzel, serif; font-size:.78rem; letter-spacing:.2em; color:var(--gold); text-transform:uppercase}
.stApp .chapter span.status{font-family:Cinzel, serif; font-size:.74rem; letter-spacing:.12em; text-transform:uppercase; color:var(--faded)}
.chapter span.status::before{content:"\\25C6"; margin-right:.4rem}
.stApp .chapter span.status.done{color:var(--green)}
.stApp .chapter span.status.road{color:var(--red)}
.stApp .chapter span.status.daily{color:var(--gold)}
.chapter h3{font-family:"EB Garamond", serif; font-weight:600; font-size:1.55rem; line-height:1.2; margin:.25rem 0 .3rem; color:var(--ink)}
.stApp .chapter p{margin:0 !important; color:var(--faded) !important}
.stApp .chapter span.when{font-style:italic; font-size:1rem}
.stApp ul.stack{display:flex; flex-wrap:wrap; gap:6px; margin:.8rem 0 .2rem; padding:0 !important; list-style:none}
.stack li{font-size:.92rem !important; line-height:1.3 !important; padding:2px 10px; border:1px solid var(--rule); border-radius:2px; color:var(--faded)}

[data-testid="stExpander"] details{border:0 !important; background:transparent !important}
[data-testid="stExpander"] summary{padding:.35rem 0 !important; background:transparent !important}
[data-testid="stExpander"] summary:hover p{color:var(--gold) !important}
[data-testid="stExpander"] summary p{font-family:Cinzel, serif !important; font-size:.8rem !important; letter-spacing:.12em; text-transform:uppercase; color:var(--green) !important}
[data-testid="stExpander"] summary svg{color:var(--green) !important}
[data-testid="stExpanderDetails"]{padding:0 0 .6rem !important}

[data-testid="stImage"] img{border:1px solid var(--rule); padding:5px; background:var(--page-2); border-radius:2px}
[data-testid="stImageCaption"], [data-testid="caption"]{font-family:"EB Garamond", serif !important; font-style:italic; color:var(--faded) !important; font-size:.95rem !important; text-align:center}
.ledger{display:grid; grid-template-columns:1fr 1fr; gap:0 36px}
.ledger div{border-top:1px solid var(--rule); padding:.8rem 0 .9rem}
.ledger h4{font-family:Cinzel, serif; font-weight:600; font-size:.92rem; letter-spacing:.06em; margin:0 0 .25rem; color:var(--ink)}
.stApp .ledger p{margin:0 !important; font-size:1.05rem !important; color:var(--faded) !important}

.about p{margin:0 0 1rem !important}
dl.facts{margin:.4rem 0 0; border-left:2px solid var(--gold); padding-left:1rem}
dl.facts dt{font-family:Cinzel, serif; font-size:.78rem; letter-spacing:.14em; text-transform:uppercase; color:var(--gold); margin-top:.7rem}
dl.facts dd{margin:.1rem 0 0; font-size:1.05rem; color:var(--faded) !important}

.stButton button, .stLinkButton a, .stDownloadButton button{
  font-family:Cinzel, serif !important; letter-spacing:.06em; border-radius:2px !important;
  background:transparent !important; color:var(--ink) !important; border:1px solid var(--rule) !important;
}
.stLinkButton a:hover, .stDownloadButton button:hover{border-color:var(--gold) !important; color:var(--green) !important}
.stLinkButton a p, .stDownloadButton button p{font-family:Cinzel, serif !important; font-size:.85rem !important}

[data-testid="stToggle"] label p, .stCheckbox label p{font-family:Cinzel, serif !important; font-size:.78rem !important; letter-spacing:.12em; text-transform:uppercase; color:var(--faded) !important}

.stApp p.colophon{text-align:center; color:var(--faded); font-style:italic; font-size:1rem; margin-top:2.6rem}

@media (max-width:640px){
  .stApp ul.proof{grid-template-columns:1fr}
  .ledger{grid-template-columns:1fr}
  .mapwrap .map, .figwrap .map{min-width:640px}
  .mapwrap::after{content:"Swipe to see the whole map"; display:block; font-style:italic; color:var(--faded); font-size:.9rem; margin-top:-.8rem}
  .figwrap::after{content:"Swipe to see the whole drawing"; display:block; font-style:italic; color:var(--faded); font-size:.9rem}
  .block-container{padding-left:1.1rem !important; padding-right:1.1rem !important}
}
"""

ORNAMENT = (
    '<div class="ornament"><svg viewBox="0 0 46 14" aria-hidden="true">'
    '<path d="M2 7h12M32 7h12" stroke="currentColor" stroke-width="1"/>'
    '<path d="M23 1l6 6-6 6-6-6z" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    '<circle cx="23" cy="7" r="1.6" fill="currentColor"/></svg></div>'
)

# An original hand-inked map of Tyler's own road: Austin up to Fayetteville and home again.
MAP_SVG = """
<div class="mapwrap"><svg class="map" viewBox="0 0 800 310" role="img" aria-label="Hand-drawn map of the road from Austin to Fayetteville and back, with each project marked along the way">
  <rect class="frame" x="6" y="6" width="788" height="298" rx="2" stroke-width="1"/>
  <rect class="frame" x="12" y="12" width="776" height="286" rx="1" stroke-width=".6"/>

  <!-- compass -->
  <g transform="translate(62 66)">
    <circle class="faint" r="22" stroke-width=".8"/>
    <path class="ink" d="M0-28 L5 0 L0 28 L-5 0Z" stroke-width="1"/>
    <path class="ink" d="M-28 0 L0 4 L28 0 L0-4Z" stroke-width=".7"/>
    <text x="0" y="-33" text-anchor="middle" style="font-size:11px">N</text>
  </g>

  <!-- hills of the Ozarks -->
  <g class="ink" stroke-width="1.1">
    <path d="M612 52 l14-20 l14 20"/><path d="M634 56 l16-26 l16 26"/><path d="M660 50 l12-17 l12 17"/>
    <path d="M700 60 l14-21 l14 21"/><path d="M724 64 l11-15 l11 15"/>
    <path d="M622 47 l6-4" stroke-width=".6"/><path d="M644 49 l7-6" stroke-width=".6"/>
  </g>
  <text class="small" x="652" y="24">the Ozarks</text>

  <!-- a river crossing the land -->
  <path class="water" d="M330 14 C340 50 300 70 330 110 S390 150 370 200 S400 270 430 298"/>
  <path class="water" d="M336 14 C346 50 306 70 336 110 S396 150 376 200 S406 270 436 298" stroke-width=".6"/>

  <!-- scattered trees -->
  <g class="faint" stroke-width=".9">
    <circle cx="180" cy="120" r="5"/><path d="M180 125v6"/>
    <circle cx="196" cy="110" r="4"/><path d="M196 114v5"/>
    <circle cx="520" cy="250" r="5"/><path d="M520 255v6"/>
    <circle cx="536" cy="262" r="4"/><path d="M536 266v5"/>
    <circle cx="740" cy="200" r="5"/><path d="M740 205v6"/>
    <circle cx="250" cy="70" r="4"/><path d="M250 74v5"/>
  </g>

  <!-- the road out -->
  <path class="road" d="M110 240 C190 250 220 190 290 195 S420 230 470 172 S560 96 652 92"/>
  <!-- the road home, still to be walked -->
  <path class="home" d="M652 92 C740 140 660 262 470 272 S200 286 110 240"/>

  <!-- towns -->
  <circle class="town" cx="110" cy="240" r="6"/>
  <text x="66" y="270">Austin</text>
  <circle class="town" cx="652" cy="92" r="6"/>
  <text x="600" y="76">Fayetteville</text>

  <!-- waystations -->
  <circle class="dot" cx="290" cy="195" r="5"/>
  <text class="small" x="226" y="178">{s0}</text>
  <circle class="dot" cx="470" cy="172" r="5"/>
  <text class="small" x="484" y="184">{s1}</text>
  <circle class="dot" cx="560" cy="112" r="5"/>
  <text class="small" x="476" y="100">{s2}</text>
  <circle class="dot" cx="698" cy="128" r="5"/>
  <text class="small" x="692" y="156" text-anchor="end">{s3}</text>

  <text class="small" x="462" y="292">the road home, and what comes next</text>
</svg></div>
"""


def runner_svg() -> str:
    """The agent-runner drawing for chapter II. Labels come from content.py."""
    xs = [10, 210, 410, 610]
    out = [f'<div class="figwrap"><svg class="map" viewBox="0 0 800 216" role="img" aria-label="{escape(c.RUNNER_LABEL)}">']
    for i, (x, (title, note)) in enumerate(zip(xs, c.RUNNER_STEPS)):
        out.append(f'<rect class="box" x="{x}" y="16" width="180" height="66" rx="2"/>')
        out.append(f'<text x="{x + 90}" y="45" text-anchor="middle">{escape(title)}</text>')
        out.append(f'<text class="small" x="{x + 90}" y="65" text-anchor="middle">{escape(note)}</text>')
        if i:
            out.append(f'<path class="arrow" d="M{x - 20} 49 H{x - 3} M{x - 9} 44 l6 5 l-6 5"/>')
    out.append('<path class="arrow" d="M700 82 V112 M500 112 H700 M500 112 V136 M700 112 V136"/>')
    out.append('<path class="arrow" d="M495 130 l5 6 l5 -6 M695 130 l5 6 l5 -6"/>')
    for x, kind, (title, note) in zip((410, 610), ("ok", "bad"), c.RUNNER_OUTCOMES):
        out.append(f'<rect class="box {kind}" x="{x}" y="138" width="180" height="66" rx="2"/>')
        out.append(f'<text x="{x + 90}" y="167" text-anchor="middle">{escape(title)}</text>')
        out.append(f'<text class="small" x="{x + 90}" y="187" text-anchor="middle">{escape(note)}</text>')
    out.append("</svg></div>")
    return "\n".join(out)


def html(s: str) -> None:
    st.html(s)


def svg(s: str) -> None:
    """st.html strips SVG, so drawings go through markdown. Flatten lines so nothing reads as a code block."""
    st.markdown("".join(line.strip() for line in s.splitlines()), unsafe_allow_html=True)


def part(n: int, anchor: str, title: str, note: str) -> None:
    html(
        f'<h2 class="part" id="{anchor}"><span>{NUMERALS[n]}.</span>{escape(title)}</h2>'
        f'<p class="partnote">{escape(note)}</p>'
    )


# ---------------------------------------------------------------- page
lamp = st.session_state.get("lamp", False)
html(f"<style>{LAMPLIGHT if lamp else PARCHMENT}{BASE_CSS}</style>")

top_l, top_r = st.columns([3, 1], vertical_alignment="center")
with top_l:
    html(f'<p class="kicker">{escape(c.KICKER)}</p>')
with top_r:
    st.toggle("Lamplight", key="lamp", help="Read by candle: a darker page for the evening")

html(
    f'<h1 class="name">{escape(c.NAME)}</h1>'
    f'<p class="role">{escape(c.ROLE)}</p>'
    f'<p class="route">{escape(c.ROUTE)}</p>'
    '<nav class="toc" aria-label="Contents">'
    '<a href="#road"><span>I.</span>The Road So Far</a>'
    '<a href="#workshop"><span>II.</span>The Workshop</a>'
    '<a href="#author"><span>III.</span>Of the Author</a>'
    '<a href="#word"><span>IV.</span>Send Word</a>'
    "</nav>"
)

svg(ORNAMENT)
proof = "".join(f"<li><b>{escape(a)}</b>{escape(b)}</li>" for a, b in c.PROOF)
html(
    f'<p class="lead">{escape(c.LEAD)}</p>'
    f'<p class="sub">{escape(c.SUB)}</p>'
    f'<ul class="proof">{proof}</ul>'
    f'<div class="now"><b>Where I am now</b>{escape(c.NOW)}</div>'
)

# I. The road so far
svg(ORNAMENT)
part(0, "road", "The Road So Far", "Each stop on the map is a chapter below.")
svg(MAP_SVG.format(**{f"s{i}": escape(t) for i, t in enumerate(c.MAP_STOPS)}))

for i, ch in enumerate(c.CHAPTERS):
    stack = "".join(f"<li>{escape(s)}</li>" for s in ch["stack"])
    html(
        '<div class="chapter">'
        f'<div class="row"><span class="num">Chapter {NUMERALS[i]}</span>'
        f'<span class="status {ch["status"]}">{c.STATUS[ch["status"]]}</span></div>'
        f'<h3>{escape(ch["title"])}</h3>'
        f'<p>{escape(ch["summary"])} <span class="when">({escape(ch["when"])})</span></p>'
        f'<ul class="stack">{stack}</ul>'
        "</div>"
    )
    plates = [(HERE / "assets" / f, cap) for f, cap in ch.get("images", []) if (HERE / "assets" / f).exists()]
    if plates:
        st.image(str(plates[0][0]), caption=f"Plate {NUMERALS[i]}. {plates[0][1]}", width="stretch")
        rest = plates[1:]
        if rest:
            for col, (f, cap) in zip(st.columns(len(rest)), rest):
                col.image(str(f), caption=cap, width="stretch")
    if ch.get("video") and (HERE / "assets" / ch["video"][0]).exists():
        st.video(str(HERE / "assets" / ch["video"][0]))
        html(f'<p class="platecap">{escape(ch["video"][1])}</p>')
    if ch.get("diagram") == "runner":
        svg(runner_svg())
        html(f'<p class="platecap">{escape(c.RUNNER_CAPTION)}</p>')
    # Finished outputs, shown side by side (a chapter's "outputs" entry in content.py)
    outputs = [(HERE / "assets" / f, cap) for f, cap in ch.get("outputs", []) if (HERE / "assets" / f).exists()]
    if outputs:
        for col, (f, cap) in zip(st.columns(len(outputs), gap="medium"), outputs):
            col.image(str(f), caption=cap, width="stretch")
        if ch.get("outputs_note"):
            html(f'<p class="platecap">{escape(ch["outputs_note"])}</p>')
    with st.expander("Read the chapter"):
        st.markdown("\n".join(f"- {p}" for p in ch["points"]))
        if ch["links"]:
            st.markdown(" · ".join(f"[{t}]({u})" for t, u in ch["links"]))

# II. The workshop
svg(ORNAMENT)
part(1, "workshop", "The Workshop", "Tools I reach for, and what I build with them.")
ledger = "".join(f"<div><h4>{escape(a)}</h4><p>{escape(b)}</p></div>" for a, b in c.WORKSHOP)
html(f'<div class="ledger">{ledger}</div>')

# III. Of the author
svg(ORNAMENT)
part(2, "author", "Of the Author", "A short account.")
left, right = st.columns([3, 2], gap="large")
with left:
    html('<div class="about">' + "".join(f"<p>{escape(p)}</p>" for p in c.ABOUT) + "</div>")
with right:
    facts = "".join(f"<dt>{escape(a)}</dt><dd>{escape(b)}</dd>" for a, b in c.FACTS)
    html(f'<dl class="facts">{facts}</dl>')

# IV. Send word
svg(ORNAMENT)
part(3, "word", "Send Word", "Letters, ravens and pull requests all welcome.")
html(f'<p>Write to <a href="mailto:{c.EMAIL}">{escape(c.EMAIL)}</a>.</p>')
b1, b2, b3 = st.columns(3)
b1.link_button("GitHub", c.GITHUB, width="stretch")
b2.link_button("LinkedIn", c.LINKEDIN, width="stretch")
resume = HERE / c.RESUME_FILE
if resume.exists():
    b3.download_button("Resume (PDF)", resume.read_bytes(), file_name="Tyler-Connolly-Resume.pdf",
                       mime="application/pdf", width="stretch")
else:
    b3.link_button("Email me", f"mailto:{c.EMAIL}", width="stretch")

html(f'<p class="colophon">Set down in Fayetteville, 2026. The road continues.</p>')
