// Measure the first screen, page frame and type scale of the current page.
(() => {
  const mains = document.querySelectorAll('main');
  const h1s = document.querySelectorAll('h1');
  const h1 = h1s[0] || null;
  const lead = document.querySelector('main .lead, .hero-lead, .doc-lead') || document.querySelector('.prose > p, main > p');
  const prose = document.querySelector('.prose, .hero');
  const bodyStyle = getComputedStyle(document.body);
  const bodyFont = parseFloat(bodyStyle.fontSize) || 0;
  const bodyLh = parseFloat(bodyStyle.lineHeight) || 0;
  const headerFrame = document.querySelector('.site-header > .container')?.getBoundingClientRect();
  const footerFrame = document.querySelector('.site-footer > .container')?.getBoundingClientRect();
  const pageFrame = (h1?.closest('.edition-frame, .container'))?.getBoundingClientRect();
  const frames = [headerFrame, pageFrame, footerFrame];
  const frameAligned = frames.every(Boolean) && frames.every(rect =>
    Math.abs(rect.left - headerFrame.left) <= 1 && Math.abs(rect.right - headerFrame.right) <= 1
  );
  const scene = document.querySelector('.device-scene');
  let stableDeviceView = true;
  if (scene) {
    const original = scene.querySelector('input[type="radio"]:checked');
    const anchors = [scene, scene.querySelector('.machine-photo'), scene.querySelector('label'), scene.querySelector('.machine-caption')];
    const positions = () => anchors.flatMap(el => {
      const {x, y, width, height} = el.getBoundingClientRect();
      return [x, y, width, height];
    });
    const before = positions();
    for (const radio of scene.querySelectorAll('input[type="radio"]')) {
      radio.checked = true;
      stableDeviceView &&= positions().every((value, i) => Math.abs(value - before[i]) <= 0.5);
    }
    original.checked = true;
  }
  const rootSize = parseFloat(getComputedStyle(document.documentElement).fontSize);
  const expectedTitleSize = h1?.closest('.prologue')
    ? Math.max(2.75 * rootSize, Math.min(innerWidth * .064, innerHeight * .1, 6 * rootSize))
    : (matchMedia('(max-width: 50rem)').matches ? 32 : 40);
  const h1Rect = h1 ? h1.getBoundingClientRect() : null;
  const leadRect = lead ? lead.getBoundingClientRect() : null;
  const proseRect = prose ? prose.getBoundingClientRect() : null;

  const secondarySelectors = '.related, .carousel, .logo-wall, .newsletter';
  const secondaries = Array.from(document.querySelectorAll(secondarySelectors));
  let secondaryBeforeMainCopy = false;
  if (proseRect) {
    for (const el of secondaries) {
      const r = el.getBoundingClientRect();
      if (r.height > 0 && r.top < proseRect.bottom - 2) {
        secondaryBeforeMainCopy = true;
      }
    }
  }

  const mainTextLen = mains[0] ? (mains[0].innerText || '').trim().length : 0;
  const h1Visible = h1 ? (getComputedStyle(h1).display !== 'none' && getComputedStyle(h1).visibility !== 'hidden' && parseFloat(getComputedStyle(h1).opacity) > 0) : false;
  const leadVisible = lead ? (getComputedStyle(lead).display !== 'none' && getComputedStyle(lead).visibility !== 'hidden' && parseFloat(getComputedStyle(lead).opacity) > 0) : false;

  return {
    frameAligned,
    comparisonFits: [...document.querySelectorAll('.comparison table')].every(table => {
      const region = table.closest('.table-wrap') || table.parentElement;
      if (table.getBoundingClientRect().width > region.clientWidth + 1) return false;
      return [...table.querySelectorAll('th')].every(header => {
        const range = document.createRange();
        range.selectNodeContents(header.querySelector('a') || header);
        return range.getClientRects().length === 1
          && range.getBoundingClientRect().right <= header.getBoundingClientRect().right + 1;
      });
    }),
    leadingMillis: Math.round(1000 * bodyLh / bodyFont),
    viewportWidth: innerWidth,
    viewportHeight: innerHeight,
    columns: [...document.querySelectorAll('.guide-row')].map(row =>
      getComputedStyle(row).gridTemplateColumns.split(/\s+/).map(px => Math.round(parseFloat(px) * 100))),

    usesSystemType: !!h1 && getComputedStyle(h1).fontFamily.replace(/["']/g, '').startsWith('Beonux Display X, Beonux Sans, ')
      && Math.abs(parseFloat(getComputedStyle(h1).fontSize) - expectedTitleSize) < .1
      && getComputedStyle(h1).fontWeight === '600',
    stableDeviceView,
    horizontalOverflow: document.documentElement.scrollWidth > innerWidth + 1,
    mainCount: mains.length,
    h1Count: h1s.length,
    bodyFontPx: Math.round(bodyFont * 100) / 100,
    lineHeightRatio: bodyFont > 0 ? Math.round((bodyLh / bodyFont) * 100) / 100 : 0,
    h1Top: h1Rect ? Math.round(h1Rect.top) : -1,
    h1Bottom: h1Rect ? Math.round(h1Rect.bottom) : -1,
    leadTop: leadRect ? Math.round(leadRect.top) : -1,
    leadBottom: leadRect ? Math.round(leadRect.bottom) : -1,
    secondaryBeforeMainCopy,
    mainTextLen,
    h1Visible,
    leadVisible,
  };
})()
