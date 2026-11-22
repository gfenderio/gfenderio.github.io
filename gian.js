// ---------------------------------------------------------
// Gian between the pages
//
// Gian, the bear from PUTUS!, turns up in two places outside the games
// section: in the hero next to a parcel, and at the contact card. He only
// uses frames from his own sprite sheet (studio/gian-sheet.js, drawn by
// Putus art/gian.lua), so he looks like the same bear as in the game.
//
//   <canvas data-gian="hero" data-scale="5" data-scale-sm="3">  hops beside the parcel
//   <canvas data-gian="contact" data-scale="4">  waves
//
// Idle is never still: two-frame breathing plus a blink now and then.
// Hover or tap plays his move. Every canvas is sized in device pixels with
// a whole-number scale, so each sprite pixel is the same size on screen.
// Reduced motion: he stands still on his first frame.
// ---------------------------------------------------------
import { GIAN_SHEET, GIAN_W, GIAN_H, GF } from './studio/gian-sheet.js?v=20261117a';

const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

// The parcel, in the PUTUS palette (art/lib.lua): ink outline, kraft faces,
// shade on the right and bottom (light from the top left), paper tape.
const BOX = [
  'KKKKKKKKK',
  'KlllTlllK',
  'KmmmTmmSK',
  'KmmmmmmSK',
  'KmmmmmmSK',
  'KSSSSSSSK',
  'KKKKKKKKK',
];
const BOX_COL = { K: '#2B2D42', l: '#EAD7B7', m: '#E8C9A0', S: '#C9A982', T: '#F2EFE8' };

// Scene sizes in sprite pixels. Room above Gian for the hop.
const SCENES = {
  hero: { w: GIAN_W + 2 + BOX[0].length, h: GIAN_H + 4, gx: 0, box: true },
  contact: { w: GIAN_W, h: GIAN_H + 1, gx: 0, box: false },
};

// Moves: a list of [frame, seconds, lift, dw, dh]. lift raises the feet;
// dw/dh squash or stretch him by whole pixels with the feet planted.
const MOVES = {
  hero: [
    [GF.crouch, 0.12, 0, 1, -1],
    [GF.jump, 0.1, 2, -1, 1],
    [GF.air, 0.16, 3, 0, 0],
    [GF.jump, 0.08, 1, 0, 0],
    [GF.land, 0.1, 0, 1, -1],
    [GF.cheer, 0.4, 0, 0, 0],
  ],
  contact: [
    [GF.wave, 0.16], [GF.idle, 0.12], [GF.wave, 0.16], [GF.idle, 0.12],
    [GF.wave, 0.16], [GF.idle, 0.12], [GF.wave, 0.3],
  ],
};

const sheet = new Image();
sheet.src = GIAN_SHEET;

function setup(canvas) {
  const kind = canvas.dataset.gian;
  const sc = SCENES[kind];
  if (!sc) return;
  const ctx = canvas.getContext('2d');
  let k = 1;

  function fit() {
    const dpr = window.devicePixelRatio || 1;
    const small = window.innerWidth <= 760 && canvas.dataset.scaleSm;
    const scale = Number(small || canvas.dataset.scale) || 4;
    k = Math.max(1, Math.round(scale * dpr));
    canvas.width = sc.w * k;
    canvas.height = sc.h * k;
    canvas.style.width = (sc.w * k) / dpr + 'px';
    canvas.style.height = (sc.h * k) / dpr + 'px';
  }

  let move = null, moveT = 0, last = 0, boxHop = 0;
  let nextBlink = 2 + Math.random() * 3, blinkT = -1;
  let visible = false, raf = 0;

  function play() {
    if (reduce || move) return;
    move = MOVES[kind];
    moveT = 0;
  }

  function pose(t) {
    if (move) {
      let acc = 0;
      for (const step of move) {
        acc += step[1];
        if (moveT < acc) return { f: step[0], lift: step[2] || 0, dw: step[3] || 0, dh: step[4] || 0 };
      }
      move = null;
      if (kind === 'hero') boxHop = 0.14; // the parcel jumps a little when he lands
    }
    if (blinkT >= 0) return { f: GF.blink, lift: 0, dw: 0, dh: 0 };
    return { f: (t % 1.1) < 0.55 ? GF.idle : GF.idle2, lift: 0, dw: 0, dh: 0 };
  }

  function draw(t) {
    ctx.imageSmoothingEnabled = false;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    const floor = sc.h;
    if (sc.box) {
      const bx = sc.gx + GIAN_W + 2, by = floor - BOX.length - (boxHop > 0 ? 1 : 0);
      for (let y = 0; y < BOX.length; y++) {
        for (let x = 0; x < BOX[y].length; x++) {
          ctx.fillStyle = BOX_COL[BOX[y][x]];
          ctx.fillRect((bx + x) * k, (by + y) * k, k, k);
        }
      }
    }
    if (!sheet.complete) return;
    const p = pose(t);
    const w = GIAN_W + p.dw, h = GIAN_H + p.dh;
    const x = sc.gx - Math.floor(p.dw / 2), y = floor - h - p.lift;
    ctx.drawImage(sheet, p.f * GIAN_W, 0, GIAN_W, GIAN_H, x * k, y * k, w * k, h * k);
  }

  function frame(now) {
    raf = 0;
    const t = now / 1000;
    const dt = last ? Math.min(0.1, t - last) : 0;
    last = t;
    if (move) moveT += dt;
    if (boxHop > 0) boxHop -= dt;
    if (blinkT >= 0) { blinkT += dt; if (blinkT > 0.13) blinkT = -1; }
    else if ((nextBlink -= dt) <= 0) { blinkT = 0; nextBlink = 2.5 + Math.random() * 3; }
    draw(t);
    if (visible) raf = requestAnimationFrame(frame);
  }

  function wake() {
    if (!raf && !reduce) { last = 0; raf = requestAnimationFrame(frame); }
  }

  fit();
  sheet.decode ? sheet.decode().then(() => draw(0), () => {}) : (sheet.onload = () => draw(0));
  draw(0);

  window.addEventListener('resize', () => { fit(); draw(performance.now() / 1000); });

  let greeted = false;
  new IntersectionObserver((entries) => {
    visible = entries[0].isIntersecting;
    if (!visible) return;
    wake();
    // Say hello once, the first time each one comes into view.
    if (!greeted && kind !== 'hero') { greeted = true; setTimeout(play, 500); }
  }).observe(canvas);

  const host = canvas.closest('[data-gian-host]') || canvas;
  host.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') play(); });
  canvas.addEventListener('click', play);
  // slip.js asks for the hop when the parcel goes out the door.
  canvas.addEventListener('gian-play', play);
}

document.querySelectorAll('canvas[data-gian]').forEach(setup);
