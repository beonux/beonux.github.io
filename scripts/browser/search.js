// Exercise the locale index, empty state and keyboard return.
(async () => {
  const dialog = document.querySelector('#site-search');
  const trigger = document.querySelector('#ssg-search-btn');
  const input = dialog.querySelector('input[role=combobox]');
  const french = document.documentElement.lang.startsWith('fr');
  const say = (inFrench, inEnglish) => (french ? inFrench : inEnglish);
  const options = () => [...dialog.querySelectorAll('[role=option]')];
  const message = () => dialog.querySelector('[role=status]').textContent;
  const query = term => {
    input.value = term;
    input.dispatchEvent(new Event('input', {bubbles:true}));
  };
  // The first answer leads to this part of the guide.
  const leadsTo = (term, place) => {
    query(term);
    const first = options()[0];
    return first?.pathname + first?.hash === say('/fr', '') + place;
  };
  const GUIDES = [
    [say('Comment tester deux écrans sur mon PC ?', 'Can I use two monitors on my PC?'), '/live-usb/#desktop-pc'],
    ['Mac mini', '/intel-mac/#desktop-mac'],
    ['wifi', '/live-usb/#works'],
    [say('mise à jour', 'update'), '/platform/#update'],
    [say('installer', 'install'), '/live-usb/#install'],
    [say('vérifier', 'verify'), '/release/#verify'],
  ];

  trigger.click();
  query('USB');
  const deadline = performance.now() + 4000;
  while (!options().length && performance.now() < deadline)
    await new Promise(resolve => requestAnimationFrame(resolve));
  const paths = options().map(a => a.pathname);
  if (!paths.includes(say('/fr', '') + '/live-usb/') || paths.some(path => path.startsWith('/fr/') !== french))
    return 'wrong search results';
  const missed = GUIDES.find(guide => !leadsTo(...guide));
  if (missed) return `${missed[0]} missed its guide section`;
  query('qzxqzxqzx');
  if (options().length || !message().includes(say('Aucun résultat', 'No results'))) return 'wrong empty state';
  const result = {paths, message: message(), emptyCount: 0, inputFocused: document.activeElement === input};
  dialog.requestClose();
  await new Promise(resolve => setTimeout(resolve, 100));
  if (dialog.open || document.activeElement !== trigger) return 'focus lost after closing';
  return {...result, closed:!dialog.open, focus:document.activeElement.id};
})()
