# 154 AI Safety and Evaluation Papers from 2026, Reviewed

One page per paper, a list you can filter and link to, and a page of what the papers say together. Claude wrote the reviews; each page links the paper first.

- `reviews/*.md`: one review per paper, the source of every paper page.
- `tags.json`: tags for each paper with the reason. `checks.json`: reviews a second model checked.
- `findings.py`: the text of the findings page.
- `./build.py`: rewrites every page. Run it after any change to the files above. Don't edit `index.html`, `findings.html`, `papers/`, `papers.js` or `nav.js` by hand.
- `site.css`, `list.js`, `step.js`, `nav.template.js`: edited by hand. `paper.css` is the look shared with the other field maps.

Links to a filtered list look like `?tag=misuse,mistakes&q=judge#list`.
