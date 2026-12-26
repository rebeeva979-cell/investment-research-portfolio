(function () {
  'use strict';
  var grid = document.getElementById('catalog-grid');
  if (!grid) return;
  var cards = Array.from(grid.querySelectorAll('[data-catalog-entry]'));
  var q = document.getElementById('catalog-search');
  var kind = document.getElementById('catalog-kind');
  var ready = document.getElementById('catalog-ready');
  var order = document.getElementById('catalog-sort');
  var count = document.getElementById('catalog-count');
  var empty = document.getElementById('catalog-empty');
  function lang() { return document.documentElement.dataset.lang === 'en' ? 'en' : 'ru'; }
  function render() {
    var language = lang();
    var query = q.value.trim().toLocaleLowerCase();
    document.querySelectorAll('.catalog-controls option[data-ru]').forEach(function (option) {
      option.textContent = option.dataset[language];
    });
    var visible = 0;
    cards.slice().sort(function (a, b) {
      return order.value === 'title' ? a.dataset[language === 'ru' ? 'titleRu' : 'titleEn'].localeCompare(b.dataset[language === 'ru' ? 'titleRu' : 'titleEn'], language) : Number(a.dataset.order) - Number(b.dataset.order);
    }).forEach(function (card) {
      card.hidden = Boolean((query && !card.dataset.search.includes(query)) || (kind.value !== 'all' && card.dataset.kind !== kind.value) || (ready.value !== 'all' && card.dataset.ready !== ready.value));
      if (!card.hidden) visible++;
      grid.appendChild(card);
    });
    count.textContent = language === 'en' ? 'Found: ' + visible + ' of ' + cards.length : 'Найдено: ' + visible + ' из ' + cards.length;
    empty.hidden = visible !== 0;
  }
  [q, kind, ready, order].forEach(function (control) {
    control.addEventListener('input', render);
    control.addEventListener('change', render);
  });
  document.getElementById('catalog-reset').addEventListener('click', function () {
    q.value = ''; kind.value = 'all'; ready.value = 'all'; order.value = 'curated'; render(); q.focus();
  });
  new MutationObserver(render).observe(document.documentElement, { attributes: true, attributeFilter: ['data-lang'] });
  document.getElementById('catalog-controls').hidden = false;
  render();
})();
