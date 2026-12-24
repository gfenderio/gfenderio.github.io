// Viking longship (THE LAST PIXEL), side view facing right, drawn by code in the studio palette.
// Red and white striped square sail on a yard, the last pixel burning cyan at the masthead, a row of
// round shields along the gunwale, a serpent prow at the bow and a curled stern. No runes or emblems.
// Same rules as the characters: ink outline, light from the upper left, shade right and bottom.
import { PAL } from './logo.js?v=20261225a';

const C = {
  K: PAL.ink, W: PAL.woodL, w: PAL.wood, d: PAL.woodD, M: PAL.woodD,
  R: PAL.sail, r: PAL.sailD, S: PAL.cream, s: PAL.dim2, C: PAL.lastPixel,
  G: PAL.face, g: PAL.shade, B: PAL.glassD, b: PAL.ink, E: PAL.night,
};

const SAIL = [
  '............KCK.............',
  '.....KwwwwwwwwwwwwwwwK......',
  '......KRRSSRRSSRRSSRK..KKK..',
  '......KRRSSRRSSRRSSrK.KWWwK.',
  '......KRRSSRRSSRRSSrK.KWEwwK',
  '......KRRSSRRSSRRSSrK.KwwKK.',
  '......KRRSSRRSSRRSSrK.KwdK..',
  '......KrrssrrssrrssrK.KwdK..',
  '......KKKKKKKKKKKKKKK.KwdK..',
];
const HULL = [
  'KK...........M.......KwdK...',
  'KWK..........M......KwdK....',
  'KWdKKKKKKKKKKKKKKKKKKwdK....',
  '.KWGgBbGgBbGgBbGgBbGgWwdK...',
  '..KWWWWWWWWWWWWWWWWWWWwwdK..',
  '...KwwwwwwwwwwwwwwwwwwddK...',
  '....KddddddddddddddddddK....',
  '.....KKKKKKKKKKKKKKKKKK.....',
];
export const SHIP_W = 28, SHIP_H = SAIL.length + HULL.length; // 28 x 17
export const SHIP_DRAFT = 3; // rows of hull below the waterline

const paint = (px, rows, x0, y0) => rows.forEach((r, y) => { for (let x = 0; x < r.length; x++) if (r[x] !== '.') px(x0 + x, y0 + y, C[r[x]]); });

// x, water: left edge and waterline in logo pixels. rock tips the sail 1 px forward on a swell;
// billow (0/1) puffs the sail's lee edge out a pixel.
export function drawLongship(px, x, water, rock = 0, billow = 0) {
  const top = water + SHIP_DRAFT - SHIP_H;
  paint(px, HULL, x, top + SAIL.length);
  paint(px, SAIL, x + rock, top);
  if (billow) for (let y = 3; y < 8; y++) px(x + rock + 21, top + y, y === 7 ? C.r : C.R), px(x + rock + 22, top + y, C.K);
}
