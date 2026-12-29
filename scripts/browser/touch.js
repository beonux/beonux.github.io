// List what a finger cannot use well on the current page.
(async () => {
  const LEAST = 44;
  const CONTROLS = 'a[href], button, input:not([type=hidden]), select, textarea, summary, [role=button], [role=tab], [tabindex="0"]';
  // Measure what stays: a menu that is still opening is a little smaller than it will be.
  const settle = async () => {
    await new Promise(done => setTimeout(done, 60));
    const passing = document.getAnimations().filter(move => move.effect?.getComputedTiming().endTime < 2000);
    await Promise.race([Promise.allSettled(passing.map(move => move.finished)), new Promise(done => setTimeout(done, 2000))]);
  };
  const shown = element => element.checkVisibility({checkOpacity: true, checkVisibilityCSS: true})
    && element.getClientRects().length > 0 && !element.disabled && !element.closest('[inert], [aria-hidden=true]');
  // WCAG 2.5.5 leaves out a link that sits inside a sentence.
  const inSentence = element => {
    if (element.tagName !== 'A' || getComputedStyle(element).display !== 'inline') return false;
    const block = element.closest('p, li, td, th, dd, dt, figcaption, blockquote, h1, h2, h3, h4, small, div');
    if (!block) return false;
    const rest = block.cloneNode(true);
    rest.querySelectorAll('a, button, svg, script, style').forEach(part => part.remove());
    return /\p{L}{2,}/u.test(rest.textContent);
  };
  // A hidden choice is pressed through its label.
  const pressed = element => {
    const box = element.getBoundingClientRect();
    const label = /^(checkbox|radio|file)$/.test(element.type) && element.labels?.[0];
    return label && (box.width < LEAST || box.height < LEAST) ? label : element;
  };
  const answers = (element, x, y) => {
    const hit = document.elementFromPoint(x, y);
    return !!hit && (element.contains(hit) || hit.closest('label')?.control === element);
  };
  const bigEnough = element => {
    const box = element.getBoundingClientRect();
    if (box.width >= LEAST - .5 && box.height >= LEAST - .5) return true;
    element.scrollIntoView({behavior: 'instant', block: 'center', inline: 'nearest'});
    const {left, top, width, height} = element.getBoundingClientRect();
    const x = left + width / 2, y = top + height / 2;
    const dx = Math.max(width, LEAST) / 2 - 1, dy = Math.max(height, LEAST) / 2 - 1;
    return [[-dx, 0], [dx, 0], [0, -dy], [0, dy]].every(([h, v]) => answers(element, x + h, y + v));
  };
  const name = element => {
    const kind = element.tagName.toLowerCase() + (element.className && typeof element.className === 'string'
      ? '.' + element.className.trim().split(/\s+/).join('.') : '');
    const place = element.closest('header, footer, nav, dialog, main')?.tagName.toLowerCase() || 'body';
    return `${place} ${kind} "${(element.getAttribute('aria-label') || element.textContent || element.id).trim().replace(/\s+/g, ' ').slice(0, 40)}"`;
  };
  // Part of it lies past the edge of the screen, and no row can be swiped to bring it in.
  const swiped = element => {
    for (let part = element.parentElement; part; part = part.parentElement) {
      if (/auto|scroll/.test(getComputedStyle(part).overflowX) && part.scrollWidth > part.clientWidth) return true;
    }
    return false;
  };
  const cutOff = element => {
    const {left, right} = element.getBoundingClientRect();
    return (right > innerWidth + 1 || left < -1) && right > 0 && left < innerWidth && !swiped(element);
  };
  const small = new Map(), cut = new Set();
  let checked = 0;
  const seen = new Set();
  const look = state => {
    for (const element of document.querySelectorAll(CONTROLS)) {
      if (seen.has(element) || !shown(element) || element.closest('.skip-link')) continue;
      const target = pressed(element);
      if (!shown(target) || inSentence(element)) continue;
      seen.add(element);
      checked += 1;
      if (cutOff(target)) cut.add(name(element));
      if (!bigEnough(target)) {
        const {width, height} = target.getBoundingClientRect();
        small.set(element, `${name(element)} ${Math.round(width)}x${Math.round(height)}${state}`);
      }
    }
  };
  look('');
  document.querySelectorAll('details:not([open])').forEach(part => { part.open = true; });
  await settle();
  look(' (opened)');
  for (const opener of document.querySelectorAll('button[aria-expanded=false], button[aria-haspopup]')) {
    if (!shown(opener)) continue;
    opener.click();
    await settle();
    look(' (opened)');
    document.querySelectorAll('dialog[open]').forEach(dialog => dialog.close());
    if (opener.getAttribute('aria-expanded') === 'true') opener.click();
  }
  // A style that reveals something under the pointer must also do it on focus.
  const hoverOnly = [];
  const visit = rules => {
    for (const rule of rules) {
      if (rule.cssRules?.length) visit(rule.cssRules);
      if (!rule.selectorText?.includes(':hover')) continue;
      const reveals = ['display', 'visibility', 'opacity', 'max-height', 'pointer-events'].some(key => rule.style.getPropertyValue(key));
      if (reveals && !/:focus|:active/.test(rule.selectorText)) hoverOnly.push(rule.selectorText);
    }
  };
  for (const sheet of document.styleSheets) visit(sheet.cssRules);
  const endless = [...document.querySelectorAll('video')].filter(film => shown(film) && !film.controls
    && !film.closest('figure, section, div')?.querySelector('button')).map(name);
  // A word that a narrow column cuts in two. File names and addresses may break.
  const broken = new Set();
  const texts = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT);
  for (let text = texts.nextNode(); text; text = texts.nextNode()) {
    const holder = text.parentElement;
    if (!shown(holder) || holder.closest('pre, code, svg')) continue;
    for (const word of text.data.matchAll(/(?<![^\s(«“"‘])\p{L}{4,}(?![^\s.,;:!?)»”"’…]|\.\p{L})/gu)) {
      const range = document.createRange();
      range.setStart(text, word.index);
      range.setEnd(text, word.index + word[0].length);
      const lines = [...range.getClientRects()];
      if (lines.some(line => line.top > lines[0].top + lines[0].height / 2)) broken.add(word[0]);
    }
  }
  scrollTo(0, 0);
  return {checked, small: [...small.values()], hoverOnly, endless, broken: [...broken], cut: [...cut],
          sideways: document.documentElement.scrollWidth > innerWidth + 1};
})()
