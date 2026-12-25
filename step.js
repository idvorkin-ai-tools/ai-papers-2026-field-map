// Next and previous on a paper page. With ?tag=misuse (or two tags) they stay inside those tags.
(function () {
  var want = (new URLSearchParams(location.search).get('tag') || '').split(',').filter(function (t) { return /^(misuse|misalignment|mistakes|measurement)$/.test(t); });
  if (!want.length || !window.PAPERS) return;
  var here = location.pathname.split('/').pop().replace(/\.html$/, '');
  var page = document.body.dataset.page; // evals or safety: stay among that page's papers
  var set = window.PAPERS.filter(function (p) { return p[3] === page && want.every(function (t) { return p[2].indexOf(t) >= 0; }); });
  var i = set.findIndex(function (p) { return p[0] === here; });
  if (i < 0) return;
  var nav = document.getElementById('pn'), tag = '?tag=' + want.join(',');
  function put(cls, p, word) {
    var el = document.createElement(p ? 'a' : 'span'); el.className = cls;
    if (p) { el.href = p[0] + '.html' + tag; var k = document.createElement('i'); k.textContent = word; el.append(k, p[1]); }
    nav.querySelector('.' + cls + ':not(.in)').replaceWith(el);
  }
  put('p', set[i - 1], 'Better scored'); put('n', set[i + 1], 'Next');
  var label = document.getElementById('pnin'), all = document.createElement('a');
  label.textContent = (i + 1) + ' of ' + set.length + ' ' + page + ' papers tagged ' + want.join(' and ') + '. ';
  all.href = here + '.html'; all.textContent = 'Go through all ' + page + ' papers instead';
  label.append(all);
  document.getElementById('tolist').href = '../' + page + '.html' + tag + '#list';
})();
