(function () {
  var table = document.querySelector('.table-wrap table');
  if (!table || !table.tBodies.length) return;
  var tbody = table.tBodies[0];
  var rows = Array.prototype.slice.call(tbody.rows);
  var lang = function () { return document.documentElement.getAttribute('data-lang') || 'ru'; };
  function text(cell) {
    var el = cell.querySelector('.ru, .en');
    if (el) { var want = lang(); var match = cell.querySelector('.' + want); if (match) return match.textContent.trim(); }
    return cell.textContent.replace(/\s+/g, ' ').trim();
  }
  function num(s) {
    s = String(s || '').replace(/\s|\u00a0/g, '');
    if (/∞/.test(s)) return Infinity;
    if (/^[—–-]$/.test(s)) return -Infinity;
    var m = s.match(/-?\d+(?:[.,]\d+)?\s*(?:[BMK])?/i);
    if (!m) return -Infinity;
    var raw = m[0].replace(',', '.').toUpperCase();
    var mult = 1;
    if (/B$/.test(raw)) mult = 1e9; else if (/M$/.test(raw)) mult = 1e6; else if (/K$/.test(raw)) mult = 1e3;
    var v = parseFloat(raw);
    return isNaN(v) ? -Infinity : v * mult;
  }
  function status(row) {
    var b = row.cells[5] ? row.cells[5].querySelector('.badge') : null;
    if (!b) return 'wait';
    if (b.classList.contains('live')) return 'pass';
    if (b.classList.contains('def')) return 'avoid';
    return 'wait';
  }
  var wrap = document.createElement('div');
  wrap.className = 'screen-tools';
  wrap.innerHTML = '<label>Поиск / Search <input id="screen-search" type="search" placeholder="SKY, DeFi, UNI…" autocomplete="off"></label>' +
    '<label>Статус / Status <select id="screen-status"><option value="all">Все / All</option><option value="pass">ADD / Кандидаты</option><option value="wait">WAIT / Ждать</option><option value="avoid">AVOID / DEFENSIVE</option></select></label>' +
    '<label>Сортировка / Sort <select id="screen-sort"><option value="asset">Актив / Asset</option><option value="mcap">Mcap</option><option value="fm">F/M</option><option value="flow">Flow (ann.)</option><option value="multiple">Multiple</option></select></label>' +
    '<button type="button" id="screen-csv">CSV</button><span class="screen-count" id="screen-count" aria-live="polite"></span>';
  var tableWrap = table.closest('.table-wrap');
  if (tableWrap) tableWrap.parentNode.insertBefore(wrap, tableWrap); else table.parentNode.insertBefore(wrap, table);
  var search = wrap.querySelector('#screen-search');
  var statusSel = wrap.querySelector('#screen-status');
  var sortSel = wrap.querySelector('#screen-sort');
  var count = wrap.querySelector('#screen-count');
  var csvBtn = wrap.querySelector('#screen-csv');
  function render() {
    var q = search.value.trim().toLowerCase();
    var st = statusSel.value;
    var by = sortSel.value;
    rows.slice().sort(function (a, b) {
      if (by === 'asset') return text(a.cells[0]).localeCompare(text(b.cells[0]));
      var idx = { mcap: 1, fm: 2, flow: 3, multiple: 4 }[by];
      return num(text(a.cells[idx])) - num(text(b.cells[idx]));
    }).forEach(function (r) { tbody.appendChild(r); });
    var shown = 0;
    rows.forEach(function (r) {
      var ok = (!q || r.textContent.toLowerCase().indexOf(q) !== -1) && (st === 'all' || status(r) === st);
      r.style.display = ok ? '' : 'none';
      if (ok) shown++;
    });
    count.textContent = shown + ' / ' + rows.length;
  }
  [search, statusSel, sortSel].forEach(function (el) { el.addEventListener('input', render); el.addEventListener('change', render); });
  csvBtn.addEventListener('click', function () {
    var headers = Array.prototype.map.call(table.tHead.rows[0].cells, text);
    var visible = rows.filter(function (r) { return r.style.display !== 'none'; });
    function esc(v) { v = String(v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }
    var lines = [headers.map(esc).join(',')];
    visible.forEach(function (r) { lines.push(Array.prototype.map.call(r.cells, text).map(esc).join(',')); });
    var blob = new Blob(['\ufeff' + lines.join('\n')], { type: 'text/csv;charset=utf-8' });
    var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'marina-rebeeva-screen-2026-11-30.csv'; document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 0);
  });
  render();
})();
