/* The search of the website. It looks and behaves like the launcher of Beonux: the words stay in the field,
   the arrows choose, Return opens and Escape closes. search.js finds; no word that is typed leaves the browser. */
(() => {
  'use strict';
  const dialog = document.getElementById('site-search');
  const trigger = document.getElementById('ssg-search-btn');
  const text = dialog.dataset;
  const field = dialog.querySelector('input[role=combobox]');
  const clear = dialog.querySelector('.launcher-clear');
  const results = dialog.querySelector('[role=listbox]');
  const status = dialog.querySelector('[role=status]');
  const modes = [...dialog.querySelectorAll('input[name=launcher-mode]')];
  const ignored = new Set(text.ignored.split(' '));
  const FEW = 5;
  const MANY = 34;
  const PAGE = 6;
  const SHAPES = {
    page: 'M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6',
    answer: 'M4 5h16v11H10l-4 4v-4H4zM9 9h6M9 12h4',
    part: 'M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9',
  };
  let entries = [];
  let search;
  let loading = false;
  let options = [];
  let chosen = 0;

  const blank = {words: '', what: '', kind: '', licence: '', language: '', maker: '', source: '', author: '', why: '', needed_by: [], inside: [], direct: true};
  const short = title => title.split(' | ')[0];

  function gather(index, list) {
    const apps = new Set(list.parts.map(part => part.page));
    const pages = index.entries.filter(page => !apps.has(page.url)).map(page => ({...blank, type: 'page', name: short(page.title), what: page.description, needed_by: [page.content], url: page.url}));
    const names = new Map(pages.map(page => [page.url, page.name]));
    const answers = index.questions.map(({title, url}) => ({...blank, type: 'answer', name: title, what: names.get(url.split('#')[0]) || '', url}));
    const parts = list.parts.map(part => ({...part, type: part.page && part.kind === 'app' ? 'app' : part.own ? 'part' : 'other',
      url: part.page || `${text.made}#${new URLSearchParams({q: part.name, id: part.id})}`}));
    return [...parts.filter(part => part.page), ...answers, ...pages, ...parts.filter(part => !part.page)];
  }

  function symbol(type) {
    const drawing = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    drawing.setAttribute('viewBox', '0 0 24 24');
    drawing.setAttribute('aria-hidden', 'true');
    path.setAttribute('d', SHAPES[type]);
    drawing.append(path);
    return drawing;
  }

  function picture(address) {
    const icon = document.createElement('img');
    icon.src = address;
    icon.alt = '';
    icon.width = icon.height = 34;
    return icon;
  }

  function made(name, className, words) {
    const element = document.createElement(name);
    element.className = className;
    if (words) element.textContent = words;
    return element;
  }

  function option(entry) {
    const link = made('a', 'launcher-row');
    link.href = entry.url;
    link.id = `launcher-option-${options.length}`;
    link.tabIndex = -1;
    link.setAttribute('role', 'option');
    const words = made('span', 'launcher-words');
    words.append(made('strong', '', entry.name));
    if (entry.what) words.append(made('span', '', entry.what));
    link.append(entry.icon ? picture(entry.icon) : symbol(entry.type), words);
    options.push(link);
    return link;
  }

  function section(type, found, question, most, others) {
    const group = made('div', 'launcher-group');
    group.setAttribute('role', 'group');
    group.setAttribute('aria-label', text[type]);
    const heading = made('div', 'launcher-heading', text[type]);
    heading.setAttribute('aria-hidden', 'true');
    group.append(heading, ...found.slice(0, most).map(option));
    if (type === 'part' && (others || found.length > most)) {
      group.append(option({type, name: text.all.replace('{q}', question), what: '', url: `${text.made}#${new URLSearchParams({q: question})}`}));
    }
    return group;
  }

  function choose(place, byKey) {
    options[chosen]?.removeAttribute('aria-selected');
    chosen = place;
    options[chosen]?.setAttribute('aria-selected', 'true');
    if (options.length) field.setAttribute('aria-activedescendant', options[chosen].id);
    else field.removeAttribute('aria-activedescendant');
    if (byKey) options[chosen]?.scrollIntoView({block: 'nearest'});
  }

  /* Every word must fit. A long question seldom finds that, or only deep in a text: then the words that say the most lead. */
  function rank(words) {
    const all = search(words.join(' '));
    if (words.length < 2) return all;
    const sums = new Map();
    words.forEach(word => search(word).forEach(([at, score]) => sums.set(at, (sums.get(at) || 0) + score)));
    const best = Math.max(...sums.values());
    if (all.some(([at]) => sums.get(at) === best)) return all;
    return [...sums].filter(([, sum]) => sum * 2 > best);
  }

  const MODES = {app: ['app'], page: ['page', 'answer'], part: ['part']};
  const KINDS = ['app', 'answer', 'page', 'part'];
  const late = entry => KINDS.indexOf(entry.type) * 100 + entry.name.split(' ').length;

  /* The words of a question that say something. */
  const telling = question => question.split(/\s+/).filter(word => word && !ignored.has(word.toLowerCase().replace(/\W+$/, '')));

  /* What fits, by its kind. The kind with the best answer comes first, as it does in Beonux; of two equal ones, an answer before a part and
     a short name before a long one. */
  function find(question, words, mode) {
    const groups = new Map();
    const seen = new Set();
    if (question && !words.length) return groups;
    const asked = mode ? MODES[mode] : KINDS.filter(kind => question || kind !== 'part');
    const order = rank(words);
    if (question) order.sort((one, two) => two[1] - one[1] || late(entries[one[0]]) - late(entries[two[0]]));
    for (const [at] of order) {
      const entry = entries[at];
      if (seen.has(entry.url) || !asked.includes(entry.type)) continue;
      seen.add(entry.url);
      if (!groups.has(entry.type)) groups.set(entry.type, []);
      groups.get(entry.type).push(entry);
    }
    return groups;
  }

  /* What others made does not crowd the answers. One line leads to it, in the list of all parts. */
  function hasOthers(words, mode) {
    return words.length > 0 && (!mode || mode === 'part') && search(words.join(' ')).some(([at]) => entries[at].type === 'other');
  }

  function render() {
    clear.hidden = !field.value;
    if (!search) return;
    const began = performance.now();
    const question = field.value.trim();
    const mode = modes.find(one => one.checked).value;
    options = [];
    const words = telling(question);
    const groups = find(question, words, mode);
    const others = hasOthers(words, mode);
    if (others && !groups.has('part')) groups.set('part', []);
    const most = type => mode || (!question && type === 'app') ? MANY : FEW;
    results.replaceChildren(...[...groups].map(([type, found]) => section(type, found, question, most(type), others)));
    results.scrollTop = 0;
    status.textContent = options.length ? text.found.replace('{n}', options.length) : text.none;
    status.classList.toggle('visually-hidden', options.length > 0);
    choose(0);
    dialog.dataset.took = (performance.now() - began).toFixed(1);
  }

  const read = address => fetch(address).then(answer => {
    if (!answer.ok) throw new Error(String(answer.status));
    return answer.json();
  });

  async function load() {
    if (search || loading) return;
    loading = true;
    status.textContent = text.loading;
    try {
      const [index, list] = await Promise.all([read(text.index), read(text.list)]);
      entries = gather(index, list);
      search = globalThis.beonuxSearch(entries, list.same, (_, value) => value);
      render();
    } catch {
      status.textContent = text.failed;
    }
    loading = false;
  }

  function open() {
    dialog.showModal();
    field.focus();
    load();
  }

  /* The first place of the next or the last group. */
  function group(step) {
    const starts = options.filter(link => link.previousElementSibling.className === 'launcher-heading').map(link => options.indexOf(link));
    const now = starts.findLastIndex(start => start <= chosen);
    return starts[(now + step + starts.length) % starts.length];
  }

  const around = step => (chosen + step + options.length) % options.length;
  const within = step => Math.min(options.length - 1, Math.max(0, chosen + step));
  const MOVES = {
    ArrowDown: () => around(1), ArrowUp: () => around(-1), PageDown: () => within(PAGE), PageUp: () => within(-PAGE),
    'ctrl j': () => around(1), 'ctrl k': () => around(-1), 'ctrl n': () => group(1), 'ctrl p': () => group(-1),
  };

  function press(event) {
    if (event.key === 'Enter' && options.length) {
      event.preventDefault();
      if (event.metaKey || event.ctrlKey) window.open(options[chosen].href, '_blank', 'noopener');
      else options[chosen].click();
      return;
    }
    const move = MOVES[event.ctrlKey ? `ctrl ${event.key.toLowerCase()}` : event.key];
    if (!move || !options.length) return;
    event.preventDefault();
    event.stopPropagation();
    choose(move(), true);
  }

  trigger.setAttribute('aria-haspopup', 'dialog');
  trigger.setAttribute('aria-controls', dialog.id);
  trigger.setAttribute('aria-label', text.label);
  trigger.addEventListener('click', open);
  field.addEventListener('input', render);
  field.addEventListener('keydown', press);
  clear.addEventListener('click', () => { field.value = ''; render(); field.focus(); });
  modes.forEach(mode => mode.addEventListener('change', () => { render(); if (!mode.matches(':focus-visible')) field.focus(); }));
  results.addEventListener('pointermove', event => {
    const place = options.indexOf(event.target.closest('a'));
    if (place >= 0 && place !== chosen) choose(place);
  });
  results.addEventListener('click', event => { if (event.target.closest('a')) dialog.close(); });
  dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
  dialog.addEventListener('close', () => { field.value = ''; modes[0].checked = true; render(); trigger.focus(); });
  document.addEventListener('keydown', event => {
    if (!(event.metaKey || event.ctrlKey) || event.key.toLowerCase() !== 'k') return;
    event.preventDefault();
    if (dialog.open) dialog.close();
    else open();
  });
})();
