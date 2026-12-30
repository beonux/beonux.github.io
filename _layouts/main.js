/*!
 * SaaS behaviour: a navigation disclosure and a theme toggle.
 *
 * Both controls are present and usable in the markup before this file
 * runs; this only upgrades them.
 */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', fn, { once: true });
    } else {
      fn();
    }
  }

  /* A button that holds moving pictures still, and remembers that it was asked to. */
  function pauseButton(button, onChange) {
    button.hidden = false;
    button.addEventListener('click', function () {
      var paused = button.getAttribute('aria-pressed') !== 'true';
      button.setAttribute('aria-pressed', String(paused));
      onChange(paused);
    });
  }

  /* One motion drives both screens; it rests when nobody can see it. The film loads and plays once its window is in view. */
  function enableStage(stage) {
    var held = false;
    var seen = false;
    var shown = false;
    var film = stage.querySelector('video');
    function settle() {
      var paused = held || !seen;
      stage.classList.toggle('paused', paused);
      if (paused || !shown) film.pause(); else film.play().catch(function () { /* The still stays in its place. */ });
    }
    pauseButton(stage.querySelector('.motion-toggle'), function (value) { held = value; settle(); });
    new IntersectionObserver(function (entries) { seen = entries[0].isIntersecting; settle(); }).observe(stage);
    new IntersectionObserver(function (entries) { shown = entries[0].isIntersecting; settle(); }).observe(film);
    stage.classList.add('moving');
  }

  function enableReel(reel, still) {
    var track = reel.querySelector('.reel-track');
    var cards = Array.from(track.children);
    var controls = reel.querySelector('.reel-controls');
    var toggle = controls.querySelector('.motion-toggle');
    var current = 0;
    var held = still;
    var seen = false;
    function show(index) {
      var card = cards[index];
      track.scrollTo({ left: card.offsetLeft - (track.clientWidth - card.offsetWidth) / 2, behavior: still ? 'instant' : 'smooth' });
    }
    function mark(index) {
      current = index;
      cards.forEach(function (card, i) { card.classList.toggle('current', i === index); });
      dots.forEach(function (dot, i) { if (i === index) dot.setAttribute('aria-current', 'true'); else dot.removeAttribute('aria-current'); });
    }
    function hold(value) {
      held = value;
      toggle.setAttribute('aria-pressed', String(value));
      reel.classList.toggle('paused', value);
    }
    var dots = cards.map(function (card, index) {
      var dot = document.createElement('button');
      dot.type = 'button';
      dot.setAttribute('aria-label', controls.dataset.label + ' ' + (index + 1));
      dot.addEventListener('click', function () { hold(true); show(index); });
      controls.querySelector('.dots').appendChild(dot);
      return dot;
    });
    controls.hidden = false;
    mark(0);
    if (still) toggle.hidden = true; else pauseButton(toggle, hold);
    ['pointerdown', 'wheel', 'keydown'].forEach(function (name) {
      track.addEventListener(name, function (event) {
        /* Scrolling down the page is not a touch of the reel. */
        if (name !== 'wheel' || Math.abs(event.deltaX) > Math.abs(event.deltaY)) hold(true);
      }, { passive: true });
    });
    track.addEventListener('scroll', function () {
      var middle = track.scrollLeft + track.clientWidth / 2;
      var index = cards.findIndex(function (card) { return card.offsetLeft + card.offsetWidth + 20 > middle; });
      if (index >= 0 && index !== current) mark(index);
    }, { passive: true });
    new IntersectionObserver(function (entries) { seen = entries[0].isIntersecting; }, { threshold: .5 }).observe(track);
    if (!still) setInterval(function () { if (seen && !held) show((current + 1) % cards.length); }, 6500);
  }

  function enableHomepage() {
    if (!('IntersectionObserver' in window)) return;
    var still = !window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
    var stage = document.querySelector('[data-stage]');
    var reel = document.querySelector('.reel');
    var opening = document.querySelector('.prologue');
    if (opening) new IntersectionObserver(function (entries) {
      document.querySelector('.site-header').classList.toggle('on-stage', entries[0].isIntersecting);
    }, { rootMargin: '0px 0px -95% 0px' }).observe(opening);
    if (stage && !still) enableStage(stage);
    if (reel) enableReel(reel, still);
  }

  /* Mark the visitor's kind of computer. Only some browsers know which chip a Mac has; the answer stays here. */
  function enablePicker(mac, arm) {
    if (!/^Mac/.test(navigator.platform) || navigator.maxTouchPoints > 1) return;
    mac.checked = true;
    if (!navigator.userAgentData) return;
    navigator.userAgentData.getHighEntropyValues(['architecture']).then(function (known) {
      if (mac.checked && known.architecture === 'arm') arm.checked = true;
    });
  }

  ready(function () {
    var root = document.documentElement;

    var edge = document.querySelector('.header-edge');
    var header = document.querySelector('.site-header');
    if (edge && header && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        header.classList.toggle('over-content', !entries[0].isIntersecting);
      }).observe(edge);
    }

    if ('IntersectionObserver' in window && window.matchMedia('(prefers-reduced-motion: no-preference)').matches) {
      var entrances = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add('chapter-arrived');
          entrances.unobserve(entry.target);
        });
      });
      document.querySelectorAll('.guide-row, .tour-chapter > h2, .study-copy, .task-route li, .field-links article').forEach(function (el) {
        entrances.observe(el);
      });
    }

    enableSearch();
    enableHomepage();
    var mac = document.getElementById('machine-mac');
    if (mac) enablePicker(mac, document.getElementById('machine-arm'));

    var track = document.getElementById('desktop-gallery');
    if (track) {
      var controls = document.querySelector('.gallery-controls');
      var previous = controls.querySelector('[data-direction="-1"]');
      var next = controls.querySelector('[data-direction="1"]');
      function updateGallery() {
        /* The first card rests a few pixels in, where the scroll snaps. */
        previous.disabled = track.scrollLeft <= 6;
        next.disabled = track.scrollWidth - track.clientWidth - track.scrollLeft <= 2;
      }
      controls.hidden = false;
      controls.addEventListener('click', function (event) {
        var button = event.target.closest('button');
        if (!button) return;
        var direction = Number(button.dataset.direction);
        var cards = Array.from(track.children);
        var left = track.getBoundingClientRect().left;
        var ordered = direction > 0 ? cards : cards.reverse();
        var target = ordered.find(function (card) {
          return direction * (card.getBoundingClientRect().left - left) > 6;
        });
        if (target) track.scrollBy({
          left: target.getBoundingClientRect().left - left,
          behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
        });
      });
      track.addEventListener('scroll', updateGallery, { passive: true });
      if ('ResizeObserver' in window) new ResizeObserver(updateGallery).observe(track);
      updateGallery();
    }

    /* ---------------- navigation disclosure ---------------- */
    var navToggle = document.getElementById('navToggle');
    var navMenu = document.getElementById('navMenu');

    if (navToggle && navMenu) {
      var setNav = function (open) {
        navToggle.setAttribute('aria-expanded', String(open));
        navMenu.setAttribute('data-open', String(open));
      };

      setNav(false);

      navToggle.addEventListener('click', function () {
        setNav(navToggle.getAttribute('aria-expanded') !== 'true');
      });

      /* Escape closes the menu and returns focus to the control that
         opened it, so keyboard users are never stranded inside it. */
      navMenu.addEventListener('click', function (event) {
        if (event.target.closest('a')) setNav(false);
      });

      navMenu.addEventListener('keydown', function (event) {
        if (event.key === 'Escape') {
          setNav(false);
          navToggle.focus();
        }
      });

      document.addEventListener('click', function (event) {
        if (
          navToggle.getAttribute('aria-expanded') === 'true' &&
          !navMenu.contains(event.target) &&
          !navToggle.contains(event.target)
        ) {
          setNav(false);
        }
      });

      /* Re-opening the desktop layout must not leave the menu in the
         collapsed state the small-screen rules depend on. */
      var wide = window.matchMedia('(min-width: 75rem)');
      var syncWidth = function (mq) {
        if (mq.matches) {
          setNav(false);
        }
      };
      if (typeof wide.addEventListener === 'function') {
        wide.addEventListener('change', syncWidth);
      }
    }

    /* ---------------- theme mode (system / light / dark) ---------------- */
    /* Three states, not two. A two-way switch gives no way back to following
       the operating system once it has been touched: the first click stamps
       `data-theme` and nothing ever removes it. "system" is therefore part of
       the cycle, represented by the *absence* of the attribute and of the
       stored value -- exactly what theme-init.js already expects. */
    var mode = document.getElementById('mode-toggle');
    var modeState = document.getElementById('mode-state');

    if (mode && modeState) {
      var prefersDark = window.matchMedia('(prefers-color-scheme: dark)');
      var order = ['system', 'light', 'dark'];
      var labels = {
        system: modeState.textContent.trim(),
        light: mode.getAttribute('data-label-light'),
        dark: mode.getAttribute('data-label-dark')
      };

      var current = function () {
        var set = root.getAttribute('data-theme');
        return set === 'light' || set === 'dark' ? set : 'system';
      };

      var apply = function (next) {
        if (next === 'system') {
          root.removeAttribute('data-theme');
          try {
            localStorage.removeItem('theme');
          } catch (e) {
            /* Storage unavailable: the choice applies for this page only. */
          }
        } else {
          root.setAttribute('data-theme', next);
          try {
            localStorage.setItem('theme', next);
          } catch (e) {
            /* Storage unavailable: the choice applies for this page only. */
          }
        }
        modeState.textContent = labels[next];
      };

      modeState.textContent = labels[current()];

      mode.addEventListener('click', function () {
        apply(order[(order.indexOf(current()) + 1) % order.length]);
      });

      /* While the visitor is following the OS, reflect its changes. */
      if (typeof prefersDark.addEventListener === 'function') {
        prefersDark.addEventListener('change', function () {
          if (!root.hasAttribute('data-theme')) {
            modeState.textContent = labels.system;
          }
        });
      }
    }

  });
})();

/* lang-switch:start
   The language selector every theme shares. Source:
   shared/lang-switch/lang-switch.js; `python3 scripts/lang_switch.py sync`
   copies it here. The menu is a <details> that works without script; this
   adds what a disclosure lacks: Escape closes it and returns focus to the
   toggle, and a click or tap outside closes it. Each entry also takes the
   page's own same-origin hreflang alternate, so a theme built without the
   i18n plugin (which rewrites data-lang entries) still links to this page's
   translation rather than the locale home. When the menu opens it is
   nudged sideways, if need be, to stay inside the viewport: where the
   toggle sits in a header row varies by theme and by width. */
(function langSwitch() {
  "use strict";
  var boxes = Array.prototype.slice.call(document.querySelectorAll("details.ap-lang"));
  if (!boxes.length) return;
  var alternates = {};
  document.querySelectorAll('link[rel="alternate"][hreflang]').forEach(function (link) {
    var code = (link.getAttribute("hreflang") || "").slice(0, 2).toLowerCase();
    if (!code || code === "x-" || alternates[code]) return;
    try {
      var url = new URL(link.getAttribute("href"), window.location.href);
      if (url.origin === window.location.origin) alternates[code] = url.pathname + url.search + url.hash;
    } catch (err) { /* keep the entry's own link */ }
  });
  boxes.forEach(function (box) {
    box.querySelectorAll(".ap-lang-item[data-lang]").forEach(function (item) {
      var target = alternates[item.getAttribute("data-lang")];
      if (target) item.setAttribute("href", target);
    });
  });
  function keepInView(box) {
    var menu = box.querySelector(".ap-lang-menu");
    if (!menu) return;
    menu.style.removeProperty("translate");
    if (!box.open) return;
    var rect = menu.getBoundingClientRect();
    var edge = 8;
    var shift = 0;
    if (rect.left < edge) shift = edge - rect.left;
    else if (rect.right > window.innerWidth - edge) shift = window.innerWidth - edge - rect.right;
    if (shift) menu.style.setProperty("translate", Math.round(shift) + "px 0");
  }
  boxes.forEach(function (box) {
    box.addEventListener("toggle", function () { keepInView(box); });
  });
  window.addEventListener("resize", function () { boxes.forEach(keepInView); });
  document.addEventListener("click", function (event) {
    boxes.forEach(function (box) {
      if (box.open && !box.contains(event.target)) box.open = false;
    });
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    boxes.forEach(function (box) {
      if (!box.open) return;
      var inside = box.contains(document.activeElement);
      box.open = false;
      if (inside) {
        var toggle = box.querySelector("summary");
        if (toggle) toggle.focus();
      }
    });
  });
})();
/* lang-switch:end */

function enableSearch() {
  const dialog = document.getElementById('site-search');
  const trigger = document.getElementById('ssg-search-btn');
  if (!dialog || !trigger) return;
  const text = dialog.dataset;
  const input = dialog.querySelector('input');
  const status = dialog.querySelector('[role=status]');
  const results = dialog.querySelector('ul');
  let pages;
  let questions = [];
  let loading;
  const fold = text => text.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/wi.fi/g, 'wifi');
  const ignored = new Set(text.ignored.split(' '));
  const words = text => (fold(text).match(/[a-z0-9]+/g) || []).filter(word => !ignored.has(word));
  function render() {
    results.replaceChildren();
    if (!pages) return;
    const terms = [...new Set(words(input.value))];
    status.textContent = '';
    if (!terms.length && input.value.trim()) return;
    const hits = pages.map(page => {
      const title = fold(page.title);
      const description = fold(page.description);
      const body = fold(page.content);
      const scores = terms.map(term => title.includes(term) ? 10 : description.includes(term) ? 4 : body.includes(term) ? 1 : 0);
      return {page, score: scores.every(Boolean) ? scores.reduce((a,b) => a+b, 0) : 0};
    }).filter(hit => hit.score).sort((a,b) => b.score-a.score);
    const shortcuts = questions.filter(question => {
      const label = words(question.title);
      return terms.every(term => label.some(word => word.startsWith(term)));
    }).sort((a, b) => words(a.title).length - words(b.title).length ||
      fold(a.title).indexOf(terms[0]) - fold(b.title).indexOf(terms[0]));
    const destinations = new Set();
    const candidates = terms.length ? [...shortcuts, ...hits.map(hit => hit.page)] : questions.slice(0, 4);
    const ordered = candidates.filter(result => {
      if (destinations.has(result.url)) return false;
      destinations.add(result.url);
      return true;
    });
    status.textContent = ordered.length ? text.results + ' (' + ordered.length + ')' :
      text.none;
    if (!input.value.trim()) status.textContent = text.links;
    for (const page of ordered) {
      const item = document.createElement('li');
      const link = document.createElement('a');
      link.href = page.url;
      link.textContent = page.title;
      item.append(link);
      results.append(item);
    }
  }
  trigger.setAttribute('aria-haspopup', 'dialog');
  trigger.setAttribute('aria-controls', dialog.id);
  trigger.setAttribute('aria-label', text.label);
  async function open() {
    if (!dialog.open) dialog.showModal();
    input.focus();
    if (pages || loading) return;
    status.textContent = text.loading;
    loading = true;
    try {
      const response = await fetch(dialog.dataset.index);
      if (!response.ok) throw new Error('Search index unavailable');
      const index = await response.json();
      pages = index.entries;
      questions = index.questions || [];
      render();
    } catch {
      status.textContent = text.failed;
    } finally {
      loading = false;
    }
  }
  trigger.addEventListener('click', open);
  input.addEventListener('input', render);
  dialog.addEventListener('close', () => { input.value = ''; render(); trigger.focus(); });
  document.addEventListener('keydown', event => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      if (dialog.open) dialog.close(); else open();
    }
  });
  dialog.addEventListener('keydown', event => {
    if (event.key === 'Escape') { event.preventDefault(); dialog.close(); trigger.focus(); return; }
    const links = Array.from(results.querySelectorAll('a'));
    if (!links.length) return;
    if (event.key === 'Enter' && document.activeElement === input) {
      event.preventDefault(); links[0].click(); return;
    }
    if (!['ArrowDown','ArrowUp'].includes(event.key)) return;
    event.preventDefault();
    const index = links.indexOf(document.activeElement);
    const next = event.key === 'ArrowDown' ? (index + 1) % links.length : index <= 0 ? links.length - 1 : index - 1;
    links[next].focus();
  });
}
