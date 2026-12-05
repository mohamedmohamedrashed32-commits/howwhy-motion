/* Living Motion Engine v2.0 (Studio Vector & Narration-Synced) */
const C = {
  navy: '#0F1B33',
  navySoft: '#1E2D4D',
  orange: '#FF6B1A',
  sky: '#0EA5E9',
  teal: '#14B8A6',
  gold: '#F59E0B',
  crimson: '#E11D48',
  white: '#FFFFFF',
  board: '#FAFBFD',
  muted: '#64748B',
  cardBg: '#FFFFFF',
  border: '#E2E8F0'
};

const NS = 'http://www.w3.org/2000/svg';

// Built-in vector icons (100x100 viewBox) + icons.json fallback (24x24)
const ICONS = {
  bulb: 'M50 8C30 8 18 23 18 40c0 14 10 20 14 30h36c4-10 14-16 14-30C82 23 70 8 50 8Z M36 78h28 M40 88h20',
  robot: 'M22 34h56v44H22Z M50 34V18 M44 14h12 M36 50v6 M64 50v6 M38 66h24 M12 48v16 M88 48v16',
  brain: 'M50 20C40 8 20 14 22 32C8 38 10 60 24 62C22 80 42 90 50 76C58 90 78 80 76 62C90 60 92 38 78 32C80 14 60 8 50 20Z M50 20V76',
  phone: 'M30 8h40v84H30Z M30 20h40 M30 76h40 M46 84h8',
  chip: 'M28 28h44v44H28Z M40 40h20v20H40Z M38 28V12 M50 28V12 M62 28V12 M38 72v16 M50 72v16 M62 72v16 M28 38H12 M28 50H12 M28 62H12 M72 38h16 M72 50h16 M72 62h16',
  person: 'M50 12a17 17 0 1 0 .1 0Z M18 90c2-28 14-40 32-40s30 12 32 40',
  chat: 'M10 18h80v50H46L26 86V68H10Z M28 36h44 M28 50h30',
  gear: 'M50 32a18 18 0 1 0 .1 0Z M50 8v14 M50 78v14 M8 50h14 M78 50h14 M20 20l10 10 M70 70l10 10 M80 20L70 30 M30 70L20 80',
  globe: 'M50 10a40 40 0 1 0 .1 0Z M10 50h80 M50 10C26 30 26 70 50 90C74 70 74 30 50 10',
  rocket: 'M50 8C70 24 70 52 62 70H38C30 52 30 24 50 8Z M50 30a8 8 0 1 0 .1 0Z M38 56L22 78l18-6 M62 56l16 22-18-6 M44 78l6 16 6-16',
  money: 'M10 26h80v48H10Z M50 38a12 12 0 1 0 .1 0Z M20 36v6 M80 58v6',
  lock: 'M22 44h56v46H22Z M34 44V30a16 16 0 0 1 32 0v14 M50 60v14',
  search: 'M42 12a30 30 0 1 0 .1 0Z M64 64l26 26',
  question: 'M30 32C32 6 76 8 70 36C66 50 50 48 50 66 M50 82v6',
  check: 'M14 52l24 26 48-54',
  cross: 'M20 20l60 60 M80 20L20 80',
  bolt: 'M56 6L22 56h24l-6 38 38-54H52Z',
  data: 'M18 22c0-16 64-16 64 0s-64 16-64 0v56c0 16 64 16 64 0V22 M18 50c0 16 64 16 64 0'
};

const SLOTS = {
  hub: [[0, 30], [-255, -290], [255, -290], [-255, 360], [255, 360]],
  steps: [[0, -300], [0, -80], [0, 140], [0, 360]],
  flow: [[-260, -250], [260, -250], [-260, 190], [260, 190]],
  versus: [[-250, -60], [250, -60], [-250, 290], [250, 290]],
  split: [[-245, 20], [245, 20], [0, 360], [0, -280]],
  focus: [[0, -40], [0, 350], [-280, -310], [280, -310]],
  free: [[0, 0]]
};

const clamp = (x) => Math.max(0, Math.min(1, x));

// --- v3.0 helpers: keyframes and colour blending -------------------------
function hexToRgb(h) {
  if (!h || typeof h !== 'string') return [250, 251, 253];
  h = h.replace('#', '');
  if (h.length === 3) h = h.split('').map((c) => c + c).join('');
  const n = parseInt(h, 16);
  if (isNaN(n)) return [250, 251, 253];
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}
function mixHex(a, b, k) {
  const A = hexToRgb(a), B = hexToRgb(b);
  const c = A.map((v, i) => Math.round(v + (B[i] - v) * clamp(k)));
  return '#' + c.map((v) => v.toString(16).padStart(2, '0')).join('');
}
// Evaluate a keyframe list at local time `t`. Values not present fall back to `base`.
// x/y are absolute item positions (same space as the item's own x/y); scale/rotate/opacity are multipliers.
function evalKF(kf, t, base) {
  if (!Array.isArray(kf) || !kf.length) return base;
  const b = { x: 0, y: 0, scale: 1, rotate: 0, opacity: 1, ...(base || {}) };
  const pts = kf.map((k) => ({ ...b, ...k }));
  if (t <= (pts[0].t || 0)) return pts[0];
  if (t >= (pts[pts.length - 1].t || 0)) return pts[pts.length - 1];
  let i = 0;
  while (i < pts.length - 1 && t > (pts[i + 1].t || 0)) i++;
  const a = pts[i], c = pts[i + 1];
  const span = Math.max((c.t || 0) - (a.t || 0), 1e-4);
  // per-segment easing: a keyframe may carry ease: 'in' | 'out' | 'linear' | 'inout'
  // (default inout). A push transition needs both curves at once: the outgoing element
  // accelerates away (ease in) while the incoming one decelerates into place (ease out).
  const x = clamp((t - (a.t || 0)) / span);
  const curve = c.ease || 'inout';
  const k = curve === 'in' ? x * x * x
          : curve === 'out' ? easeOutCubic(x)
          : curve === 'linear' ? x
          : easeInOutCubic(x);
  const out = { ...a };
  for (const key in c) {
    if (key === 't') continue;
    out[key] = (typeof a[key] === 'number' && typeof c[key] === 'number') ? lerp(a[key], c[key], k) : c[key];
  }
  return out;
}
const lerp = (a, b, t) => a + (b - a) * t;
const easeOutCubic = (x) => 1 - Math.pow(1 - x, 3);
const easeInOutCubic = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const easeOutBack = (x) => 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2);
const spring = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.exp(-7.5 * x) * Math.cos(10 * x));

let P, svgRoot, bgRect, world, fx, uiLayer, captionText, captionBox, W, H;
let items = [], links = [], stations = [], events = [], meters = [], counters = [], flows = [], captions = [];

function el(tag, attrs = {}, parent) {
  const e = document.createElementNS(NS, tag);
  for (const k in attrs) {
    if (attrs[k] !== undefined && attrs[k] !== null) e.setAttribute(k, attrs[k]);
  }
  if (parent) parent.appendChild(e);
  return e;
}

function resolveColor(c, fallback) {
  if (!c) return fallback;
  return C[c] || c;
}

function addText(parent, str, size, fill, y = 0, max = 720, opts = {}) {
  const t = el('text', {
    x: opts.x || 0,
    y,
    'text-anchor': opts.anchor || 'middle',
    'font-size': size,
    'font-weight': opts.weight || 800,
    fill,
    direction: opts.dir || (P.lang === 'ar' ? 'rtl' : 'ltr'),
    'unicode-bidi': 'plaintext'
  }, parent);
  t.textContent = str;
  try {
    const w = t.getBBox().width;
    if (w > max && w > 0) t.setAttribute('font-size', (size * max) / w);
  } catch (_) {}
  return t;
}

function strokePath(parent, d, color, width, dash = true) {
  const attrs = {
    d,
    fill: 'none',
    stroke: color,
    'stroke-width': width,
    'stroke-linecap': 'round',
    'stroke-linejoin': 'round'
  };
  if (dash) {
    attrs.pathLength = 1;
    attrs['stroke-dasharray'] = '1 1';
  }
  return el('path', attrs, parent);
}

function buildIcon(parent, name, color, size) {
  const g = el('g', {}, parent);
  if (ICONS[name]) {
    const a = el('g', { transform: `scale(${size / 100}) translate(-50 -50)` }, g);
    return [strokePath(a, ICONS[name], color, 6)];
  }
  if (P.lib && P.lib[name]) {
    const a = el('g', {
      transform: `scale(${size / 24}) translate(-12 -12)`,
      fill: 'none',
      stroke: color,
      'stroke-width': 1.8,
      'stroke-linecap': 'round',
      'stroke-linejoin': 'round'
    }, g);
    a.innerHTML = P.lib[name];
    return [...a.children].map((c) => {
      c.setAttribute('pathLength', 1);
      c.setAttribute('stroke-dasharray', '1 1');
      return c;
    });
  }
  return [];
}

function defineDefs(svg) {
  const defs = el('defs', {}, svg);
  // Subtle studio whiteboard dot grid
  const pat = el('pattern', { id: 'studio-grid', width: 48, height: 48, patternUnits: 'userSpaceOnUse' }, defs);
  el('circle', { cx: 24, cy: 24, r: 1.6, fill: C.navy, opacity: 0.06 }, pat);

  // Soft elevation shadow for cards and hero panels
  const f = el('filter', { id: 'card-shadow', x: '-20%', y: '-20%', width: '140%', height: '140%' }, defs);
  el('feDropShadow', { dx: 0, dy: 12, stdDeviation: 16, 'flood-color': '#0F1B33', 'flood-opacity': 0.10 }, f);

  // Glow filter for active focal nodes / signals
  const glow = el('filter', { id: 'soft-glow', x: '-40%', y: '-40%', width: '180%', height: '180%' }, defs);
  el('feGaussianBlur', { stdDeviation: 8, result: 'blur' }, glow);
  const merge = el('feMerge', {}, glow);
  el('feMergeNode', { in: 'blur' }, merge);
  el('feMergeNode', { in: 'SourceGraphic' }, merge);

  // Arrowhead marker
  const mk = el('marker', {
    id: 'arrow-head',
    viewBox: '0 0 12 12',
    refX: 9,
    refY: 6,
    markerWidth: 7,
    markerHeight: 7,
    orient: 'auto-start-reverse'
  }, defs);
  el('path', { d: 'M1 1L11 6L1 11z', fill: C.sky }, mk);
}

function setup(p) {
  P = p;
  [W, H] = p.format === '16:9' ? [1920, 1080] : [1080, 1920];
  svgRoot = document.getElementById('s');
  svgRoot.innerHTML = '';
  svgRoot.setAttribute('width', W);
  svgRoot.setAttribute('height', H);
  svgRoot.setAttribute('viewBox', `0 0 ${W} ${H}`);
  Object.assign(C, p.colors || {});

  items = [];
  links = [];
  stations = [];
  events = [];
  meters = [];
  counters = [];
  flows = [];
  captions = [];

  defineDefs(svgRoot);
  bgRect = el('rect', { width: W, height: H, fill: C.board }, svgRoot);
  el('rect', { width: W, height: H, fill: 'url(#studio-grid)' }, svgRoot);

  world = el('g', {}, svgRoot);
  fx = el('g', {}, world);

  let t0 = 0;
  p.stations.forEach((s, i) => {
    // Spatial world coordinates (staggered editorial canvas)
    const pos = s.pos || { x: (i % 2 === 0 ? 0 : 1200), y: i * 1450 };
    const st = {
      ...s,
      x: pos.x,
      y: pos.y,
      start: t0,
      end: t0 + s.duration,
      bg: resolveColor(s.bg, C.board),
      bgPrev: i > 0 ? resolveColor(p.stations[i - 1].bg, C.board) : resolveColor(s.bg, C.board),
      dark: s.bg === 'navy' || s.dark === true
    };
    t0 = st.end;
    stations.push(st);

    // Build kinetic caption cues from station captions or narration text
    if (Array.isArray(s.captions)) {
      s.captions.forEach((cap) => {
        captions.push({
          start: st.start + (cap.at || 0),
          end: st.start + (cap.end || s.duration - 0.1),
          text: cap.text
        });
      });
    } else if (s.say) {
      captions.push({ start: st.start + 0.08, end: st.end - 0.1, text: s.say });
    }

    // Scene-to-scene connecting path (drawn cleanly when transitioning)
    if (i > 0 && p.draw_links !== false) {
      const a = stations[i - 1];
      const d = `M${a.x} ${a.y + 620} C${a.x} ${a.y + 920} ${st.x} ${st.y - 920} ${st.x} ${st.y - 620}`;
      links.push({ p: strokePath(fx, d, C.sky, 6, true), at: st.start - 0.25 });
    }

    const g = el('g', { transform: `translate(${st.x} ${st.y})` }, world);
    st.g = g;   // kept so render() can show only the active station

    // Optional studio chapter eyebrow + main title
    const titleGroup = el('g', {}, g);
    const titleColor = st.dark ? C.white : C.navy;
    if (s.eyebrow) {
      const eb = el('rect', { x: -160, y: -690, width: 320, height: 46, rx: 23, fill: C.orange }, titleGroup);
      addText(titleGroup, s.eyebrow, 26, C.white, -658, 290);
      items.push({ g: titleGroup, x: 0, y: 0, at: Math.max(0, st.start - 0.5), enter: 'rise', i: items.length, stIndex: i, baseOpacity: 1 });
    } else {
      items.push({ g: titleGroup, x: 0, y: 0, at: Math.max(0, st.start - 0.5), enter: 'rise', i: items.length, stIndex: i, baseOpacity: 1 });
    }
    if (s.title) {
      const bar = el('rect', { x: -420, y: -620, width: 840, height: 112, rx: 20, fill: st.dark ? C.navySoft : C.white, filter: 'url(#card-shadow)', stroke: st.dark ? C.sky : C.border, 'stroke-width': 2 }, titleGroup);
      el('rect', { x: -420, y: -620, width: 14, height: 112, rx: 7, fill: C.orange }, titleGroup);
      addText(titleGroup, s.title, 54, titleColor, -546, 760);
    }

    // Subtle studio transition SFX (only on station entry, never noisy)
    events.push({ t: st.start, sfx: i === 0 ? 'reveal' : 'transition' });

    const slots = SLOTS[s.layout] || SLOTS.free;
    (s.items || []).forEach((it, k) => {
      const fallbackPos = slots[k % slots.length] || [0, 0];
      const x = it.x !== undefined ? it.x : fallbackPos[0];
      const y = it.y !== undefined ? it.y : fallbackPos[1];
      const outer = el('g', {}, g);   // position applied once, in render (was applied twice: 2x offset)
      const inner = el('g', {}, outer);
      const col = resolveColor(it.color, [C.orange, C.sky, C.teal, C.navy][k % 4]);
      const at = st.start + (it.at || 0);
      const fg = st.dark ? C.white : C.navy;
      let draws = [];

      if (it.type === 'svg' || it.type === 'scene') {
        // Custom multi-path studio illustration!
        const scale = it.scale || 1;
        const sg = el('g', { transform: `scale(${scale})` }, inner);
        if (it.paths && Array.isArray(it.paths)) {
          it.paths.forEach((pt, pi) => {
            const pCol = resolveColor(pt.stroke, st.dark ? C.white : C.navy);
            const pFill = pt.fill ? resolveColor(pt.fill, 'none') : 'none';
            const pe = el('path', {
              d: pt.d,
              fill: pFill,
              'fill-opacity': pFill === 'none' ? 0 : 0,
              stroke: pCol,
              'stroke-width': pt.width || 5,
              'stroke-linecap': 'round',
              'stroke-linejoin': 'round',
              pathLength: 1,
              'stroke-dasharray': '1 1'
            }, sg);
            draws.push({ el: pe, delay: pt.delay || pi * 0.12, dur: pt.dur || 0.65, hasFill: pFill !== 'none', fillTarget: pt.fillOpacity ?? 1 });
          });
        } else if (it.svg) {
          sg.innerHTML = it.svg;
          [...sg.querySelectorAll('path,circle,rect,line,polyline,polygon')].forEach((pe, pi) => {
            pe.setAttribute('pathLength', 1);
            pe.setAttribute('stroke-dasharray', '1 1');
            draws.push({ el: pe, delay: pi * 0.08, dur: 0.55, hasFill: false, fillTarget: 1 });
          });
        }
        if (it.text) addText(inner, it.text, it.fontSize || 42, fg, it.textY || 220, it.maxWidth || 680, { dir: it.dir });
      } else if (it.type === 'flow' || it.type === 'connector') {
        // Animated directional Bezier connector with optional flowing data pulse
        const [x1, y1] = it.from || [-180, 0];
        const [x2, y2] = it.to || [180, 0];
        const cx = (x1 + x2) / 2 + (it.bendX || 0);
        const cy = (y1 + y2) / 2 + (it.bendY || -80);
        const d = `M${x1} ${y1} Q${cx} ${cy} ${x2} ${y2}`;
        const pathEl = strokePath(inner, d, col, it.width || 6, true);
        if (it.arrow !== false) pathEl.setAttribute('marker-end', 'url(#arrow-head)');
        draws.push({ el: pathEl, delay: 0, dur: it.dur || 0.6, hasFill: false });
        if (it.pulse) {
          const dot = el('circle', { r: 9, fill: C.orange, filter: 'url(#soft-glow)', opacity: 0 }, inner);
          flows.push({ path: pathEl, dot, at: at + 0.35, dur: it.pulseDur || 1.2 });
        }
        if (it.text) addText(inner, it.text, 34, fg, (y1 + y2) / 2 - 35, 360);
      } else if (it.type === 'meter' || it.type === 'bar') {
        // Animated probability / progress / comparison bar
        const w = it.width || 560;
        const h = it.height || 54;
        const val = clamp((it.value ?? 75) / 100);
        if (it.label) addText(inner, it.label, 38, fg, -h / 2 - 20, w, { anchor: 'middle' });
        el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: h / 2, fill: st.dark ? '#1E293B' : '#E2E8F0' }, inner);
        const fillRect = el('rect', { x: -w / 2, y: -h / 2, width: 0, height: h, rx: h / 2, fill: col }, inner);
        const pctText = addText(inner, '0%', 32, C.white, 11, 140);
        meters.push({ rect: fillRect, targetW: w * val, pctEl: pctText, targetPct: Math.round(val * 100), at: at + 0.15, dur: it.dur || 0.8 });
      } else if (it.type === 'card' || it.type === 'callout') {
        const w = it.width || 460;
        const h = it.height || 160;
        el('rect', {
          x: -w / 2, y: -h / 2, width: w, height: h, rx: 24,
          fill: st.dark ? C.navySoft : C.cardBg,
          stroke: col, 'stroke-width': 4,
          filter: 'url(#card-shadow)'
        }, inner);
        el('rect', { x: -w / 2, y: -h / 2, width: 16, height: h, rx: 8, fill: col }, inner);
        if (it.title) addText(inner, it.title, 34, col, -h / 2 + 52, w - 70);
        if (it.text) addText(inner, it.text, it.fontSize || 42, fg, it.title ? 28 : 14, w - 70);
      } else if (it.type === 'icon') {
        const r = it.size ? it.size * 0.65 : 105;
        el('circle', { r, fill: st.dark ? C.navySoft : C.white, stroke: col, 'stroke-width': 8, filter: 'url(#card-shadow)' }, inner);
        const iconPaths = buildIcon(inner, it.icon, st.dark ? C.white : C.navy, r * 1.15);
        iconPaths.forEach((pe, pi) => draws.push({ el: pe, delay: pi * 0.08, dur: 0.55, hasFill: false }));
        if (it.text) addText(inner, it.text, 44, fg, r + 60, 420);
      } else if (it.type === 'number') {
        const numEl = addText(inner, it.text || '0', it.fontSize || 120, col, 35, 480);
        if (it.to !== undefined) {
          counters.push({
            el: numEl,
            from: it.from || 0,
            to: it.to,
            prefix: it.prefix || '',
            suffix: it.suffix || '',
            at: at + 0.1,
            dur: it.dur || 0.9
          });
        }
        if (it.label) addText(inner, it.label, 44, fg, 108, 460);
      } else if (it.type === 'image') {
        const iw = it.width || 360;
        const ih = it.height || 360;
        const r = it.radius || 0;
        let host = inner;
        if (r > 0) {
          const cid = 'clip-' + i + '-' + k;
          const cp = el('clipPath', { id: cid }, svgRoot.querySelector('defs'));
          el('rect', { x: -iw / 2, y: -ih / 2, width: iw, height: ih, rx: r, ry: r }, cp);
          host = el('g', { 'clip-path': `url(#${cid})` }, inner);
        }
        el('image', {
          href: it.src, x: -iw / 2, y: -ih / 2, width: iw, height: ih,
          preserveAspectRatio: it.fit === 'cover' ? 'xMidYMid slice' : 'xMidYMid meet'
        }, host);
        if (it.border) el('rect', { x: -iw / 2, y: -ih / 2, width: iw, height: ih, rx: r, fill: 'none', stroke: it.border, 'stroke-width': it.borderWidth || 4 }, inner);
        if (it.text) addText(inner, it.text, 44, fg, ih / 2 + 58, 480);
      } else if (it.type === 'text') {
        const tcol = resolveColor(it.color, st.dark ? C.white : C.navy);
        addText(inner, it.text || '', it.fontSize || 56, tcol, it.textY || 0, it.maxWidth || 760, {
          anchor: it.anchor || 'middle', weight: it.weight || 800, dir: it.dir
        });
      } else {
        // word / bubble
        const w = it.width || 440;
        const h = it.height || 136;
        el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: it.type === 'bubble' ? h / 2 : 24, fill: col, filter: 'url(#card-shadow)' }, inner);
        if (it.type === 'bubble') el('path', { d: `M-70 ${h / 2 - 8}L-105 ${h / 2 + 56}L-12 ${h / 2 - 2}Z`, fill: col }, inner);
        addText(inner, it.text || '', it.fontSize || 50, col === C.sky || col === C.white ? C.navy : C.white, 17, w - 50);
      }

      // Optional hand-drawn ink annotation (circle, underline, cross)
      if (it.mark) {
        const m = it.mark === 'circle'
          ? 'M-15 -140 C165 -155 210 85 35 145 C-135 200 -215 -15 -135 -110 C-95 -145 -35 -155 35 -140'
          : it.mark === 'cross'
          ? 'M-110 -110 L110 110 M110 -110 L-110 110'
          : 'M-180 95 Q0 118 180 90';
        const mp = strokePath(inner, m, it.mark === 'cross' ? C.crimson : C.orange, 12, true);
        const mt = at + 0.55;
        items.push({ mark: mp, at: mt, stIndex: i });
        if (it.mark === 'cross') events.push({ t: mt, sfx: 'hit_soft' });
        else events.push({ t: mt, sfx: 'ink' });
      }

      items.push({
        g: inner,
        x, y,
        at,
        enter: it.enter || (draws.length ? 'draw' : 'rise'),
        draws,
        kf: it.kf || null,
        exit: it.exit !== undefined ? st.start + it.exit : null,
        dimAt: it.dimAt !== undefined ? st.start + it.dimAt : null,
        baseOpacity: it.opacity ?? 1,
        stIndex: i
      });

      if (it.sfx) events.push({ t: at, sfx: it.sfx });
    });
  });

  // Kinetic narration caption bar in bottom safe area (9:16 friendly)
  if (p.show_captions !== false && captions.length > 0) {
    uiLayer = el('g', { transform: `translate(${W / 2} ${H - 210})` }, svgRoot);
    captionBox = el('rect', {
      x: -440, y: -56, width: 880, height: 112, rx: 28,
      fill: 'rgba(15, 27, 51, 0.88)',
      filter: 'url(#card-shadow)'
    }, uiLayer);
    captionText = addText(uiLayer, '', 40, C.white, 14, 810, { weight: 700 });
  }

  const total = t0 + 1.8;
  events.push({ t: t0, sfx: 'resolve' });
  P.total = total;
  P.body = t0;
  return { total, events, W, H };
}

function getCamera(t) {
  let i = stations.findIndex((s) => t < s.end);
  if (i < 0) i = stations.length - 1;
  const st = stations[i];
  const baseZ = P.format === '16:9' ? 0.78 : 1;
  const stZ = (st.camera && st.camera.zoom) || baseZ;
  let c = { x: st.x + ((st.camera && st.camera.x) || 0), y: st.y + ((st.camera && st.camera.y) || 0), z: stZ };
  if (st.camera && Array.isArray(st.camera.kf) && st.camera.kf.length) {
    const v = evalKF(st.camera.kf, t - st.start, { x: (st.camera.x || 0), y: (st.camera.y || 0), zoom: stZ });
    c = { x: st.x + v.x, y: st.y + v.y, z: v.zoom };
  }

  // Smooth cinematic transition between stations (no constant wobble!)
  if (i > 0) {
    const k = clamp((t - st.start) / 0.65);
    const prev = stations[i - 1];
    const prevZ = (prev.camera && prev.camera.zoom) || baseZ;
    const prevX = prev.x + ((prev.camera && prev.camera.x) || 0);
    const prevY = prev.y + ((prev.camera && prev.camera.y) || 0);
    const e = easeInOutCubic(k);
    c.x = lerp(prevX, c.x, e);
    c.y = lerp(prevY, c.y, e);
    c.z = lerp(prevZ, c.z, e) * (1 - 0.16 * Math.sin(Math.PI * k));
  }

  // Gentle deliberate push-in during station hold (3% max, smooth)
  const stProg = clamp((t - st.start) / Math.max(st.end - st.start, 0.1));
  c.z *= 1 + 0.03 * easeOutCubic(stProg);

  // Final overview pull-back at the end
  if (P.end_pullback === true && t > P.body) {
    const e = easeInOutCubic(clamp((t - P.body) / 1.1));
    const xs = stations.map((s) => s.x), ys = stations.map((s) => s.y);
    const bw = Math.max(...xs) - Math.min(...xs) + 1200;
    const bh = Math.max(...ys) - Math.min(...ys) + 1500;
    const cx = (Math.min(...xs) + Math.max(...xs)) / 2;
    const cy = (Math.min(...ys) + Math.max(...ys)) / 2;
    const fitZ = Math.min(W / bw, H / bh) * 0.92;
    c.x = lerp(c.x, cx, e);
    c.y = lerp(c.y, cy, e);
    c.z = lerp(c.z, fitZ, e);
  }
  return c;
}

function render(t) {
  // Update background tint smoothly per active station
  let activeIdx = stations.findIndex((s) => t < s.end);
  if (activeIdx < 0) activeIdx = stations.length - 1;
  // Only the active station is on screen: stations share one frame position, so
  // anything left visible would stack on top of the beat being watched.
  stations.forEach((s, k) => { if (s.g) s.g.style.display = k === activeIdx ? '' : 'none'; });
  if (stations[activeIdx]) {
    const st = stations[activeIdx];
    const sinceStart = t - st.start;
    if (sinceStart < 0.4 && activeIdx > 0 && st.bg !== st.bgPrev) {
      bgRect.setAttribute('fill', mixHex(st.bgPrev, st.bg, sinceStart / 0.4));
    } else {
      bgRect.setAttribute('fill', st.bg);
    }
  }

  const c = getCamera(t);
  world.setAttribute('transform', `translate(${W / 2} ${H / 2}) scale(${c.z}) translate(${-c.x} ${-c.y})`);

  // Links between stations
  links.forEach((l) => {
    const k = clamp((t - l.at) / 0.65);
    l.p.style.strokeDashoffset = 1 - easeInOutCubic(k);
    l.p.style.opacity = k > 0 ? 0.75 : 0;
  });

  // Items choreography
  items.forEach((it) => {
    if (it.mark) {
      const k = clamp((t - it.at) / 0.38);
      it.mark.style.strokeDashoffset = 1 - easeOutCubic(k);
      it.mark.style.opacity = k > 0 ? 1 : 0;
      return;
    }

    const d = t - it.at;
    if (d < 0) {
      it.g.style.opacity = 0;
      return;
    }

    const k = clamp(d / 0.48);
    let s = 1, dx = 0, dy = 0, r = 0, op = it.baseOpacity;

    if (it.enter === 'pop') s = spring(clamp(d / 0.65));
    else if (it.enter === 'slam') { s = lerp(1.35, 1, easeOutCubic(clamp(d / 0.28))); op *= clamp(d / 0.12); }
    else if (it.enter === 'rise') { dy = 48 * (1 - easeOutCubic(k)); op *= easeOutCubic(clamp(d / 0.25)); }
    else if (it.enter === 'drop') { dy = -120 * (1 - easeOutBack(k)); op *= clamp(d / 0.2); }
    else if (it.enter === 'slide_left') { dx = 180 * (1 - easeOutCubic(k)); op *= clamp(d / 0.25); }
    else if (it.enter === 'slide_right') { dx = -180 * (1 - easeOutCubic(k)); op *= clamp(d / 0.25); }
    else if (it.enter === 'draw') { s = lerp(0.96, 1, easeOutCubic(k)); op *= clamp(d / 0.15); }
    else if (it.enter === 'fade') { op *= easeOutCubic(k); }

    // Rack focus dimming when later elements take center stage
    if (it.dimAt !== null && t >= it.dimAt) {
      const dk = clamp((t - it.dimAt) / 0.35);
      op = lerp(op, 0.28, easeOutCubic(dk));
    }

    // v3.0: continuous keyframe motion (absolute item position) + exit fade
    let px = it.x + dx, py = it.y + dy;
    if (it.kf) {
      const v = evalKF(it.kf, t - it.at, { x: it.x, y: it.y, scale: 1, rotate: 0, opacity: 1 });
      px = v.x + dx; py = v.y + dy;
      s *= v.scale; r += v.rotate; op *= v.opacity;
    }
    if (it.exit !== null && t >= it.exit) {
      op *= 1 - clamp((t - it.exit) / 0.25);
    }

    it.g.setAttribute('transform', `translate(${px} ${py}) rotate(${r}) scale(${Math.max(s, 0.001)})`);
    it.g.style.opacity = op;

    // Progressive vector path drawing + fill reveal
    if (it.draws && it.draws.length) {
      it.draws.forEach((dr) => {
        const pd = d - dr.delay;
        const pk = clamp(pd / dr.dur);
        dr.el.style.strokeDashoffset = 1 - easeInOutCubic(pk);
        if (dr.hasFill) {
          const fk = clamp((pd - dr.dur * 0.55) / 0.3);
          dr.el.setAttribute('fill-opacity', (dr.fillTarget || 1) * easeOutCubic(fk));
        }
      });
    }
  });

  // Animated meters / probability bars
  meters.forEach((m) => {
    const k = easeOutCubic(clamp((t - m.at) / m.dur));
    m.rect.setAttribute('width', m.targetW * k);
    m.pctEl.textContent = `${Math.round(m.targetPct * k)}%`;
  });

  // Animated numeric counters
  counters.forEach((ct) => {
    const k = easeOutCubic(clamp((t - ct.at) / ct.dur));
    const val = Math.round(lerp(ct.from, ct.to, k));
    ct.el.textContent = `${ct.prefix}${val.toLocaleString('en-US')}${ct.suffix}`;
  });

  // Flowing signal particles along connectors
  flows.forEach((fl) => {
    const d = t - fl.at;
    if (d < 0) { fl.dot.setAttribute('opacity', 0); return; }
    const loopT = (d % fl.dur) / fl.dur;
    try {
      const len = fl.path.getTotalLength();
      const pt = fl.path.getPointAtLength(len * easeInOutCubic(loopT));
      fl.dot.setAttribute('cx', pt.x);
      fl.dot.setAttribute('cy', pt.y);
      fl.dot.setAttribute('opacity', Math.sin(Math.PI * loopT));
    } catch (_) {}
  });

  // Live narration captions
  if (uiLayer && captionText) {
    const activeCap = captions.find((c) => t >= c.start && t <= c.end);
    if (activeCap) {
      uiLayer.style.opacity = 1;
      captionText.textContent = activeCap.text;
    } else {
      uiLayer.style.opacity = 0;
    }
  }
}
