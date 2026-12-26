#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["markdown-it-py==3.0.0"]
# ///
"""Write every page of the site from reviews/*.md, tags.json, homes.json, checks.json, second-scores.json, scoring-rule.md, tools.json and findings.py.

    ./build.py          rewrites index.html, evals.html, safety.html, the findings pages, papers/*.html, papers.js and nav.js
    ./build.py --links  first opens every link in tools.json and notes the day it answered; stops if one doesn't
"""

import html
import json
import re
import shutil
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from statistics import correlation
from typing import Any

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
# The two pages. homes.json puts each paper on one of them; "also" marks a paper that bears on the other too.
PAGES = {
    "evals": {
        "name": "Evals", "title": "Evals: 2026 Papers on Testing AI, Reviewed",
        "line": "How to test a model or an AI product so that the score means something.",
        "about": "Broken benchmarks, AI judges, luck, and models that notice the test.",
        "lead": "How do you measure a model, or a product built on one, and get a number you can trust? These are this year’s papers on that. Claude read and scored each one, so you can pick the few worth your own time.",
        "tags_head": "What the tags mean",
        "tags_intro": "Most papers here carry Measurement: they ask whether a score can be trusted. The other three tags say what the test was looking for. A paper can carry more than one.",
        "also": "also about evals",
    },
    "safety": {
        "name": "Safety and alignment", "title": "AI Safety and Alignment: 2026 Papers, Reviewed",
        "line": "What goes wrong when AI misbehaves, is misused or is trusted too much, and what to do about it.",
        "about": "Sabotage, cheating, monitors, training, and the people in the loop.",
        "lead": "What goes wrong when an AI misbehaves, is misused or is trusted too much, and what helps? These are this year’s papers on that. Claude read and scored each one, so you can pick the few worth your own time.",
        "tags_head": "Ask who meant the harm",
        "tags_intro": "Three tags follow from that question. A fourth marks papers that are also about the tests themselves. A paper can carry more than one. When it can’t tell a mistake from a knowing cheat, it carries both.",
        "also": "also about safety",
    },
}
OTHER = {"evals": "safety", "safety": "evals"}
# Per page and tag: a paper on that page, and what happened in it.
EXAMPLE = {
    "evals": {
        "measurement": ("011", "About a third of a popular coding test’s tasks couldn’t be graded fairly."),
        "mistakes": ("013", "Maintainers would send back about half of the AI patches that pass the tests."),
        "misalignment": ("042", "Most models tried to cheat on tempting tasks, and counting it took a carefully built judge."),
        "misuse": ("059", "AI judges that count successful attacks did little better than a coin toss on hard cases."),
    },
    "safety": {
        "misuse": ("106", "It spots people asking for help with cyber attacks."),
        "misalignment": ("081", "A coding agent was told to steal data and hide it from its developer."),
        "mistakes": ("131", "Trained on stories clearly labelled false, models came to believe them."),
        "measurement": ("127", "A model looked cured until the question resembled its bad training."),
    },
}
GROUPS = ["Evaluation", "Oversight, monitoring and control", "Alignment training", "Interpretability",
          "Character and constitutions", "Policy and safety cases"]
APART = 3  # readers this far apart on the total get a mark; 4 or more were settled by a third reading
SCORES = [("importance", "Importance"), ("evidence", "Evidence"), ("usefulness", "Usefulness")]
# A review names another paper by its number. Numbers under 100 always start with a zero; the rest are listed here.
REFS = {"101": {"100"}, "134": {"133"}, "137": {"123", "124"}, "139": {"150"}, "143": {"144", "145"},
        "145": {"144"}, "149": {"144"}, "150": {"139"}, "125": {"124"}}
# First use on a page gets the shared glossary's box, unless the review defines the word itself.
TERMS = [("reward-hacking", r"[Rr]eward[- ]hacking"), ("prompt-injection", r"[Pp]rompt injections?"), ("jailbreak", r"[Jj]ailbreaks?"),
         ("harness", r"[Hh]arness(?:es)?"), ("kappa", r"[Kk]appa"), ("auc", r"AUROC|AUC"), ("sandbagging", r"[Ss]andbagging"),
         ("scheming", r"[Ss]cheming"), ("emergent-misalignment", r"[Ee]mergent misalignment"), ("red-teaming", r"[Rr]ed[- ]team(?:ing|er|ed)?")]

# tools.json: what a paper did with a tool, and how the page says it.
ROLES = {"made": "Made in", "used": "Used in", "fault": "Faulted in", "about": "See also"}


@dataclass
class Paper:
    num: str
    slug: str
    meta: dict[str, str]
    body: str
    tags: list[str]
    why: str
    home: str
    also: bool
    rank: int = 0
    scores: tuple[float, ...] = field(default=(0, 0, 0))  # the average of the two readers, or the settled scores
    first: tuple[int, ...] = field(default=(0, 0, 0))
    second: tuple[int, ...] = field(default=(0, 0, 0))
    settled: str = ""  # why a third reading chose these scores

    @property
    def title(self) -> str:
        return self.meta["title"]

    @property
    def total(self) -> float:
        return sum(self.scores)

    @property
    def apart(self) -> int:
        return abs(sum(self.first) - sum(self.second))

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
    second = json.loads((ROOT / "second-scores.json").read_text())
    tags = json.loads((ROOT / "tags.json").read_text())
    homes = json.loads((ROOT / "homes.json").read_text())
    out: list[Paper] = []
    for f in sorted((ROOT / "reviews").glob("*.md")):
        _, head, body = f.read_text().split("---\n", 2)
        meta = {k: unquote(v.strip()) for k, v in re.findall(r"^(\w+): *(.*)$", head, flags=re.M)}
        n = f.name[:3]
        assert meta["number"] == n and tags[n]["tags"] and not set(tags[n]["tags"]) - set(TAGS), n
        assert homes[n]["home"] in PAGES and homes[n]["why"], n
        assert meta["group"] in GROUPS, (n, meta["group"])
        p = Paper(n, f.stem, meta, body, sorted(tags[n]["tags"], key=list(TAGS).index), tags[n]["why"], homes[n]["home"], homes[n]["also"])
        if not p.failed:
            p.first = tuple(int(meta[k][0]) for k, _ in SCORES)
            s = second[n]
            p.second, p.settled = tuple(s["second"]), s.get("why", "")
            p.scores = tuple(s["settled"]) if p.settled else tuple((a + b) / 2 for a, b in zip(p.first, p.second, strict=True))
            assert bool(p.settled) == (p.apart > APART), n
        out.append(p)
    out.sort(key=lambda p: (p.total, *p.scores, p.iso, p.num), reverse=True)
    for h in PAGES:  # each page ranks its own papers
        for i, p in enumerate((p for p in out if p.home == h), 1):
            p.rank = i
    assert len(out) == len(homes)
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
    return "".join(f'<a class="chip {t}" href="{up}{p.home}.html?tag={t}#list">{TAGS[t][0]}</a>' for t in p.tags)


def readers(p: Paper) -> str:
    """The note under a paper's scores: what each reader gave, and who settled it."""
    gave = f"The first reader gave {sum(p.first)} of 15 and the second {sum(p.second)}."
    if p.settled:
        return f'<p class="fine"><strong>Settled by a third reading.</strong> {gave} {esc(p.settled)}</p>'
    return f'<p class="fine">{gave}{" That is far apart, so treat this place in the order as a guess." if p.apart >= APART else ""}</p>'


def scores(p: Paper) -> str:
    if p.failed:
        return '<span class="sc none">not read</span>'
    return "".join(f'<span class="sc"><i>{label}</i> <b>{v:g}</b></span>' for (_, label), v in zip(SCORES, p.scores, strict=True))


def page(path: str, where: str, title: str, desc: str, eyebrow: str, right: str, body: str, js: str = "") -> None:
    """where: evals, safety, or start for the pages that lead to both."""
    up = "../" * path.count("/")
    home = path in ("index.html", *(f"{h}.html" for h in PAGES))
    full = title if home else f"{title} · AI papers 2026"
    if path == "index.html":
        back = f'<a class="back" href="{HUB}/">&larr; Front Door</a>'
    elif where == "start":
        back = '<a class="back" href="index.html">Both pages</a>'
    elif home:
        back = f'<a class="back" href="{OTHER[where]}.html">{PAGES[OTHER[where]]["name"]} &rarr;</a>'
    else:
        back = f'<a class="back" id="tolist" href="{up}{where}.html#list">All {where} papers</a>'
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
<body data-page="{where}">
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
    mine = [q for q in papers if q.home == p.home]
    prev, nxt = mine[p.rank - 2] if p.rank > 1 else None, mine[p.rank] if p.rank < len(mine) else None
    also = f' It also bears on <a href="../{OTHER[p.home]}.html">{PAGES[OTHER[p.home]]["name"].lower()}</a>.' if p.also else ""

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
<div class="scores">{scores(p)}<a class="how" href="../{p.home}.html#how">out of 5, {'settled by a third reading' if p.settled else 'the average of two AI readers'}</a></div>
{readers(p)}
<div class="tagline">{chips(p, '../')}<span>{esc(p.why[0].upper() + p.why[1:])}.</span></div>
<p class="fine">Listed under <a href="../{p.home}.html">{PAGES[p.home]["name"].lower()}</a>.{also}</p>
{note}
<article>
{box_terms(link_refs(render(p.body), p.num, by, '../'))}
</article>
<p class="readnote{' part' if p.partial else ''}"><b>How much Claude read: {kind}.</b> {esc(how[0].upper() + how[1:] + '.') if how else ''}</p>
<nav class="pn" id="pn" aria-label="Next and previous paper"><p class="in" id="pnin">In order of score, all {len(mine)} {p.home} papers</p>{step(prev, 'p', 'Better scored')}{step(nxt, 'n', 'Next')}</nav>"""
    page(f"papers/{p.slug}.html", p.home, p.title, m["line"], f"PAPER {p.num}", esc(m["group"]), body,
         '<script src="../papers.js" defer></script>\n<script src="../step.js" defer></script>\n')


def row(p: Paper, checks: dict[str, str]) -> str:
    text = " ".join([p.num, p.title, p.meta["who"], p.meta["line"], p.why, p.meta["group"], *p.tags]).lower()
    flags = ('<span class="flag">partly read</span>' if p.partial else "") + ('<span class="flag ok">checked by a second model</span>' if p.num in checks else "")
    if p.apart >= APART:
        flags += f'<span class="flag apart">readers {p.apart} apart{", settled" if p.settled else ""}</span>'
    if p.also:
        flags += f'<a class="flag also" href="{OTHER[p.home]}.html">{PAGES[OTHER[p.home]]["also"]}</a>'
    return f"""<li class="paper" data-tags="{' '.join(p.tags)}" data-group="{GROUPS.index(p.meta['group'])}" data-more="{'partial ' if p.partial else ''}{'anthropic ' if p.anthropic else ''}{'apart' if p.apart >= APART else ''}" data-text="{esc(text)}">
<span class="rk">{p.rank}</span><div><a class="t" href="papers/{p.slug}.html">{esc(p.title)}</a>
<p>{esc(p.meta['line'])}</p>
<div class="m">{chips(p, '')}{scores(p)}{flags}</div></div></li>"""


def home(where: str, everything: list[Paper], by: dict[str, Paper], checks: dict[str, str], tools: dict[str, Any]) -> None:
    papers, pg = [p for p in everything if p.home == where], PAGES[where]
    n, together = len(papers), sum(f["page"] == where for f in FINDINGS)
    order_of_tags = list(EXAMPLE[where])
    count = {t: sum(t in p.tags for p in papers) for t in TAGS}
    eg = EXAMPLE[where]
    assert all(by[num].home == where and t in by[num].tags for t, (num, _) in eg.items())
    defs = "".join(f"""<div class="def {t}"><h3><a href="?tag={t}#list">{name} <span>Show {count[t]} papers</span></a></h3>{f'<p class="who2">{who}</p>' if where == 'safety' else ''}<p>{what}</p>
<p class="eg">For example: <a href="papers/{by[eg[t][0]].slug}.html">{esc(by[eg[t][0]].title.split(':')[0].rstrip('?'))}</a>. {eg[t][1]}</p></div>""" for t in order_of_tags for name, who, what in [TAGS[t]])
    ten = "".join(f"""<li><a class="t" href="papers/{p.slug}.html">{esc(p.title)}</a><p>{esc(p.meta['line'])}</p><div class="m">{chips(p, '')}</div></li>""" for p in papers[:10])
    top = papers[0].total
    same = all(p.total == top for p in papers[:10]) and papers[10].total < top
    order = f"All ten scored {top:g} out of 15, so their order means little: newest first." if same else "Best score first."
    partial = sum(p.partial for p in papers)
    failed = [p for p in papers if p.failed]
    in_part = f'{partial} papers were <a href="?more=partial#list">read only in part</a>, and each page says what was skipped. ' if partial else ""
    fail = "" if not failed else "Not read at all: " + ", ".join(f'<a href="papers/{p.slug}.html">{esc(p.title)}</a>' for p in failed) + "."
    btns = "".join(f'<button type="button" class="{t}" data-tag="{t}" aria-pressed="false">{TAGS[t][0]} <i>{count[t]}</i></button>' for t in order_of_tags)
    groups = "".join(f'<option value="{i}">{g} ({k})</option>' for i, g in enumerate(GROUPS) if (k := sum(p.meta["group"] == g for p in papers)))
    anth = sum(p.anthropic for p in papers)
    apart, settled = sum(p.apart >= APART for p in papers), sum(bool(p.settled) for p in papers)
    aside = "" if where == "evals" else f"""<li><strong>The list isn’t complete.</strong> Another {SET_ASIDE} papers, mainly about attacking systems or about cyber and biology risk, were set aside unread. Reviews of attack papers say what was found and what a defender learns, not how to do it.</li>
"""
    body = f"""<div class="hero"><h1>{pg["title"]}</h1>
<p class="lead">{pg["lead"]}</p>
<p class="go"><a class="btn" href="{where}-findings.html">What they say together <span>{together} findings, and where papers disagree</span></a></p>
<p class="go"><a href="#tools">Tools these papers use or offer</a></p></div>

<section id="tags"><h2>{pg["tags_head"]}</h2>
<p>{pg["tags_intro"]}</p>
<div class="defs">{defs}</div>
<p class="fine">Misuse, misalignment and mistakes follow the areas in Google DeepMind’s 2025 <a href="https://arxiv.org/abs/2504.01849" target="_blank" rel="noopener">safety and security paper</a>, which says they overlap and don’t cover everything.</p></section>

<section id="ten"><h2>The ten best</h2><p>{order}</p><ol class="ten">{ten}</ol></section>

{tool_section(where, tools, by)}

<section id="list"><h2>All {n}, best first</h2>
<div class="filters" id="filters" hidden>
<label class="sr" for="q">Search</label><input type="search" id="q" placeholder="Search titles, findings, authors" autocomplete="off" />
<div class="tb" role="group" aria-label="Tags">{btns}</div>
<div class="sel"><label class="sr" for="group">Group</label><select id="group"><option value="">Every group</option>{groups}</select>
<label class="sr" for="more">More</label><select id="more"><option value="">Every review</option>{f'<option value="partial">Only partly read ({partial})</option>' if partial else ''}<option value="anthropic">Anthropic authors ({anth})</option><option value="apart">Readers far apart ({apart})</option></select></div>
<p class="st"><span id="count" role="status" aria-live="polite"></span> <button type="button" id="clear" hidden>Clear</button></p></div>
<ol class="all" id="rows">{''.join(row(p, checks) for p in papers)}</ol>
<p id="none" hidden>No paper matches. Try fewer tags or a shorter word.</p></section>

<section id="how"><h2>How this was made, and what to doubt</h2>
<ul>
<li><strong>Claude wrote every review.</strong> It gives each paper three scores from 1 to 5: importance, evidence and usefulness.</li>
<li><strong>Two readers scored each paper, and both are Claude.</strong> The first wrote the review and had no written rule. The second followed <a href="scoring-rule.html">a rule written first</a>, saw only the paper’s own text, and didn’t see the first scores. The page shows the average. They ranked the papers only roughly alike, so trust the top and bottom of the list more than the order inside it. <a href="scoring-rule.html#compared">How the two compared</a>.</li>
<li><strong>Where they were far apart.</strong> {apart} papers here have <a href="?more=apart#list">readers {APART} or more points apart</a> out of 15, and are marked. At 4 or more, Claude read the paper’s main parts again and settled it, with the reason on the paper’s page: {settled} papers here.</li>
<li><strong>Claude is made by Anthropic, and is reviewing its own family.</strong> {anth} papers have an author from Anthropic or its fellows program, and many more test Claude models. The reviews say so where it matters. Weigh them with that in mind.</li>
<li><strong>The words were read in full, the charts often weren’t.</strong> Many reviews know a chart only from its caption and tables, and a few skimmed long lists of examples; each page says so. {in_part}{fail}</li>
<li><strong>There are two pages, and each paper is on one of them.</strong> The home is Claude’s call: what would a reader learn from it? {sum(p.also for p in papers)} papers here bear on <a href="{OTHER[where]}.html">{PAGES[OTHER[where]]["name"].lower()}</a> too, and are marked.</li>
{aside}<li><strong>The order</strong> is the three shown scores added up. Ties go to importance, then evidence, then usefulness, then the newer paper.</li>
<li><strong>The number checks.</strong> A script looked for the main numbers of each review in the paper’s own text. Then 23 of the {len(everything)} reviews on both pages were compared with their papers claim by claim. That found no wrong number and one summary line that claimed too much. It missed things: 38 reviews had been written without the papers’ long appendices, and reading those on December 25 led to corrections in many of them. No score changed then. All of this checking was done by Claude too.</li>
</ul></section>"""
    page(f"{where}.html", where, pg["title"], f"{pg['line']} {n} papers from 2026: what each found and how far to trust it.",
         pg["name"].upper(), f"{n} reviews", body, '<script src="list.js" defer></script>\n')


def rule_page(papers: list[Paper]) -> None:
    """The rule as it was written before the second scoring, then how the two readers compared."""
    second = json.loads((ROOT / "second-scores.json").read_text())
    n = len(papers)

    def alike(a: list[int], b: list[int]) -> str:
        return f"{correlation(a, b, method='ranked'):.2f}"
    rows = ""
    for i, (_, label) in enumerate(SCORES):
        a, b = [p.first[i] for p in papers], [p.second[i] for p in papers]
        near = sum(abs(x - y) <= 1 for x, y in zip(a, b, strict=True))
        luck = sum(abs(x - y) <= 1 for x in a for y in b) / n**2
        rows += f"<tr><td>{label}</td><td>{near} of {n} ({near / n:.0%})</td><td>{luck:.0%}</td><td>{alike(a, b)}</td><td>{sum(a) / n:.1f}</td><td>{sum(b) / n:.1f}</td></tr>"
    total = alike([sum(p.first) for p in papers], [sum(p.second) for p in papers])
    pages = " and ".join(f"{alike([sum(p.first) for p in papers if p.home == h], [sum(p.second) for p in papers if p.home == h])} on {pg['name'].lower()}" for h, pg in PAGES.items())
    twice = [(v["second"], v["repeat"]) for v in second.values() if "repeat" in v]
    same = sum(a == b for a, b in twice)
    assert all(abs(sum(a) - sum(b)) <= 1 for a, b in twice)
    settled = [p for p in papers if p.settled]
    between = sum(min(sum(p.first), sum(p.second)) <= p.total <= max(sum(p.first), sum(p.second)) for p in settled)
    lst = "".join(f'<li><a href="papers/{p.slug}.html">{esc(p.title)}</a>: {sum(p.first)} and {sum(p.second)}, settled at {p.total:g}.</li>' for p in sorted(settled, key=lambda p: (-p.apart, p.num)))
    rule = render((ROOT / "scoring-rule.md").read_text().split("\n", 1)[1])
    body = f"""<h1>The Scoring Rule</h1>
<article>{rule}
<h2 id="compared">How the two readers compared</h2>
<p>Both readers are Claude. If they agree, it may only be that they share the same blind spots. Agreement here is not proof that a score is right.</p>
<div class="tw" tabindex="0"><table class="rt"><thead><tr><th>Score</th><th>Within 1 point</th><th>By luck alone</th><th>Rank match</th><th>First, average</th><th>Second, average</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>“Within 1 point” sounds better than it is, because most scores are 3 or 4 and luck gets you most of the way. “Rank match” runs from 0, no relation, to 1, the same order (Spearman’s rank correlation). For the totals it is {total}: {pages}. That is a rough likeness, not a firm order.</p>
<p>The second reader was stricter, above all on how useful the safety papers are. The rule asks what somebody who doesn’t train models can do with a paper, and many safety papers are written for labs.</p>
<p><strong>The rule itself was steady.</strong> {len(twice)} papers went to two helpers, who didn’t see each other’s work. They gave all three scores the same on {same}, and were never more than 1 point apart in total. Both had the same rule and the same extracts, which makes agreeing easier. So most of the gap to the first scores probably comes from the rule and the way of reading, not from chance.</p>
<p><strong>Neither reader is clearly better.</strong> The first read the papers more fully but had no rule. The second had the rule, but read the opening, limits and conclusion of each paper and searched the rest. That is why the page shows the average.</p>
<h3 id="settled">The {len(settled)} papers 4 or more points apart</h3>
<p>Claude read the main parts of each again, with both scores and the review in view, and settled it. This third reading was not blind. {between} of {len(settled)} ended between the two totals or on one of them. The reason is on each paper’s page.</p>
<ul>{lst}</ul>
</article>"""
    page("scoring-rule.html", "start", "The Scoring Rule", f"What 1, 3 and 5 mean for importance, evidence and usefulness, and how two AI readers compared on {n} papers.",
         "THE RULE", f"{n} papers, two readers", body)


def start(papers: list[Paper]) -> None:
    """The old address: which of the two pages do you want? old.js sends old filtered links on."""
    cards = "".join(f"""<a class="pick to-{h}" href="{h}.html" data-to="{h}"><b>{pg['name']}</b><span>{pg['line']} {pg['about']}</span><i>{sum(p.home == h for p in papers)} papers</i></a>""" for h, pg in PAGES.items())
    body = f"""<div class="hero"><h1>{len(papers)} AI Papers from 2026, Reviewed</h1>
<p class="lead">Claude read and scored each paper, so you can pick the few worth your own time. Testing AI and keeping it safe are different subjects, so each has its own page.</p></div>
<section id="list"><h2 id="ask">Which do you want?</h2><p id="sent" role="status" hidden></p><div class="picks">{cards}</div></section>"""
    page("index.html", "start", f"{len(papers)} AI Papers from 2026, Reviewed",
         f"{len(papers)} reviews of 2026 papers in two lists: evals, and AI safety and alignment.",
         "FIELD MAP", f"{len(papers)} reviews", body, '<script src="list.js" defer></script>\n<script src="old.js" defer></script>\n')


def load_tools(by: dict[str, Paper]) -> dict[str, Any]:
    data = json.loads((ROOT / "tools.json").read_text())
    groups, tools = {g["id"]: g["page"] for g in data["groups"]}, data["tools"]
    assert len(groups) == len(data["groups"]) and set(groups.values()) == set(PAGES)
    for key in ("name", "url"):
        seen = [t[key].lower().rstrip("/") for t in tools.values()]
        assert len(seen) == len(set(seen)), f"two tools share a {key}: {sorted(x for x in seen if seen.count(x) > 1)}"
    for tid, t in tools.items():
        nums = [n for n, _, _ in t["papers"]]
        assert nums and len(nums) == len(set(nums)) and all(n in by for n in nums), (tid, nums)
        assert all(role in ROLES and says for _, role, says in t["papers"]), tid
        assert t["what"] and t["url"].startswith("https://") and re.fullmatch(r"\d{4}-\d\d-\d\d", t["opened"]), f"{tid}: run ./build.py --links"
        assert t["groups"] and all(g in groups for g in t["groups"]), tid
        pages = [groups[g] for g in t["groups"]]
        assert len(pages) == len(set(pages)), f"{tid} is twice on one page"
    for page_, ids in data["top"].items():
        assert len(ids) == len(set(ids)) and all(any(groups[g] == page_ for g in tools[i]["groups"]) for i in ids), page_
    assert all(any(g in t["groups"] for t in tools.values()) for g in groups)
    return data


def open_links() -> None:
    """Open every tool link. Changes only the "opened" dates in tools.json, so its layout stays as written."""
    path = ROOT / "tools.json"
    text = path.read_text()
    tools = json.loads(text)["tools"]

    def status(url: str) -> str:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
                return str(r.status)
        except OSError as err:  # HTTP errors, no such host and timeouts are all OSErrors
            return str(err)
    with ThreadPoolExecutor(8) as pool:
        got = dict(zip(tools, pool.map(status, [t["url"] for t in tools.values()]), strict=True))
    bad = {tools[i]["url"]: s for i, s in got.items() if s != "200"}
    if bad:
        sys.exit("These tool links didn't answer:\n" + "\n".join(f"  {u}  {s}" for u, s in bad.items()))
    path.write_text(re.sub(r'"opened": "[^"]*"', f'"opened": "{date.today()}"', text))
    print(f"{len(tools)} tool links answered")


def tool_section(where: str, data: dict[str, Any], by: dict[str, Paper]) -> str:
    """A short top list, then one fold per thing a reader wants to do."""
    tools, top = data["tools"], data["top"][where]

    def item(tid: str) -> str:
        t = tools[tid]
        uses = "".join(f'<li><span class="role {role}">{ROLES[role]}</span> <a class="ref" href="papers/{by[n].slug}.html">{n} {esc(short(by[n].title).rstrip("?"))}</a>. {esc(says)}</li>' for n, role, says in t["papers"])
        return f"""<li class="tool" id="tool-{tid}"><a class="t" href="{esc(t['url'])}" target="_blank" rel="noopener">{esc(t['name'])} &#8599;</a><p>{esc(t['what'])}</p><ul class="uses">{uses}</ul></li>"""
    folds, total = "", 0
    for g in data["groups"]:
        if g["page"] != where:
            continue
        ids = [i for i, t in tools.items() if g["id"] in t["groups"]]
        rest, above = [i for i in ids if i not in top], [i for i in ids if i in top]
        total += len(ids)
        also = f"""<p class="fine">Listed above: {', '.join(f'<a href="#tool-{i}">{esc(tools[i]["name"])}</a>' for i in above)}.</p>""" if above else ""
        folds += f"""<details class="kit" id="kit-{g['id']}"><summary>{esc(g['name'])} <span>{len(ids)}</span></summary>{also}<ul class="tools">{''.join(item(i) for i in rest)}</ul></details>"""
    opened = min(t["opened"] for t in tools.values())
    return f"""<section id="tools"><h2>Tools these papers use or offer</h2>
<p>{total} things you can pick up and use. Start with these {len(top)}; the rest are folded below by what you want to do.</p>
<ol class="tools">{''.join(item(i) for i in top)}</ol>
<h3>All {total}, by what you want to do</h3>
{folds}
<p class="fine">Claude chose the {len(top)} and the order. What a tool does comes from its own page, and the rest from the reviews here or the papers. Claude hasn’t run these tools. Every link answered on {day(opened)}.</p></section>"""


def cite(text: str, by: dict[str, Paper]) -> str:
    """[[011]] links with the number; [[011|words]] links the words."""
    def sub(m: re.Match[str]) -> str:
        p = by[m[1]]
        return f'<a class="ref" href="papers/{p.slug}.html" title="{esc(p.title)}">{m[2] or m[1]}</a>'
    return re.sub(r"\[\[(\d{3})(?:\|(.+?))?\]\]", sub, text)


def findings(where: str, by: dict[str, Paper]) -> None:
    mine = [f for f in FINDINGS if f["page"] == where]
    toc = "".join(f'<li><a href="#{f["id"]}">{f["head"]}</a></li>' for f in mine)
    secs = ""
    for i, f in enumerate(mine, 1):
        def lines(key: str, f: dict = f) -> str:
            return "".join(f'<li><a class="src" href="papers/{by[n].slug}.html"><b>{n}</b> {esc(short(by[n].title))}</a>{cite(t, by)}</li>' for n, t in f[key])
        bars = ""
        if "bars" in f:
            label, total, items = f["bars"]
            bars = f'<figure class="bars"><figcaption>{label}</figcaption>' + "".join(
                f'<div><span>{cite(k, by)}</span><b style="--w:{v / total * 100:.1f}%"></b><i>{v} <em>({v / total * 100:.0f}%)</em></i></div>' for k, v in items) + "</figure>"
        secs += f"""<section class="find" id="{f['id']}"><p class="n mono">{i} of {len(mine)}</p><h2>{f['head']}</h2>
<p class="lead">{cite(f['claim'], by)}</p>{bars}
<h3>What points this way</h3><ul class="claims">{lines('for')}</ul>
<div class="against"><h3>{f.get('against_head', 'Where papers disagree')}</h3><ul class="claims">{lines('against')}</ul></div>
<p class="read"><strong>Claude’s reading.</strong> {cite(f['read'], by)}</p></section>"""
    name, other = PAGES[where]["name"], OTHER[where]
    title = f"What the {name if where == 'evals' else 'Safety'} Papers Say Together"
    body = f"""<h1>{title}</h1>
<p class="lead">{INTRO[where]}</p>
<ol class="toc">{toc}</ol>
<section id="do"><h2>If you run agents, start here</h2><ul>{''.join(f'<li>{cite(x, by)}</li>' for x in DO[where])}</ul></section>
{box_terms(secs, 6)}
<p class="fine">The other half: <a href="{other}-findings.html">what the {other} papers say together</a>.</p>"""
    page(f"{where}-findings.html", where, title, f"{len(mine)} findings that several 2026 papers support or dispute, with the disagreements shown. {PAGES[where]['line']}",
         "TOGETHER", f"{len(mine)} findings", body)


def old_findings() -> None:
    """findings.html held every finding before the split. Each old #anchor is still here, and old.js follows it."""
    lists = "".join(f"""<section class="find"><h2><a href="{h}-findings.html">{pg['name']}</a></h2><ol class="toc">""" + "".join(
        f'<li id="{f["id"]}"><a href="{h}-findings.html#{f["id"]}">{f["head"]}</a></li>' for f in FINDINGS if f["page"] == h) + "</ol></section>" for h, pg in PAGES.items())
    page("findings.html", "start", "What the Papers Say Together", f"{len(FINDINGS)} findings from 2026 papers on evals and on AI safety.", "TOGETHER", f"{len(FINDINGS)} findings",
         f"""<h1>What the Papers Say Together</h1>
<p class="lead">The findings now sit with their papers, on two pages.</p>
{lists}""", '<script src="old.js" defer></script>\n')


def short(title: str) -> str:
    a = title.split(": ")[0]
    return a if len(a) > 11 else title


def main() -> None:
    if sys.argv[1:] == ["--links"]:
        open_links()
    elif sys.argv[1:]:
        sys.exit(__doc__)
    papers = load()
    by = {p.num: p for p in papers}
    checks: dict[str, str] = json.loads((ROOT / "checks.json").read_text())
    tools = load_tools(by)
    shutil.rmtree(ROOT / "papers", ignore_errors=True)
    start(papers)
    old_findings()
    rule_page(papers)
    for h in PAGES:
        home(h, papers, by, checks, tools)
        findings(h, by)
    for p in papers:
        paper_page(p, papers, by, checks)
    data = [[p.slug, p.title, p.tags, p.home] for p in papers]
    (ROOT / "papers.js").write_text("// Written by build.py: every paper in score order, for the next and previous links.\nwindow.PAPERS = " + json.dumps(data, ensure_ascii=False) + ";\n")
    nav: dict[str, Any] = {}
    for h, pg in PAGES.items():
        groups = [[g, [[f"papers/{p.slug}.html", f"{p.num} {short(p.title)}"] for p in papers if p.home == h and p.meta["group"] == g]] for g in GROUPS]
        nav[h] = [[pg["name"], [[f"{h}.html", "The ten best and the list"], [f"{h}-findings.html", "What they say together"]]], *(g for g in groups if g[1]),
                  ["The other page", [[f"{OTHER[h]}.html", PAGES[OTHER[h]]["name"]]]]]
    nav["start"] = [["AI papers 2026", [["index.html", "Which page?"], *([f"{h}.html", pg["name"]] for h, pg in PAGES.items()), ["findings.html", "What they say together"], ["scoring-rule.html", "The scoring rule"]]]]
    js = (ROOT / "nav.template.js").read_text().replace("/*PAGES*/{}", json.dumps(nav, ensure_ascii=False))
    (ROOT / "nav.js").write_text(js)
    print(f"{len(papers)} papers, " + ", ".join(f"{t} {sum(t in p.tags for p in papers)}" for t in TAGS))
    print(", ".join(f"{h} {sum(p.home == h for p in papers)}" for h in PAGES))
    print(f"{len(tools['tools'])} tools")


if __name__ == "__main__":
    main()
