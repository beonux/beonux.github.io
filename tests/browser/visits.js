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

  // Move the rows of the opening on to the moment when the film's window is in view.
  const toTheFilm = stage => stage.getAnimations({subtree: true}).forEach(motion => {
    if (motion.effect.getTiming().iterations === Infinity) motion.currentTime = 14000;
  });

  async function homepage() {
    const stage = one('[data-stage]');
    const button = one('.motion-toggle', stage);
    centre(stage);
    await until(() => !stage.classList.contains('paused'), 'the opening does not move');
    must(!window.playing, 'the film starts before its window is in view');
    toTheFilm(stage);
    await until(() => window.playing, 'the film does not play in its window');
    must(one('.site-header').classList.contains('on-stage') || scrollY > 0, 'the header does not know it is over the film');
    button.click();
    must(stage.classList.contains('paused') && !window.playing, 'the pause button does not pause');
    button.click();
    must(!stage.classList.contains('paused') && window.playing, 'the pause button does not start again');
    scrollTo({top: document.body.scrollHeight, behavior: 'instant'});
    await until(() => stage.classList.contains('paused') && !window.playing, 'the film goes on out of sight');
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
    must(!one('[data-stage]').classList.contains('moving'), 'the film moves for someone who asked for less motion');
    must(one('.reel .motion-toggle').hidden, 'there is a pause button with nothing to pause');
    const dots = document.querySelectorAll('.reel .dots button');
    dots[1].click();
    await until(() => dots[1].hasAttribute('aria-current'), 'a dot does not show its card');
  }

  async function noFilm() {
    centre(one('[data-stage]'));
    await until(() => !one('[data-stage]').classList.contains('paused'), 'the opening does not move');
    toTheFilm(one('[data-stage]'));
    await until(() => window.refused, 'the film was never asked to play');
    must(one('[data-stage]').classList.contains('moving'), 'a refused film breaks the page');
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

  async function search() {
    const box = one('#site-search');
    const field = one('input', box);
    const button = one('#ssg-search-btn');
    const links = () => [...box.querySelectorAll('li a')];
    const look = words => { field.value = words; field.dispatchEvent(new Event('input')); };
    look('usb');
    must(!links().length, 'there are results before the index comes');
    button.click();
    button.click();
    await until(() => links().length, 'the search finds nothing');
    look('');
    must(links().length === 4, 'there are no quick links');
    look('the');
    must(!links().length, 'a word that says nothing finds pages');
    look('Windows 10');
    const found = links().map(link => link.href);
    must(found.length && new Set(found).size === found.length, 'a page is listed twice');
    look('qzxqzx');
    must(one('[role=status]', box).textContent === box.dataset.none, 'an empty result is not explained');
    key(field, 'ArrowDown');
    look('usb');
    must(links().length > 1, 'USB finds too little');
    key(field, 'a');
    key(field, 'ArrowDown');
    must(document.activeElement === links()[0], 'the down arrow does not reach the first result');
    key(document.activeElement, 'ArrowDown');
    key(document.activeElement, 'ArrowUp');
    key(document.activeElement, 'ArrowUp');
    must(document.activeElement === links().at(-1), 'the up arrow does not go round');
    let followed = '';
    box.addEventListener('click', event => { followed = event.target.href; event.preventDefault(); });
    field.focus();
    const first = links()[0].href;
    key(field, 'Enter');
    must(followed === first, 'Enter does not open the first result');
    key(field, 'Escape');
    must(!box.open && document.activeElement === button, 'Escape does not close the search and return');
    // The browser reports the closing a moment later, so wait for what it does.
    await until(() => !field.value && document.activeElement === button, 'closing does not empty the search');
    key(document, 'k', {metaKey: true});
    must(box.open, 'the shortcut does not open the search');
    key(document, 'k', {ctrlKey: true});
    must(!box.open, 'the shortcut does not close the search');
  }

  async function searchFails() {
    const box = one('#site-search');
    one('#ssg-search-btn').click();
    await until(() => one('[role=status]', box).textContent === box.dataset.failed, 'a failed search is not explained');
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

  return {homepage, reel, still, noFilm, gallery, menu, menuGrows, theme, savedTheme, noStorage, language, search,
    searchFails, specimen, onPc, onMac, onAppleChip, bare, empty};
})();
