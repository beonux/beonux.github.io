// Exercise the locale index, empty state and keyboard return.
(async () => {
  const dialog = document.querySelector('#site-search');
  const trigger = document.querySelector('#ssg-search-btn');
  const input = dialog.querySelector('input');
  trigger.click();
  const query = term => {
    input.value = term;
    input.dispatchEvent(new Event('input', {bubbles:true}));
  };
  query('USB');
  const deadline = performance.now() + 4000;
  while (!dialog.querySelector('li a') && performance.now() < deadline)
    await new Promise(resolve => requestAnimationFrame(resolve));
  const paths = [...dialog.querySelectorAll('li a')].map(a => a.pathname);
  const french = document.documentElement.lang.startsWith('fr');
  if (!paths.includes((french ? '/fr' : '') + '/live-usb/') ||
      paths.some(path => path.startsWith('/fr/') !== french)) return 'wrong search results';
  query(french ? 'Comment tester deux écrans sur mon PC ?' : 'Can I use two monitors on my PC?');
  const desktop = dialog.querySelector('li a');
  if (desktop?.pathname !== (french ? '/fr' : '') + '/live-usb/' || desktop.hash !== '#desktop-pc')
    return 'desktop hardware question missed its guide section';
  query('Mac mini');
  const mac = dialog.querySelector('li a');
  if (mac?.pathname !== (french ? '/fr' : '') + '/intel-mac/' || mac.hash !== '#desktop-mac')
    return 'Mac mini question missed its guide section';
  for (const [term, place] of [['wifi', '/live-usb/#works'], [french ? 'mise à jour' : 'update', '/platform/#update'],
    [french ? 'installer' : 'install', '/live-usb/#install'], [french ? 'vérifier' : 'verify', '/release/#verify']]) {
    query(term);
    const first = dialog.querySelector('li a');
    if (first?.pathname + first?.hash !== (french ? '/fr' : '') + place) return `${term} missed its guide section`;
  }
  query('qzxqzxqzx');
  if (dialog.querySelector('li') ||
      !dialog.querySelector('[role=status]').textContent.includes(french ? 'Aucun résultat' : 'No results'))
    return 'wrong empty state';
  const message = dialog.querySelector('[role=status]').textContent;
  const emptyCount = dialog.querySelectorAll('li').length;
  const inputFocused = document.activeElement === input;
  input.dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true, cancelable:true}));
  if (dialog.open || document.activeElement !== trigger) return 'focus lost after Escape';
  return {paths, message, emptyCount, inputFocused, closed:!dialog.open, focus:document.activeElement.id};
})()
