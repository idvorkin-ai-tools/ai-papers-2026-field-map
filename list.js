// The list's filters. They live in the address (?tag=misuse,mistakes&group=1&more=partial&q=judge), so a view can be linked.
// Shared with old.js: does this row match these tags, words, group and "more"?
window.paperMatches = function (r, tags, words, group, more) {
  var mine = r.dataset.tags.split(' ');
  return tags.every(function (t) { return mine.indexOf(t) >= 0; }) && (!group || r.dataset.group === group) &&
    (!more || r.dataset.more.split(' ').indexOf(more) >= 0) && words.every(function (w) { return r.dataset.text.indexOf(w) >= 0; });
};
(function () {
  if (!document.getElementById('rows')) return;
  var rows = [].slice.call(document.querySelectorAll('#rows .paper'));
  var q = document.getElementById('q'), group = document.getElementById('group'), more = document.getElementById('more');
  var btns = [].slice.call(document.querySelectorAll('.tb button')), clear = document.getElementById('clear');
  function read() {
    var p = new URLSearchParams(location.search);
    var tags = (p.get('tag') || '').split(',');
    btns.forEach(function (b) { b.setAttribute('aria-pressed', String(tags.indexOf(b.dataset.tag) >= 0)); });
    q.value = p.get('q') || ''; group.value = p.get('group') || ''; more.value = p.get('more') || '';
    if (group.selectedIndex < 0) group.value = '';
    if (more.selectedIndex < 0) more.value = '';
  }
  function on() { return btns.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; }).map(function (b) { return b.dataset.tag; }); }
  function show() {
    var tags = on(), words = q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    rows.forEach(function (r) {
      var ok = window.paperMatches(r, tags, words, group.value, more.value);
      r.hidden = !ok; if (ok) n++;
      var a = r.querySelector('.t'); // the paper's own next and previous follow the tags picked here
      a.href = a.getAttribute('href').split('?')[0] + (tags.length ? '?tag=' + tags.join(',') : '');
    });
    var any = tags.length || words.length || group.value || more.value;
    document.getElementById('count').textContent = any ? n + ' of ' + rows.length + ' papers' : 'Pick a tag, or two to see papers that carry both.';
    document.getElementById('none').hidden = n > 0; clear.hidden = !any;
  }
  function write() {
    var p = new URLSearchParams(location.search), tags = on();
    [['tag', tags.join(',')], ['group', group.value], ['more', more.value], ['q', q.value.trim()]].forEach(function (x) { if (x[1]) p.set(x[0], x[1]); else p.delete(x[0]); });
    var s = p.toString().replace(/%2C/g, ',');
    history.replaceState(null, '', location.pathname + (s ? '?' + s + '#list' : ''));
    show();
  }
  document.getElementById('filters').hidden = false;
  btns.forEach(function (b) { b.addEventListener('click', function () { b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')); write(); }); });
  q.addEventListener('input', write); group.addEventListener('change', write); more.addEventListener('change', write);
  clear.addEventListener('click', function () { q.value = group.value = more.value = ''; btns.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); }); write(); });
  addEventListener('popstate', function () { read(); show(); });
  addEventListener('pageshow', function () { read(); show(); });
  read(); show();
  // Hiding rows and loading fonts both move the page, so settle on the list again once it has loaded.
  if (location.hash === '#list') addEventListener('load', function () { document.fonts.ready.then(function () { document.getElementById('list').scrollIntoView(); }); });
})();
