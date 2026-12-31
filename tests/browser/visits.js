// What a visitor does on the site, and what must happen. scripts/browser_coverage.py runs each visit.
window.visits = (() => {
  const one = (selector, inside = document) => inside.querySelector(selector);
  const wait = time => new Promise(resolve => setTimeout(resolve, time));
  function must(truth, message) { if (!truth) throw new Error(message); }
  async function until(check, message) {
    for (let turn = 0; turn < 100; turn += 1) { if (check()) return; await wait(50); }
    throw new Error(message);
  }
  const key = (target, name, more = {}) =>
    target.dispatchEvent(new KeyboardEvent('keydown', {key: name, bubbles: true, cancelable: true, ...more}));
  const centre = element => element.scrollIntoView({behavior: 'instant', block: 'center'});

  // Move the row of the opening on to a moment, in thousandths of a second.
  const goTo = (stage, moment) => stage.getAnimations({subtree: true}).forEach(motion => {
    if (motion.effect.getTiming().iterations === Infinity) motion.currentTime = moment;
  });

  async function homepage() {
    const stage = one('[data-stage]');
    const button = one('.motion-toggle', stage);
    centre(stage);
    await until(() => stage.classList.contains('moving') && !stage.classList.contains('paused'), 'the opening does not move');
    const box = name => one(name, stage).getBoundingClientRect();
    // How much of a window one screen shows, in points of the desktop.
    const seen = (screen, name) => {
      const pane = box(`.${screen} .pane`), win = box(`.${screen} .${name}`);
      return Math.max(0, Math.min(win.right, pane.right) - Math.max(win.left, pane.left)) / pane.width * (screen === 'laptop' ? 1728 : 1920);
    };
    // Both screens show the 13 points between them, so a window on both is seen that much more than its width.
    const crosses = (name, width) => Math.abs(seen('laptop', name) + seen('display', name) - width - 13) < 2;
    const shown = name => getComputedStyle(one(name, stage)).opacity === '1';
    button.click();
    must(stage.classList.contains('paused'), 'the pause button does not pause');
    goTo(stage, 0);
    must(seen('laptop', 'film') > 400 && seen('display', 'film') > 400 && crosses('film', 844), 'the display does not go on where the laptop cuts the film');
    must(seen('display', 'calendar') > 1035 && !shown('.display .plan') && !shown('.display .settings'), 'a window is open before its turn');
    goTo(stage, 5300);
    must(seen('laptop', 'balloon') > 100 && crosses('balloon', 844), 'the two parts of a window drift apart as the row moves');
    must(seen('display', 'settings') > 842 && shown('.display .settings'), 'the last window does not stand open at the end of the row');
    must(!shown('.laptop .songs') || seen('laptop', 'songs') === 0, 'the first windows are still there at the end of the row');
    goTo(stage, 8800);
    must(seen('laptop', 'songs') > 842 && shown('.laptop .songs'), 'the row does not come back to the audio player');
    button.click();
    must(!stage.classList.contains('paused'), 'the pause button does not start again');
    must(one('.site-header').classList.contains('on-stage') || scrollY > 0, 'the header does not know it is over the opening');
    scrollTo({top: document.body.scrollHeight, behavior: 'instant'});
    await until(() => stage.classList.contains('paused'), 'the opening moves on out of sight');
    await until(() => one('.site-header').classList.contains('over-content'), 'the header does not see the page move');
    centre(one('.study-copy'));
    await until(() => one('.chapter-arrived'), 'nothing arrives on the page');
  }

  async function reel() {
    const track = one('.reel-track');
    const dots = document.querySelectorAll('.reel .dots button');
    const toggle = one('.reel .motion-toggle');
    must(dots.length === track.children.length, 'one dot per card is needed');
    centre(track);
    await until(() => !dots[0].hasAttribute('aria-current'), 'the cards do not move on by themselves');
    toggle.click();
    must(one('.reel').classList.contains('paused'), 'the cards do not stop');
    toggle.click();
    track.dispatchEvent(new WheelEvent('wheel', {deltaY: 90}));
    must(!one('.reel').classList.contains('paused'), 'scrolling down the page stops the cards');
    track.dispatchEvent(new WheelEvent('wheel', {deltaX: 90}));
    must(one('.reel').classList.contains('paused'), 'a hand on the cards does not stop them');
    dots[0].click();
    await until(() => dots[0].hasAttribute('aria-current'), 'a dot does not show its card');
  }

  async function still() {
    must(!one('[data-stage]').classList.contains('moving'), 'the opening moves for someone who asked for less motion');
    must(one('.reel .motion-toggle').hidden, 'there is a pause button with nothing to pause');
    const dots = document.querySelectorAll('.reel .dots button');
    dots[1].click();
    await until(() => dots[1].hasAttribute('aria-current'), 'a dot does not show its card');
  }

  async function lostPicture() {
    centre(one('[data-stage]'));
    await until(() => one('[data-stage]').classList.contains('moving'), 'a lost picture holds the whole row');
    must(window.refused, 'no picture was asked for');
  }

  async function gallery() {
    const track = one('#desktop-gallery');
    const [back, on] = ['-1', '1'].map(way => one(`.gallery-controls [data-direction="${way}"]`));
    centre(track);
    await until(() => back.disabled && !on.disabled, 'the gallery does not start at its first picture');
    on.parentElement.click();
    must(track.scrollLeft < 6, 'a click beside the buttons moves the gallery');
    on.click();
    await until(() => track.scrollLeft > 6 && !back.disabled, 'the next picture does not come');
    back.click();
    await until(() => track.scrollLeft <= 6 && back.disabled, 'the first picture does not come back');
  }

  async function menu() {
    const button = one('#navToggle');
    const list = one('#navMenu');
    const open = () => button.getAttribute('aria-expanded') === 'true' && list.dataset.open === 'true';
    must(!open(), 'the menu starts open');
    button.click();
    must(open(), 'the menu does not open');
    key(list, 'a');
    must(open(), 'a letter closes the menu');
    key(list, 'Escape');
    must(!open() && document.activeElement === button, 'Escape does not close the menu and return');
    button.click();
    one('main').click();
    must(!open(), 'a tap outside does not close the menu');
    button.click();
    list.addEventListener('click', event => event.preventDefault());
    one('a', list).click();
    must(!open(), 'the menu stays open after a choice');
  }

  async function menuGrows() {
    await until(() => matchMedia('(min-width: 75rem)').matches, 'the window did not grow');
    must(one('#navToggle').getAttribute('aria-expanded') === 'false', 'the menu is open on a large screen');
  }

  async function theme() {
    const button = one('#mode-toggle');
    const chosen = () => document.documentElement.getAttribute('data-theme');
    const name = () => one('#mode-state').textContent;
    await until(() => matchMedia('(prefers-color-scheme: dark)').matches, 'the system did not turn dark');
    await wait(100);
    must(chosen() === null && name() === 'System', 'the page does not follow the system');
    button.click();
    must(chosen() === 'light' && localStorage.getItem('theme') === 'light', 'light is not kept');
    button.click();
    must(chosen() === 'dark' && name() === button.dataset.labelDark, 'dark is not named');
    button.click();
    must(chosen() === null && localStorage.getItem('theme') === null, 'the system theme does not come back');
  }

  async function savedTheme() {
    must(document.documentElement.getAttribute('data-theme') === 'dark', 'the saved theme is lost');
    must(!document.documentElement.classList.contains('no-js'), 'the page thinks scripts are off');
  }

  async function noStorage() {
    const button = one('#mode-toggle');
    button.click();
    must(document.documentElement.getAttribute('data-theme') === 'light', 'a theme needs storage');
    button.click();
    button.click();
    must(!document.documentElement.hasAttribute('data-theme'), 'the system theme needs storage');
  }

  async function language() {
    const box = one('details.ap-lang');
    const button = one('summary', box);
    must(one('.ap-lang-item[data-lang="fr"]', box).getAttribute('href') === '/fr/tour/', 'French does not lead to this page');
    box.open = true;
    await wait(50);
    must(one('.ap-lang-menu', box).getBoundingClientRect().right <= innerWidth, 'the languages leave the screen');
    dispatchEvent(new Event('resize'));
    key(document, 'a');
    must(box.open, 'a letter closes the languages');
    button.focus();
    key(document, 'Escape');
    must(!box.open && document.activeElement === button, 'Escape does not close the languages and return');
    key(document, 'Escape');
    box.open = true;
    one('main').click();
    must(!box.open, 'a click outside does not close the languages');
  }

  // What the visits of the search look at and press.
  const searchBox = () => {
    const box = one('#site-search');
    const field = one('input[role=combobox]', box);
    const button = one('#ssg-search-btn');
    const links = () => [...box.querySelectorAll('[role=option]')];
    const chosen = () => one('[aria-selected=true]', box);
    const look = words => { field.value = words; field.dispatchEvent(new Event('input')); };
    const press = (name, more) => key(field, name, more);
    const choose = kind => one(`input[value="${kind}"]`, box).click();
    return {box, field, button, links, chosen, look, press, choose};
  };

  // Before the index comes, and before a word is typed.
  async function search() {
    const {box, links, chosen, look, press, button} = searchBox();
    look('usb');
    must(!links().length, 'there are results before the index comes');
    press('Enter');
    press('ArrowDown');
    button.click();
    await until(() => links().length, 'the search finds nothing');
    look('');
    must(links().length > 9 && chosen() === links()[0], 'nothing to choose from before a word is typed');
    must(chosen().pathname === '/apps/audio-player/' && one('img', chosen()), 'the apps do not come first, with their icons');
    must(!links().some(link => link.pathname === '/made-of/' && link.hash), 'parts are listed before anyone asks');
  }

  // What a question finds, and what it leaves out.
  async function searchAnswers() {
    const {box, button, links, chosen, look, press, choose} = searchBox();
    button.click();
    await until(() => links().length, 'the search finds nothing');
    look('preview');
    must(chosen().pathname === '/apps/preview/' && one('.launcher-heading', box).textContent === box.dataset.app, 'Preview is no application');
    look('serde');
    must(links().length === 1 && links()[0].hash === '#q=serde', 'the work of others crowds the answers');
    choose('app');
    must(!links().length, 'the choice of apps shows something else');
    choose('page');
    look('usb');
    must(links().length > 5 && links().every(link => !link.pathname.startsWith('/apps/')), 'the pages and answers are not together');
    choose('');
    look('the');
    must(!links().length, 'a word that says nothing finds pages');
    look('qzxqzx');
    must(one('[role=status]', box).textContent === box.dataset.none, 'an empty result is not explained');
    press('ArrowDown');
    look('how do I connect my printer to an old laptop?');
    must(links()[0].textContent.includes('rinter'), 'a long question finds nothing');
    look('windows 10');
    must(links()[0].textContent.includes('Windows 10'), 'the best answer does not lead');
    look('mit');
    must(links().at(-1).hash === '#q=mit' || links().some(link => link.hash === '#q=mit'), 'there is no way to all the parts');
  }

  // Every key that moves the choice.
  async function searchKeys() {
    const {box, field, button, links, chosen, look, press} = searchBox();
    button.click();
    await until(() => links().length, 'the search finds nothing');
    look('usb');
    must(new Set(links().map(link => link.href)).size === links().length && links().length > 5, 'USB finds too little, or a place twice');
    press('a');
    press('ArrowDown');
    must(chosen() === links()[1] && document.activeElement === field, 'the down arrow does not choose the next one');
    must(field.getAttribute('aria-activedescendant') === chosen().id, 'a screen reader does not hear what is chosen');
    press('k', {ctrlKey: true});
    press('ArrowUp');
    must(chosen() === links().at(-1) && box.open, 'the up arrow does not go round');
    press('PageUp');
    press('PageDown');
    must(chosen() === links().at(-1), 'a page up and down does not come back');
    press('j', {ctrlKey: true});
    press('n', {ctrlKey: true});
    must(chosen().parentNode === box.querySelectorAll('[role=group]')[1], 'the next group cannot be reached');
    press('p', {ctrlKey: true});
    must(chosen() === links()[0], 'the group before cannot be reached');
    links()[2].dispatchEvent(new PointerEvent('pointermove', {bubbles: true}));
    one('.launcher-heading', box).dispatchEvent(new PointerEvent('pointermove', {bubbles: true}));
    must(chosen() === links()[2], 'the pointer does not choose');
  }

  // What opens a result, and what closes the search.
  async function searchOpens() {
    const {box, field, button, links, look, press, choose} = searchBox();
    button.click();
    await until(() => links().length, 'the search finds nothing');
    choose('part');
    look('wallpaper');
    must(links().length > 1 && links().every(link => link.pathname.startsWith('/made-of/')), 'the parts are not alone');
    must(links()[0].pathname === '/made-of/wallpapers/', 'the wallpapers do not open their page');
    one('.launcher-clear', box).click();
    must(!field.value && document.activeElement === field, 'the field does not empty');
    choose('');
    look('usb');
    let tab = '';
    window.open = address => { tab = address; };
    press('Enter', {metaKey: true});
    must(tab === links()[0].href && box.open, 'Command and Return do not open a second tab');
    let followed = '';
    box.addEventListener('click', event => { followed = event.target.href; event.preventDefault(); }, {once: true});
    const first = links()[0].href;
    press('Enter');
    must(followed === first && !box.open, 'Enter does not open the first result');
    // The browser reports the closing a moment later, so wait for what it does.
    await until(() => !field.value && document.activeElement === button, 'closing does not empty the search');
    key(document, 'k', {metaKey: true});
    must(box.open, 'the shortcut does not open the search');
    key(document, 'k', {ctrlKey: true});
    must(!box.open, 'the shortcut does not close the search');
    button.click();
    one('.launcher-field', box).click();
    must(box.open, 'a click inside closes the search');
    box.click();
    must(!box.open, 'a click beside it does not close the search');
  }

  async function searchFails() {
    const box = one('#site-search');
    one('#ssg-search-btn').click();
    await until(() => one('[role=status]', box).textContent === box.dataset.failed, 'a failed search is not explained');
  }

  async function parts() {
    const page = one('#parts');
    const form = one('form', page);
    const field = form.elements.q;
    const rows = () => [...page.querySelectorAll('.parts-list > li')];
    const names = () => rows().map(row => one('strong', row).textContent);
    const look = words => { field.value = words; field.dispatchEvent(new Event('input', {bubbles: true})); };
    await until(() => !form.inert, 'the search of the parts does not come');
    must(rows().length === 40, 'the first forty parts are not there');
    one('.parts-more', page).click();
    must(rows().length > 40 && document.activeElement === one('summary', rows()[40]), 'the rest does not come');
    look('passwrod');
    must(rows().length, 'a mistyped word finds nothing');
    look('zzzzqq');
    must(!rows().length && one('[role=status]', page).textContent === page.dataset.none, 'an empty list is not explained');
    key(field, 'a');
    key(field, 'Escape');
    must(!field.value && rows().length === 40, 'Escape does not empty the field');
    form.elements.licence.value = 'font';
    form.elements.licence.dispatchEvent(new Event('input', {bubbles: true}));
    must(rows().length && location.hash === '#licence=font', 'the licences do not narrow the list');
    form.dispatchEvent(new Event('submit', {cancelable: true}));
    form.reset();
    await until(() => rows().length === 40 && !location.hash, 'the choices do not go back');
    form.elements.rust.click();
    must(rows().length < 40 && names().includes('serde'), 'what is written in Rust is not found');
    form.elements.rust.click();
    for (const name of ['poppler-rs', 'serde', 'libheif']) {
      look(name);
      one('summary', rows()[0]).click();
      await until(() => one('dl', rows()[0]), 'a part does not open');
      one('summary', rows()[0]).click();
    }
    look('bluez');
    one('summary', rows()[0]).click();
    await until(() => one('dl', rows()[0]), 'a part does not open');
    must(one('dl', rows()[0]).textContent.includes('http://'), 'the address of a website without a safe connection is missing');
    must(!one('a[href^="http:"]', rows()[0]), 'a website without a safe connection is linked');
    look('poppler-rs');
    one('summary', rows()[0]).click();
    await until(() => one('.part-name', page), 'a part does not say what it is inside');
    const inside = one('.part-name', page);
    inside.click();
    must(field.value === inside.textContent && names().includes(field.value), 'a name inside a part does not lead there');
  }

  async function partsByAddress() {
    // Its lines come a moment after it opens.
    await until(() => one('#parts details[open] dl'), 'the address does not open its part');
    must(one('#parts details[open] strong').textContent === 'Preview', 'another part is open');
    must(!one('#parts form').elements.kind.value, 'a kind that nobody knows is chosen');
    must(one('#parts details[open] dl').textContent.includes(`${one('#parts').dataset.needed}cups`), 'the page does not say what needs a part');
    location.hash = '#id=nothing';
    await until(() => !one('#parts details[open]'), 'the page does not follow its address');
  }

  // In French, a part without a French sentence keeps its English one, and says so to a screen reader.
  async function partsInFrench() {
    const page = one('#parts');
    const field = page.querySelector('form').elements.q;
    const look = words => { field.value = words; field.dispatchEvent(new Event('input', {bubbles: true})); };
    await until(() => !one('form', page).inert, 'the search of the parts does not come');
    for (const [name, label] of [['curl'], ['Boat', 'unknown']]) {
      look(name);
      one('.parts-list summary', page).click();
      await until(() => one('.parts-list dl', page), 'a part does not open');
      if (name !== 'curl') must(one('.parts-list dl', page).textContent.includes(page.dataset[label]), `${name} does not say it`);
      else must(one('.part-what', page).lang === 'en', 'an English sentence is read as French');
    }
  }

  async function partsFail() {
    const page = one('#parts');
    await until(() => one('[role=status]', page).textContent === page.dataset.failed, 'a list that does not come is not explained');
    must(one('form', page).hidden && one('.parts-list li', page), 'the parts on the page itself are gone');
  }

  async function specimen() {
    const sample = one('#sample');
    one('#size').value = one('#size').options ? one('#size').options[0].value : '14';
    one('#size').dispatchEvent(new Event('change'));
    must(sample.style.fontSize === `${one('#size').value}px`, 'the size does not change');
    one('#weight').value = '700';
    one('#weight').dispatchEvent(new Event('input'));
    must(sample.style.fontWeight === '700' && one('#value').value === '700', 'the weight does not change');
  }

  const marked = () => one('[name=machine]:checked').id;

  async function onPc() {
    must(marked() === 'machine-pc', 'a PC is not marked as a PC');
  }

  async function onMac() {
    must(marked() === 'machine-mac', 'a Mac is not marked as a Mac');
  }

  async function onAppleChip() {
    await until(() => marked() === 'machine-arm', 'an Apple chip is not marked');
  }

  async function bare() {
    const [first, second, third] = document.querySelectorAll('details.ap-lang');
    first.open = true;
    second.open = true;
    third.open = true;
    await wait(50);
    must(one('.ap-lang-menu', first).getBoundingClientRect().left >= 7, 'the languages leave the screen on the left');
    must(one('.ap-lang-menu', third).getBoundingClientRect().right <= innerWidth - 7, 'the languages leave the screen on the right');
    document.activeElement.blur();
    key(document, 'Escape');
    must(!first.open && !second.open && !third.open, 'Escape leaves a list open');
    must(!one('.site-header'), 'this page has no header');
  }

  async function empty() {
    must(!one('.ap-lang') && !one('dialog'), 'this page is not empty');
  }

  return {homepage, reel, still, lostPicture, gallery, menu, menuGrows, theme, savedTheme, noStorage, language, search, searchAnswers, searchKeys, searchOpens,
    searchFails, parts, partsByAddress, partsInFrench, partsFail, specimen, onPc, onMac, onAppleChip, bare, empty};
})();
