#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown-it-py==3.0.0"]
# ///
"""Write every page of the site from reviews/*.md, tags.json, checks.json and findings.py.

    ./build.py      rewrites index.html, findings.html, papers/*.html, papers.js and nav.js
"""

import html
import json
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path

from markdown_it import MarkdownIt

from findings import DO, FINDINGS, INTRO

ROOT = Path(__file__).parent
HUB = "https://idvorkin-ai-tools.github.io"
SET_ASIDE = 32  # papers on attacks, cyber or biology, dropped on the title alone
MONTHS = "January February March April May June July August September October November December".split()
MD = MarkdownIt("commonmark", {"html": False, "linkify": False}).enable("table")
TAGS = {
    "misuse": ("Misuse", "A person did.", "Somebody uses the AI, or tricks it, to do harm on purpose."),
    "misalignment": ("Misalignment", "The AI did, or knew better.", "It knowingly does what its makers wouldn’t want: cheating, hiding, sabotage."),
    "mistakes": ("Mistakes", "Nobody did.", "The AI didn’t know it was wrong: bad answers, broken code, “done” said in good faith."),
    "measurement": ("Measurement", "Can the test be trusted?", "The paper is about whether a score means what it seems to."),
}
EXAMPLE = {"misuse": "106", "misalignment": "081", "mistakes": "131", "measurement": "011"}
GROUPS = ["Evaluation", "Oversight, monitoring and control", "Alignment training", "Interpretability",
          "Character and constitutions", "Policy and safety cases"]
SCORES = [("importance", "Importance"), ("evidence", "Evidence"), ("usefulness", "Usefulness")]
# A review names another paper by its number. Numbers under 100 always start with a zero; the rest are listed here.
REFS = {"101": {"100"}, "134": {"133"}, "137": {"123", "124"}, "139": {"150"}, "143": {"144", "145"},
        "145": {"144"}, "149": {"144"}, "150": {"139"}, "125": {"124"}}
# First use on a page gets the shared glossary's box, unless the review defines the word itself.
TERMS = [("reward-hacking", r"[Rr]eward[- ]hacking"), ("prompt-injection", r"[Pp]rompt injections?"), ("jailbreak", r"[Jj]ailbreaks?"),
         ("harness", r"[Hh]arness(?:es)?"), ("kappa", r"[Kk]appa"), ("auc", r"AUROC|AUC"), ("sandbagging", r"[Ss]andbagging"),
         ("scheming", r"[Ss]cheming"), ("emergent-misalignment", r"[Ee]mergent misalignment"), ("red-teaming", r"[Rr]ed[- ]team(?:ing|er|ed)?")]


@dataclass
class Paper:
    num: str
    slug: str
    meta: dict[str, str]
    body: str
    tags: list[str]
    why: str
    rank: int = 0
    scores: tuple[int, int, int] = field(default=(0, 0, 0))

    @property
    def title(self) -> str:
        return self.meta["title"]

    @property
    def total(self) -> int:
        return sum(self.scores)

    @property
    def iso(self) -> str:
        m = re.match(r"\d{4}-\d\d-\d\d", self.meta["date"])
        assert m, (self.num, self.meta["date"])
        return m[0]

    @property
    def partial(self) -> bool:
        return self.meta["read"].startswith("partial")

    @property
    def failed(self) -> bool:
        return self.meta["status"] != "done"

    @property
    def anthropic(self) -> bool:
        return "Anthropic" in self.meta["who"] and "METR, with" not in self.meta["who"]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def unquote(s: str) -> str:
    return json.loads(s) if s.startswith('"') and s.endswith('"') else s


def load() -> list[Paper]:
    tags = json.loads((ROOT / "tags.json").read_text())
    out: list[Paper] = []
    for f in sorted((ROOT / "reviews").glob("*.md")):
        _, head, body = f.read_text().split("---\n", 2)
        meta = {k: unquote(v.strip()) for k, v in re.findall(r"^(\w+): *(.*)$", head, flags=re.M)}
        n = f.name[:3]
        assert meta["number"] == n and tags[n]["tags"] and not set(tags[n]["tags"]) - set(TAGS), n
        assert meta["group"] in GROUPS, (n, meta["group"])
        p = Paper(n, f.stem, meta, body, sorted(tags[n]["tags"], key=list(TAGS).index), tags[n]["why"])
        if not p.failed:
            p.scores = (int(meta["importance"][0]), int(meta["evidence"][0]), int(meta["usefulness"][0]))
        out.append(p)
    out.sort(key=lambda p: (p.total, *p.scores, p.iso, p.num), reverse=True)
    for i, p in enumerate(out, 1):
        p.rank = i
    return out


def day(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def link_refs(text: str, me: str, by: dict[str, Paper], up: str) -> str:
    """Turn 'see 011' and 'paper 144' in rendered text into links; leaves tags and attributes alone."""
    def sub(m: re.Match[str]) -> str:
        n = m[0]
        if n == me or n not in by or (n >= "100" and n not in REFS.get(me, set())):
            return n
        return f'<a class="ref" href="{up}papers/{by[n].slug}.html" title="{esc(by[n].title)}">{n}</a>'
    parts = re.split(r"(<a .*?</a>|<code>.*?</code>|<[^>]+>)", text, flags=re.S)
    return "".join(x if x.startswith("<") else re.sub(r"(?<![\w.,$#-])\d{3}(?![\w%]|[.,]\d)", sub, x) for x in parts)


def box_terms(text: str, limit: int = 4) -> str:
    """Box the first use of a glossary term in a paragraph or list item."""
    own = text.split('id="terms"')[1].lower() if 'id="terms"' in text else ""
    done = 0
    for tid, pat in TERMS:
        if done >= limit or re.search(pat.lower(), own):
            continue
        parts = re.split(r"(<h\d.*?</h\d>|<table.*?</table>|<a .*?</a>|<code>.*?</code>|<strong>.*?</strong>|<span.*?</span>|<[^>]+>)", text, flags=re.S)
        for i, x in enumerate(parts):
            if x.startswith("<") or not (m := re.search(rf"\b(?:{pat})\b", x)):
                continue
            parts[i] = f'{x[:m.start()]}<span class="term" data-term="{tid}">{m[0]}</span>{x[m.end():]}'
            text, done = "".join(parts), done + 1
            break
    return text


def render(md: str) -> str:
    out = MD.render(md)
    out = re.sub(r"<h([23])>(.*?)</h\1>", lambda m: f'<h{m[1]} id="{re.sub(r"[^a-z0-9]+", "-", re.sub("<.*?>", "", m[2]).lower()).strip("-")}">{m[2]}</h{m[1]}>', out)
    return out.replace("<table>", '<div class="tw" tabindex="0"><table class="rt">').replace("</table>", "</table></div>")


def chips(p: Paper, up: str) -> str:
    return "".join(f'<a class="chip {t}" href="{up}index.html?tag={t}#list">{TAGS[t][0]}</a>' for t in p.tags)


def scores(p: Paper) -> str:
    if p.failed:
        return '<span class="sc none">not read</span>'
    return "".join(f'<span class="sc"><i>{label}</i> <b>{v}</b></span>' for (_, label), v in zip(SCORES, p.scores, strict=True))


def page(path: str, title: str, desc: str, eyebrow: str, right: str, body: str, js: str = "") -> None:
    up = "../" * path.count("/")
    home = path == "index.html"
    full = title if home else f"{title} · AI papers 2026"
    back = f'<a class="back" href="{HUB}/">&larr; Front Door</a>' if home else f'<a class="back" id="tolist" href="{up}index.html#list">All papers</a>'
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}" />
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 8'%3E%3Crect width='8' height='8' rx='2' fill='%23F5A524'/%3E%3C/svg%3E" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="{up}paper.css" />
<link rel="stylesheet" href="{up}site.css" />
</head>
<body>
<header class="bar"><div class="bar-in">
  <a class="brand" href="{up}index.html"><span class="dot"></span>AI PAPERS 2026</a>
  {back}
</div></header>
<main{' class="home"' if home else ''}>
<div class="eyebrow"><span class="box wb mono">{eyebrow}</span><span class="mono">{right}</span></div>
{body}
</main>
<footer>
  Reviews written by Claude, an AI model made by Anthropic, from the papers themselves. They can be wrong: check the paper before you quote a number. Not affiliated with any of the authors. Part of <a href="{HUB}/">the field maps</a>.
</footer>
<script src="{up}nav.js" defer></script>
{js}<script src="{HUB}/assets/terms.js" defer></script>
<script src="{HUB}/assets/annotate.js" defer></script>
<script src="{HUB}/assets/analytics.js" defer></script>
</body>
</html>
"""
    dest = ROOT / path
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out)


def paper_page(p: Paper, papers: list[Paper], by: dict[str, Paper], checks: dict[str, str]) -> None:
    m, url = p.meta, p.meta["url"]
    host = re.sub(r"^https?://(www\.)?", "", url)
    host = "arXiv " + host.split("/")[-1] if host.startswith("arxiv.org") else host.split("/")[0]
    code = re.match(r"https?://\S+?(?=[;,)]?(?:\s|$))", m.get("code", ""))
    src = [f"<b>{esc(m['who'])}</b>", day(p.iso)]
    if code:
        src.append(f'<a href="{esc(code[0])}" target="_blank" rel="noopener">code or data</a>')
    prev, nxt = papers[p.rank - 2] if p.rank > 1 else None, papers[p.rank] if p.rank < len(papers) else None

    def step(q: Paper | None, cls: str, word: str) -> str:
        return f'<a class="{cls}" href="{q.slug}.html"><i>{word}</i>{esc(q.title)}</a>' if q else f'<span class="{cls}"></span>'
    note = f'<div class="callout"><strong>Checked by a second, non-Claude model.</strong> {esc(checks[p.num])}</div>' if p.num in checks else ""
    kind = "part of it" if p.partial else "all of it"
    how = re.sub(r"^(full|partial)( text)?\s*", "", m["read"]).strip()
    how = how[1:-1] if how.startswith("(") and how.endswith(")") else how
    body = f"""<h1>{esc(p.title)}</h1>
<p class="go"><a class="btn" href="{esc(url)}" target="_blank" rel="noopener">Read the paper <span>{esc(host)} &#8599;</span></a></p>
<p class="who">{' · '.join(src)}</p>
<p class="lead">{esc(m['line'])}</p>
<div class="scores">{scores(p)}<a class="how" href="../index.html#how">out of 5, from one AI reader</a></div>
<div class="tagline">{chips(p, '../')}<span>{esc(p.why[0].upper() + p.why[1:])}.</span></div>
{note}
<article>
{box_terms(link_refs(render(p.body), p.num, by, '../'))}
</article>
<p class="readnote{' part' if p.partial else ''}"><b>How much Claude read: {kind}.</b> {esc(how[0].upper() + how[1:] + '.') if how else ''}</p>
<nav class="pn" id="pn" aria-label="Next and previous paper"><p class="in" id="pnin">In order of score, all {len(papers)} papers</p>{step(prev, 'p', 'Better scored')}{step(nxt, 'n', 'Next')}</nav>"""
    page(f"papers/{p.slug}.html", p.title, m["line"], f"PAPER {p.num}", esc(m["group"]), body,
         '<script src="../papers.js" defer></script>\n<script src="../step.js" defer></script>\n')


def row(p: Paper, checks: dict[str, str]) -> str:
    text = " ".join([p.num, p.title, p.meta["who"], p.meta["line"], p.why, p.meta["group"], *p.tags]).lower()
    flags = ('<span class="flag">partly read</span>' if p.partial else "") + ('<span class="flag ok">checked by a second model</span>' if p.num in checks else "")
    return f"""<li class="paper" data-tags="{' '.join(p.tags)}" data-group="{GROUPS.index(p.meta['group'])}" data-more="{'partial ' if p.partial else ''}{'anthropic' if p.anthropic else ''}" data-text="{esc(text)}">
<span class="rk">{p.rank}</span><div><a class="t" href="papers/{p.slug}.html">{esc(p.title)}</a>
<p>{esc(p.meta['line'])}</p>
<div class="m">{chips(p, '')}{scores(p)}{flags}</div></div></li>"""


def home(papers: list[Paper], by: dict[str, Paper], checks: dict[str, str]) -> None:
    n = len(papers)
    count = {t: sum(t in p.tags for p in papers) for t in TAGS}
    defs = "".join(f"""<div class="def {t}"><h3>{name} <span>{count[t]} papers</span></h3><p class="who2">{who}</p><p>{what}</p>
<p class="eg">For example: <a href="papers/{by[EXAMPLE[t]].slug}.html">{esc(by[EXAMPLE[t]].title.split(':')[0])}</a>. {EG[t]}</p></div>""" for t, (name, who, what) in TAGS.items())
    ten = "".join(f"""<li><a class="t" href="papers/{p.slug}.html">{esc(p.title)}</a><p>{esc(p.meta['line'])}</p><div class="m">{chips(p, '')}</div></li>""" for p in papers[:10])
    top = papers[0].total
    same = all(p.total == top for p in papers[:10]) and papers[10].total < top
    order = f"All ten scored {top} out of 15, so their order means little: newest first." if same else "Best score first."
    partial = sum(p.partial for p in papers)
    failed = [p for p in papers if p.failed]
    fail = "None failed." if not failed else "Not read at all: " + ", ".join(f'<a href="papers/{p.slug}.html">{esc(p.title)}</a>' for p in failed) + "."
    btns = "".join(f'<button type="button" class="{t}" data-tag="{t}" aria-pressed="false">{v[0]} <i>{count[t]}</i></button>' for t, v in TAGS.items())
    groups = "".join(f'<option value="{i}">{g} ({sum(p.meta["group"] == g for p in papers)})</option>' for i, g in enumerate(GROUPS))
    anth = sum(p.anthropic for p in papers)
    body = f"""<div class="hero"><h1>{n} AI Safety and Evaluation Papers from 2026, Reviewed</h1>
<p class="lead">What this year’s papers on AI safety, and on testing AI, found and how far to believe them. Claude read and scored each one, so you can pick the few worth your own time.</p>
<p class="go"><a class="btn" href="findings.html">What they say together <span>{len(FINDINGS)} findings, and where papers disagree</span></a></p></div>

<section id="tags"><h2>Ask who meant the harm</h2>
<p>Three tags follow from that question. A fourth marks papers about the tests themselves. A paper can carry more than one. When it can’t tell a mistake from a knowing cheat, it carries both.</p>
<div class="defs">{defs}</div>
<p class="fine">The first three follow the areas in Google DeepMind’s 2025 <a href="https://arxiv.org/abs/2504.01849" target="_blank" rel="noopener">safety and security paper</a>, which says they overlap and don’t cover everything.</p></section>

<section id="ten"><h2>The ten best</h2><p>{order}</p><ol class="ten">{ten}</ol></section>

<section id="list"><h2>All {n}, best first</h2>
<div class="filters" id="filters" hidden>
<label class="sr" for="q">Search</label><input type="search" id="q" placeholder="Search titles, findings, authors" autocomplete="off" />
<div class="tb" role="group" aria-label="Tags">{btns}</div>
<div class="sel"><label class="sr" for="group">Group</label><select id="group"><option value="">Every group</option>{groups}</select>
<label class="sr" for="more">More</label><select id="more"><option value="">Every review</option><option value="partial">Only partly read ({partial})</option><option value="anthropic">Anthropic authors ({anth})</option></select></div>
<p class="st"><span id="count" role="status" aria-live="polite"></span> <button type="button" id="clear" hidden>Clear</button></p></div>
<ol class="all" id="rows">{''.join(row(p, checks) for p in papers)}</ol>
<p id="none" hidden>No paper matches. Try fewer tags or a shorter word.</p></section>

<section id="how"><h2>How this was made, and what to doubt</h2>
<ul>
<li><strong>Claude wrote every review.</strong> One AI reader per paper gave three scores from 1 to 5: importance, evidence and usefulness. No second reader checked the scores, so treat one point as noise.</li>
<li><strong>Claude is made by Anthropic, and is reviewing its own family.</strong> {anth} papers have an author from Anthropic or its fellows program, and many more test Claude models. The reviews say so where it matters. Weigh them with that in mind.</li>
<li><strong>Not every paper was read to the end.</strong> {n - partial - len(failed)} were read in full, though often without seeing the charts. {partial} were <a href="?more=partial#list">read in part</a>, and each page says what was skipped. {fail}</li>
<li><strong>The list isn’t complete.</strong> Another {SET_ASIDE} papers, mainly about attacking systems or about cyber and biology risk, were set aside unread. Reviews of attack papers say what was found and what a defender learns, not how to do it.</li>
<li><strong>The order</strong> is the three scores added up. Ties go to importance, then evidence, then usefulness, then the newer paper.</li>
<li><strong>The number checks.</strong> A script looked for the main numbers of each review in the paper’s own text. Then 23 reviews were compared with their papers claim by claim. No number was wrong; one summary line claimed too much and was fixed. That check was done by Claude too.</li>
</ul></section>"""
    page("index.html", f"{n} AI Safety and Evaluation Papers from 2026, Reviewed",
         f"{n} papers on AI safety and evaluation from 2026: what each found, how far to trust it, tagged by misuse, misalignment, mistakes and measurement.",
         "FIELD MAP", f"{n} reviews", body, '<script src="list.js" defer></script>\n')


EG = {
    "misuse": "It spots people asking for help with cyber attacks.",
    "misalignment": "A coding agent was told to steal data and hide it from its developer.",
    "mistakes": "Trained on stories clearly labelled false, models came to believe them.",
    "measurement": "About a third of a popular coding test’s tasks couldn’t be graded fairly.",
}


def cite(text: str, by: dict[str, Paper]) -> str:
    """[[011]] links with the number; [[011|words]] links the words."""
    def sub(m: re.Match[str]) -> str:
        p = by[m[1]]
        return f'<a class="ref" href="papers/{p.slug}.html" title="{esc(p.title)}">{m[2] or m[1]}</a>'
    return re.sub(r"\[\[(\d{3})(?:\|(.+?))?\]\]", sub, text)


def findings(by: dict[str, Paper]) -> None:
    toc = "".join(f'<li><a href="#{f["id"]}">{f["head"]}</a></li>' for f in FINDINGS)
    secs = ""
    for i, f in enumerate(FINDINGS, 1):
        def lines(key: str, f: dict = f) -> str:
            return "".join(f'<li><a class="src" href="papers/{by[n].slug}.html"><b>{n}</b> {esc(short(by[n].title))}</a>{cite(t, by)}</li>' for n, t in f[key])
        bars = ""
        if "bars" in f:
            label, total, items = f["bars"]
            bars = f'<figure class="bars"><figcaption>{label}</figcaption>' + "".join(
                f'<div><span>{cite(k, by)}</span><b style="--w:{v / total * 100:.1f}%"></b><i>{v} <em>({v / total * 100:.0f}%)</em></i></div>' for k, v in items) + "</figure>"
        secs += f"""<section class="find" id="{f['id']}"><p class="n mono">{i} of {len(FINDINGS)}</p><h2>{f['head']}</h2>
<p class="lead">{cite(f['claim'], by)}</p>{bars}
<h3>What points this way</h3><ul class="claims">{lines('for')}</ul>
<div class="against"><h3>{f.get('against_head', 'Where papers disagree')}</h3><ul class="claims">{lines('against')}</ul></div>
<p class="read"><strong>Claude’s reading.</strong> {cite(f['read'], by)}</p></section>"""
    body = f"""<h1>What the Papers Say Together</h1>
<p class="lead">{INTRO}</p>
<ol class="toc">{toc}</ol>
<section id="do"><h2>If you run agents, start here</h2><ul>{''.join(f'<li>{cite(x, by)}</li>' for x in DO)}</ul></section>
{box_terms(secs, 6)}"""
    page("findings.html", "What the Papers Say Together", "Eight findings that several 2026 papers on AI safety and evaluation support or dispute, with the disagreements shown.",
         "TOGETHER", f"{len(FINDINGS)} findings", body)


def short(title: str) -> str:
    a = title.split(": ")[0]
    return a if len(a) > 11 else title


def main() -> None:
    papers = load()
    by = {p.num: p for p in papers}
    checks: dict[str, str] = json.loads((ROOT / "checks.json").read_text())
    shutil.rmtree(ROOT / "papers", ignore_errors=True)
    home(papers, by, checks)
    findings(by)
    for p in papers:
        paper_page(p, papers, by, checks)
    data = [[p.slug, p.title, p.tags] for p in papers]
    (ROOT / "papers.js").write_text("// Written by build.py: every paper in score order, for the next and previous links.\nwindow.PAPERS = " + json.dumps(data, ensure_ascii=False) + ";\n")
    nav = [["Home", [["index.html", "Home · the ten best and the list"], ["findings.html", "What they say together"]]]]
    nav += [[g, [[f"papers/{p.slug}.html", f"{p.num} {short(p.title)}"] for p in papers if p.meta["group"] == g]] for g in GROUPS]
    js = (ROOT / "nav.template.js").read_text().replace("/*PAGES*/[]", json.dumps(nav, ensure_ascii=False))
    (ROOT / "nav.js").write_text(js)
    print(f"{len(papers)} papers, " + ", ".join(f"{t} {sum(t in p.tags for p in papers)}" for t in TAGS))


if __name__ == "__main__":
    main()
