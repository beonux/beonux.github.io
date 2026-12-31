/* The page "What Beonux is made of". search.js finds, this file shows. No word that is typed leaves the page.
   The list comes from scripts/parts_page.py, which reads the inventory that the build of the system writes. */
(() => {
  'use strict';
  const page = document.querySelector('[data-parts]');
  const text = page.dataset;
  const form = page.querySelector('form');
  const field = form.elements.q;
  const status = page.querySelector('[role=status]');
  const list = page.querySelector('.parts-list');
  const more = page.querySelector('.parts-more');
  const AT_ONCE = 40;
  const FACETS = ['kind', 'licence', 'from', 'maker'];
  let parts = [];
  let search = () => [];
  let shown = AT_ONCE;
  let hits = [];

  const named = (name, value) => [...form.elements[name].options].find(option => option.value === value).dataset.label;
  const short = address => address.replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '');

  const chosen = () => Object.fromEntries(FACETS.map(name => [name, form.elements[name].value]));
  const values = {kind: part => [part.kind], licence: part => part.families, from: part => [part.from], maker: part => [part.maker]};
  const fits = (part, wanted, except) => (!form.elements.rust.checked || part.language === 'Rust') &&
    FACETS.every(name => name === except || !wanted[name] || values[name](part).includes(wanted[name]));

  /* Beside each choice stands how many parts it would leave. */
  function count(found, wanted) {
    for (const name of FACETS) {
      const numbers = {};
      const left = found.filter(([at]) => fits(parts[at], wanted, name));
      left.forEach(([at]) => values[name](parts[at]).forEach(value => { numbers[value] = (numbers[value] || 0) + 1; }));
      for (const option of form.elements[name].options) {
        const number = option.value ? numbers[option.value] || 0 : left.length;
        option.textContent = `${option.dataset.label} (${number})`;
        option.disabled = !number && !option.selected;
      }
    }
  }

  function element(name, words, className) {
    const made = document.createElement(name);
    if (words) made.textContent = words;
    if (className) made.className = className;
    return made;
  }

  function link(words, address) {
    const made = element('a');
    // A long address turns the line behind a sign, never inside a word.
    words.split(/(?<=[/_.?=(-])/).forEach((piece, at) => made.append(...(at ? [element('wbr'), piece] : [piece])));
    made.href = address;
    return made;
  }

  /* A website without a safe connection is named, and not linked. */
  const origin = address => (address.startsWith('https:') ? link(short(address), address) : address);

  function wordButton(name) {
    const button = element('button', name, 'part-name');
    button.type = 'button';
    button.addEventListener('click', () => { field.value = name; start(); field.focus(); });
    return button;
  }

  function sentence(words, foreign) {
    const made = element('span', words);
    if (foreign) made.lang = 'en';
    return made;
  }

  function facts(part) {
    const table = element('dl');
    const add = (label, ...content) => {
      const cell = element('dd');
      cell.append(...content);
      table.append(element('dt', label), cell);
    };
    if (part.page) add(text.page, link(part.name, part.page));
    if (part.why) add(text.why, part.why);
    add(text.version, part.version || text.unknown);
    add(text.licence, part.licence);
    add(text.maker, named('maker', part.maker));
    if (part.author) add(text.author, part.author);
    if (part.source) add(text.source, origin(part.source));
    if (part.package && part.package !== part.source) add(text.package, link(short(part.package), part.package));
    if (part.inside.length) add(text.inside, ...part.inside.map(wordButton));
    if (part.needed_by.length) add(text.needed, ...part.needed_by.map(wordButton));
    return table;
  }

  function row(part) {
    const item = element('li');
    const details = element('details');
    const summary = element('summary');
    const what = sentence(part.what, part.foreign);
    what.className = 'part-what';
    summary.append(element('strong', part.name), what, element('span', part.licence, 'part-licence'));
    details.append(summary);
    details.addEventListener('toggle', () => details.children.length > 1 || details.append(facts(part)));
    item.append(details);
    return item;
  }

  /* The words stay behind the # of the address, which a browser never sends. */
  function remember(wanted) {
    const kept = new URLSearchParams();
    Object.entries({q: field.value.trim(), ...wanted, rust: form.elements.rust.checked ? '1' : ''})
      .forEach(([name, value]) => value && kept.set(name, value));
    history.replaceState(null, '', kept.size ? `#${kept}` : location.pathname);
  }

  function show() {
    const began = performance.now();
    const wanted = chosen();
    const found = search(field.value);
    hits = found.filter(([at]) => fits(parts[at], wanted));
    count(found, wanted);
    list.replaceChildren(...hits.slice(0, shown).map(([at]) => row(parts[at])));
    more.hidden = hits.length <= shown;
    status.textContent = hits.length ? text.found.replace('{n}', hits.length).replace('{all}', parts.length) : text.none;
    remember(wanted);
    page.dataset.took = (performance.now() - began).toFixed(1);
  }

  function start() {
    shown = AT_ONCE;
    show();
  }

  function recall() {
    const kept = new URLSearchParams(location.hash.slice(1));
    field.value = kept.get('q') || '';
    FACETS.forEach(name => { form.elements[name].value = kept.get(name) || ''; });
    FACETS.filter(name => form.elements[name].selectedIndex < 0).forEach(name => { form.elements[name].value = ''; });
    form.elements.rust.checked = kept.has('rust');
    return kept.get('id');
  }

  /* An address can name one part, as the launcher does: then the page opens at it. */
  function arrive() {
    const wanted = recall();
    start();
    const place = wanted ? hits.findIndex(([at]) => parts[at].id === wanted) : -1;
    if (place < 0) return;
    list.children[place].querySelector('summary').click();
    page.scrollIntoView();
  }

  window.addEventListener('hashchange', arrive);
  form.addEventListener('input', start);
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('reset', () => setTimeout(start));
  field.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || !field.value) return;
    event.preventDefault();
    field.value = '';
    start();
  });
  more.addEventListener('click', () => {
    const next = shown;
    shown += AT_ONCE;
    show();
    list.children[next].querySelector('summary').focus();
  });

  fetch(text.list).then(answer => {
    if (!answer.ok) throw new Error(String(answer.status));
    return answer.json();
  }).then(answer => {
    parts = answer.parts;
    search = globalThis.beonuxSearch(parts, answer.same, named);
    form.inert = false;
    arrive();
  }).catch(() => {
    form.hidden = true;
    status.textContent = text.failed;
  });
})();
