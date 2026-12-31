// Run the loaded axe-core and measure gallery caption contrast.
(async () => {
  await document.fonts.ready;
  await new Promise(requestAnimationFrame);
  // Besides level AA, every text reaches 7 to 1, and large text 4.5 to 1 (level AAA, 1.4.6).
  const report = await axe.run(document, {runOnly: {type: 'tag', values:
    ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']},
    rules: {'color-contrast-enhanced': {enabled: true}}});
  function luminance(rgb) {
    const channels = rgb.match(/[\d.]+/g).map(Number);
    if (channels.length !== 3) throw new Error('Expected opaque sRGB caption colours');
    const [r,g,b] = channels.map(channel => {
      const c = channel / 255;
      return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4;
    });
    return .2126*r + .7152*g + .0722*b;
  }
  // The colour behind a caption: its own, or that of the nearest element that paints one.
  function backing(element) {
    const style = getComputedStyle(element);
    if (style.backgroundImage !== 'none') throw new Error('Expected a plain colour behind the caption');
    if (style.backgroundColor !== 'rgba(0, 0, 0, 0)') return style.backgroundColor;
    if (!element.parentElement) throw new Error('Expected a colour behind the caption');
    return backing(element.parentElement);
  }
  const gallery = [];
  for (const label of document.querySelectorAll('.detail-card figcaption > :is(h3,p)')) {
    label.scrollIntoView({behavior:'instant',block:'center',inline:'center'});
    await new Promise(requestAnimationFrame);
    const rect = label.getBoundingClientRect();
    const hit = document.elementFromPoint(rect.left + rect.width/2, rect.top + rect.height/2);
    const background = luminance(backing(label.closest('figcaption')));
    const foreground = luminance(getComputedStyle(label).color);
    const ratio = (Math.max(background,foreground)+.05) / (Math.min(background,foreground)+.05);
    gallery.push({contrastMilli: Math.floor(ratio*1000), visible: !!hit && label.contains(hit)});
  }
  return {version: axe.version, passed: report.passes.length, gallery,
          violations: report.violations.map(rule => rule.id),
          affected: report.violations.flatMap(rule => rule.nodes.map(n => [n.target,n.failureSummary])),
          incomplete: report.incomplete.map(rule => rule.id)};
})()
