// Measure the first screen, page frame and type scale of the current page.
(() => {
  const one = name => document.querySelector(name);
  const rectOf = element => element?.getBoundingClientRect() ?? null;
  const edge = (rect, side) => (rect ? Math.round(rect[side]) : -1);
  const pixels = (style, name) => parseFloat(style[name]) || 0;
  const isShown = element => {
    if (!element) return false;
    const {display, visibility, opacity} = getComputedStyle(element);
    return display !== 'none' && visibility !== 'hidden' && parseFloat(opacity) > 0;
  };

  const mains = document.querySelectorAll('main');
  const h1s = document.querySelectorAll('h1');
  const h1 = h1s[0] || null;
  const lead = one('main .lead, .hero-lead, .doc-lead') || one('.prose > p, main > p');
  const body = getComputedStyle(document.body);
  const bodyFont = pixels(body, 'fontSize');
  const bodyLh = pixels(body, 'lineHeight');

  // Header, page and footer share their left and right edges.
  const alignsFrames = () => {
    const frames = [one('.site-header > .container'), h1?.closest('.edition-frame, .container'), one('.site-footer > .container')].map(rectOf);
    return frames.every(Boolean) && frames.every(rect =>
      Math.abs(rect.left - frames[0].left) <= 1 && Math.abs(rect.right - frames[0].right) <= 1);
  };

  // Another choice of device moves nothing around it.
  const keepsDevices = () => {
    const scene = one('.device-scene');
    if (!scene) return true;
    const original = scene.querySelector('input[type="radio"]:checked');
    const anchors = [scene, ...['.machine-photo', 'label', '.machine-caption'].map(name => scene.querySelector(name))];
    const positions = () => anchors.flatMap(el => {
      const {x, y, width, height} = el.getBoundingClientRect();
      return [x, y, width, height];
    });
    const before = positions();
    const stable = [...scene.querySelectorAll('input[type="radio"]')].map(radio => {
      radio.checked = true;
      return positions().every((value, i) => Math.abs(value - before[i]) <= 0.5);
    }).every(Boolean);
    original.checked = true;
    return stable;
  };

  const titleSize = () => {
    if (!h1?.closest('.prologue')) return matchMedia('(max-width: 50rem)').matches ? 32 : 40;
    const rootSize = parseFloat(getComputedStyle(document.documentElement).fontSize);
    return Math.max(2.75 * rootSize, Math.min(innerWidth * .064, innerHeight * .1, 6 * rootSize));
  };
  const usesSystemType = () => {
    if (!h1) return false;
    const {fontFamily, fontSize, fontWeight} = getComputedStyle(h1);
    return fontFamily.replace(/["']/g, '').startsWith('Beonux Display X, Beonux Sans, ')
      && Math.abs(parseFloat(fontSize) - titleSize()) < .1 && fontWeight === '600';
  };

  // Something beside the text stands before the text has ended.
  const interrupts = () => {
    const prose = rectOf(one('.prose, .hero'));
    return !!prose && [...document.querySelectorAll('.related, .carousel, .logo-wall, .newsletter')].map(rectOf)
      .some(rect => rect.height > 0 && rect.top < prose.bottom - 2);
  };

  const fitsItsRegion = table => {
    const region = table.closest('.table-wrap') || table.parentElement;
    if (table.getBoundingClientRect().width > region.clientWidth + 1) return false;
    return [...table.querySelectorAll('th')].every(header => {
      const range = document.createRange();
      range.selectNodeContents(header.querySelector('a') || header);
      return range.getClientRects().length === 1
        && range.getBoundingClientRect().right <= header.getBoundingClientRect().right + 1;
    });
  };

  return {
    frameAligned: alignsFrames(),
    comparisonFits: [...document.querySelectorAll('.comparison table')].every(fitsItsRegion),
    leadingMillis: Math.round(1000 * bodyLh / bodyFont),
    viewportWidth: innerWidth,
    viewportHeight: innerHeight,
    columns: [...document.querySelectorAll('.guide-row')].map(row =>
      getComputedStyle(row).gridTemplateColumns.split(/\s+/).map(px => Math.round(parseFloat(px) * 100))),
    usesSystemType: usesSystemType(),
    stableDeviceView: keepsDevices(),
    horizontalOverflow: document.documentElement.scrollWidth > innerWidth + 1,
    mainCount: mains.length,
    h1Count: h1s.length,
    bodyFontPx: Math.round(bodyFont * 100) / 100,
    lineHeightRatio: bodyFont > 0 ? Math.round((bodyLh / bodyFont) * 100) / 100 : 0,
    h1Top: edge(rectOf(h1), 'top'),
    h1Bottom: edge(rectOf(h1), 'bottom'),
    leadTop: edge(rectOf(lead), 'top'),
    leadBottom: edge(rectOf(lead), 'bottom'),
    secondaryBeforeMainCopy: interrupts(),
    mainTextLen: (mains[0]?.innerText || '').trim().length,
    h1Visible: isShown(h1),
    leadVisible: isShown(lead),
  };
})()
