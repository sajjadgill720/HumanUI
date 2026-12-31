/* Nolookalike page check: measures the page the browser really drew.
 *
 * Paste it into a console, run it with a browser tool, or let render_check.py run it.
 * Returns [{level, rule, count, message, where}]. It scrolls while measuring, then goes back.
 * FIX is a defect. ASK is a question. It changes nothing on the page and sends nothing anywhere.
 */
(() => {
  const found = new Map();
  const add = (level, rule, message, el) => {
    const item = found.get(rule) || { level, rule, count: 0, message, where: [] };
    item.count++;
    if (el && item.where.length < 4) item.where.push(name(el));
    found.set(rule, item);
  };
  const name = el => {
    const text = (el.innerText || el.getAttribute('placeholder') || el.getAttribute('src') || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    const cls = typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '';
    return el.tagName.toLowerCase() + (el.id ? '#' + el.id : cls) + (text ? ` "${text}"` : '');
  };
  const style = el => getComputedStyle(el);
  const visible = el => {
    if (!el.checkVisibility({ visibilityProperty: true, opacityProperty: true })) return false;
    const r = el.getBoundingClientRect(), s = style(el);
    if (r.width < 2 || r.height < 2) return false;                       // includes visually hidden text
    return !(s.clip !== 'auto' || /inset\((50|100)%/.test(s.clipPath));
  };

  // Let the browser turn any colour (oklch, color-mix, names) into RGBA.
  const pen = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const seen = new Map();
  const rgba = colour => {
    if (!seen.has(colour)) {
      pen.clearRect(0, 0, 1, 1); pen.fillStyle = colour; pen.fillRect(0, 0, 1, 1);
      const d = pen.getImageData(0, 0, 1, 1).data;
      seen.set(colour, [d[0], d[1], d[2], d[3] / 255]);
    }
    return seen.get(colour);
  };
  const over = (top, under) => [0, 1, 2].map(i => top[i] * top[3] + under[i] * (1 - top[3])).concat(1);
  const light = c => { const [r, g, b] = c.map(v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
  const ratio = (a, b) => { const [x, y] = [light(a), light(b)].sort((m, n) => n - m); return (x + .05) / (y + .05); };

  // What is painted behind a point of this element. null means a picture or gradient: not measurable here.
  const ground = (el, stack) => {
    const layers = [];
    for (const e of stack.slice(stack.indexOf(el))) {
      if (e !== el && /^(IMG|VIDEO|CANVAS|svg|IFRAME)$/i.test(e.tagName)) return null;
      const s = style(e);
      if (s.backgroundImage !== 'none') return null;
      const c = rgba(s.backgroundColor);
      if (c[3] > 0) layers.push(c);
      if (c[3] >= .99) break;
    }
    return layers.reverse().reduce((under, top) => over(top, under), [255, 255, 255, 1]);
  };

  const root = document.documentElement, startX = scrollX, startY = scrollY, wide = root.clientWidth;
  const all = [...document.body.querySelectorAll('*')].filter(e => !e.closest('svg') || e.tagName === 'svg');
  const drawn = all.filter(visible);

  // Sideways scrolling
  if (root.scrollWidth > wide + 1) {
    const clipped = e => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) if (style(p).overflowX !== 'visible') return true; return false; };
    const wideOnes = drawn.filter(e => e.getBoundingClientRect().right + scrollX > wide + 1 && !clipped(e));
    const culprits = wideOnes.filter(e => !wideOnes.some(o => o !== e && e.contains(o)));
    (culprits.length ? culprits : [document.body]).forEach(e => add('FIX', 'sideways-scroll', `Page is ${root.scrollWidth}px wide in a ${wide}px window.`, e));
  }

  // Text
  const smooth = root.style.scrollBehavior; root.style.scrollBehavior = 'auto';
  // scrollIntoView also moves boxes that hide their overflow, so remember where those were.
  const inner = all.filter(e => e.scrollHeight > e.clientHeight || e.scrollWidth > e.clientWidth).map(e => [e, e.scrollLeft, e.scrollTop]);
  let unmeasured = 0;
  const texts = drawn.filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())).slice(0, 1500);
  for (const el of texts) {
    const s = style(el), size = parseFloat(s.fontSize);
    if (size < 12) add('ASK', 'tiny-text', 'Text under 12px. Does anyone need to read it?', el);
    if (/hidden|clip/.test(s.overflowX + s.overflowY) && s.textOverflow !== 'ellipsis' && s.webkitLineClamp === 'none'
      && (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 4)) add('FIX', 'cut-off', 'Text is cut off by its own box.', el);
    if (el.closest(':disabled,[aria-disabled=true],[aria-hidden=true]')) continue;

    const range = document.createRange();
    range.selectNodeContents([...el.childNodes].find(n => n.nodeType === 3 && n.data.trim()));
    let box = range.getClientRects()[0];
    if (!box) continue;
    if (box.top < 0 || box.bottom > innerHeight) { el.scrollIntoView({ block: 'center', behavior: 'instant' }); box = range.getClientRects()[0]; }
    const under = () => document.elementsFromPoint(box.left + Math.min(box.width / 2, 40), box.top + box.height / 2);
    const above = list => list.slice(0, list.indexOf(el)).find(e => !el.contains(e) && (/^(IMG|VIDEO)$/.test(e.tagName) || rgba(style(e).backgroundColor)[3] > .5));
    let stack = under();
    if (stack.includes(el) && above(stack)) {                            // perhaps only passing under a fixed bar: try mid-screen
      el.scrollIntoView({ block: 'center', behavior: 'instant' }); box = range.getClientRects()[0]; stack = under();
    }
    if (!stack.includes(el)) continue;                                   // pointer-events: none, or outside the window
    const lid = above(stack);
    if (lid) { add('ASK', 'covered', `Text sits underneath ${name(lid)}. Is it meant to?`, el); continue; }
    if (s.webkitTextFillColor !== s.color || s.backgroundClip === 'text') { unmeasured++; continue; }
    const back = ground(el, stack);
    if (!back) { unmeasured++; continue; }
    let alpha = 1; for (let p = el; p; p = p.parentElement) alpha *= +style(p).opacity;
    const ink = rgba(s.color), r = ratio(over([ink[0], ink[1], ink[2], ink[3] * alpha], back), back);
    const large = size >= 24 || (size >= 18.66 && +s.fontWeight >= 700);
    if (r < (large ? 3 : 4.5) - .005) add('FIX', 'contrast', `Text contrast is too low: 4.5:1 needed, 3:1 for large text. First one is ${r.toFixed(2)}:1.`, el);
  }
  inner.forEach(([e, left, top]) => e.scrollTo({ left, top, behavior: 'instant' }));
  scrollTo(startX, startY); root.style.scrollBehavior = smooth;
  if (unmeasured) { add('ASK', 'text-on-picture', 'Text on a picture or gradient. Contrast can\'t be measured: look at it.'); found.get('text-on-picture').count = unmeasured; }

  // Controls
  const byId = ids => (ids || '').split(/\s+/).map(i => document.getElementById(i)?.textContent || '').join(' ').trim();
  const label = el => el.getAttribute('aria-label')?.trim() || byId(el.getAttribute('aria-labelledby')) || el.title.trim();
  for (const el of drawn.filter(e => e.matches('input:not([type=hidden]),select,textarea')))
    if (!label(el) && !el.labels?.length && !/^(submit|reset|button|image)$/.test(el.type)) add('FIX', 'field-label', 'Field without a label. A placeholder disappears when people type.', el);
  const controls = drawn.filter(e => e.matches('a[href],button,[role=button],summary'));
  for (const el of controls) {
    const inside = el.textContent.trim() || [...el.querySelectorAll('img[alt],[aria-label],svg title')].some(e => e.getAttribute('alt') || e.getAttribute('aria-label') || e.textContent.trim());
    if (!label(el) && !inside) add('FIX', 'control-name', 'Button or link that a screen reader can\'t name.', el);
  }
  for (const el of [...controls, ...drawn.filter(e => e.matches('input:not([type=hidden]),select'))]) {
    const s = style(el), r = el.getBoundingClientRect();
    const area = el.matches('input[type=checkbox],input[type=radio]') && el.labels?.[0] ? el.labels[0].getBoundingClientRect() : r;
    const side = Math.min(area.width, area.height);
    if (s.display === 'inline' && el.parentElement.textContent.trim().length > el.textContent.trim().length + 10) continue;  // a link inside a sentence
    if (side < 23.5) add('FIX', 'tiny-target', 'Target smaller than 24px. Aim for about 44px.', el);
    else if (side < 40 && wide < 600) add('ASK', 'small-target', 'Target under about 44px on a phone. Is it used often, or near others?', el);
  }

  // Dead areas on wide screens: the largest block, up to one screen tall, with no text, picture or control in it
  if (wide >= 1000) {
    const step = 40, across = Math.floor(wide / step), down = Math.min(400, Math.floor(Math.max(root.scrollHeight, innerHeight) / step));
    const full = Array.from({ length: down }, () => new Uint8Array(across));
    const pinned = e => { for (let p = e; p && p !== document.body; p = p.parentElement) if (/fixed|sticky/.test(style(p).position)) return true; return false; };
    const fill = (r, el) => {
      const all = pinned(el);                                            // follows the reader down, so it fills every screen
      for (let y = all ? 0 : Math.max(0, Math.floor((r.top + scrollY) / step)); y < (all ? down : Math.min(down, Math.ceil((r.bottom + scrollY) / step))); y++)
        for (let x = Math.max(0, Math.floor(r.left / step)); x < Math.min(across, Math.ceil(r.right / step)); x++) full[y][x] = 1;
    };
    for (const el of texts) for (const n of el.childNodes) if (n.nodeType === 3 && n.data.trim()) {
      const range = document.createRange(); range.selectNodeContents(n); [...range.getClientRects()].forEach(r => fill(r, el));
    }
    drawn.filter(e => /^(IMG|SVG|CANVAS|VIDEO|IFRAME|INPUT|SELECT|TEXTAREA|BUTTON)$/i.test(e.tagName) || style(e).backgroundImage.includes('url(')).forEach(e => fill(e.getBoundingClientRect(), e));
    let best = { area: 0 };
    const tall = new Array(across).fill(0), most = Math.floor(innerHeight / step);
    for (let y = 0; y < down; y++) {
      for (let x = 0; x < across; x++) tall[x] = full[y][x] ? 0 : Math.min(most, tall[x] + 1);
      for (let x = 0; x < across; x++) for (let end = x, low = most; end < across && (low = Math.min(low, tall[end])); end++)
        if (low >= 6 && end - x + 1 >= across * .35 && low * (end - x + 1) > best.area) best = { area: low * (end - x + 1), w: end - x + 1, h: low, x, y: y - low + 1 };
    }
    if (best.area >= across * most * .24)
      add('ASK', 'dead-area', `About ${best.w * step} by ${best.h * step}px with nothing in it, ${best.x * step}px across and ${best.y * step}px down. Is that rest, or left over?`);
  }

  // Document
  for (const img of document.images) {
    if (!img.hasAttribute('alt')) add('FIX', 'img-alt', 'Image without alt text. Use alt="" if decorative.', img);
    if (img.complete && !img.naturalWidth && img.getAttribute('src')) add('FIX', 'broken-image', 'Image did not load.', img);
  }
  if (!root.lang) add('FIX', 'html-lang', 'Page has no lang attribute.');
  if (!document.title.trim()) add('FIX', 'page-title', 'Page has no title.');
  if (!document.querySelector('meta[name=viewport]')) add('FIX', 'viewport', 'No viewport meta tag, so phones show a shrunken desktop page.');
  const heads = drawn.filter(e => /^H[1-6]$/.test(e.tagName)), ones = heads.filter(h => h.tagName === 'H1');
  if (ones.length !== 1) add('ASK', 'one-h1', `Page has ${ones.length} visible h1 headings. One is usual.`);
  heads.forEach((h, i) => { if (i && h.tagName[1] - heads[i - 1].tagName[1] > 1) add('ASK', 'heading-skip', 'Heading level is skipped.', h); });

  return [...found.values()].sort((a, b) => (a.level !== 'FIX') - (b.level !== 'FIX'));
})()
