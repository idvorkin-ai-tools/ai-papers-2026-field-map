# 154 AI Papers from 2026, Reviewed

One page per paper, in two lists you can filter and link to: **evals** (how to test a model or an AI product well) and **safety and alignment** (what goes wrong and what to do about it). Each list has a page of what its papers say together. Claude wrote the reviews; each page links the paper first.

- `reviews/*.md`: one review per paper, the source of every paper page.
- `tags.json`: tags for each paper with the reason. `checks.json`: reviews a second model checked.
- `scoring-rule.md`: what 1, 3 and 5 mean. Written before the second scoring; don't change it without scoring again.
- `second-scores.json`: the second reader's scores (importance, evidence, usefulness). `repeat` is another helper on the same paper, a check on the rule. `settled` and `why` replace the average where the two totals were 4 or more apart. The first reader's scores are in `reviews/*.md`. A new review needs an entry here.
- `homes.json`: which of the two pages lists the paper, with the reason. `also` marks a paper that bears on the other page too. A home goes by what a reader would learn, not by the tags.
- `tools.json`: the tools section of both pages: what each tool does, and what the papers here did with it (`made`, `used`, `fault` or `about`). `top` is the short list. The build stops on an unknown paper, a tool listed twice, or a link nobody opened; `./build.py --links` opens them all.
- `findings.py`: the text of the findings pages; `page` says which one a finding is on.
- `./build.py`: rewrites every page. Run it after any change to the files above. Don't edit any `.html` file, `papers.js` or `nav.js` by hand.
- `site.css`, `list.js`, `step.js`, `old.js`, `nav.template.js`: edited by hand. `paper.css` is the look shared with the other field maps.

Links to a filtered list look like `safety.html?tag=misuse,mistakes&q=judge#list`. Links from before the split (`index.html?tag=…`, `findings.html#judges`) are sent on by `old.js`.
