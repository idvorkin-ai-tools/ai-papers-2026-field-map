// Links from before the split. index.html?tag=misuse&q=judge#list: count the matches on each page, then go to
// the only page that has any, or ask. findings.html#judges: go to that finding on its new page.
(function () {
  var li = location.hash && document.querySelector('.toc li[id="' + CSS.escape(location.hash.slice(1)) + '"] a');
  if (li) { location.replace(li.href); return; }
  var picks = [].slice.call(document.querySelectorAll('.pick')), p = new URLSearchParams(location.search);
  var known = ['tag', 'q', 'group', 'more'].filter(function (k) { return p.get(k); });
  if (!picks.length || !known.length) return;
  var tags = (p.get('tag') || '').split(',').filter(function (t) { return /^(misuse|misalignment|mistakes|measurement)$/.test(t); });
  var words = (p.get('q') || '').toLowerCase().split(/\s+/).filter(Boolean), said = document.getElementById('sent');
  picks.forEach(function (a) { a.href = a.dataset.to + '.html' + location.search + '#list'; }); // the filter goes along either way
  said.textContent = 'This link has a filter. It will be kept on the page you pick.'; said.hidden = false;
  Promise.all(picks.map(function (a) {
    return fetch(a.dataset.to + '.html').then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (t) {
      var rows = [].slice.call(new DOMParser().parseFromString(t, 'text/html').querySelectorAll('#rows .paper'));
      return rows.filter(function (r) { return window.paperMatches(r, tags, words, p.get('group') || '', p.get('more') || ''); }).length;
    });
  })).then(function (n) {
    var have = picks.filter(function (a, i) { return n[i]; });
    if (have.length === 1) { location.replace(have[0].href); return; }
    picks.forEach(function (a, i) { a.querySelector('i').textContent = n[i] + (n[i] === 1 ? ' paper matches' : ' papers match') + ' your link'; });
    if (!have.length) said.textContent = 'No paper matches the filter in this link.';
  }).catch(function () {}); // no counts, but the two links still work
})();
