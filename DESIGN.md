# Fenderio design system

One identity, two modes. **Studio** is the portfolio and the engineering work.
**Arcade** is Fenderio Games. They share one mark, one type family and one
rule: a single accent per screen.

## The idea

The mark is an **F closed by a period**. The full stop means *done, shipped,
out the door*. That is the promise of the work ("I build the systems that get
an order out the door") and the habit of game jams, where the deadline does
not move.

The period is the signature. It ends the mark, the nav wordmark, the hero and
every section title, always in the accent colour. Nothing else gets that
colour as large type.

## The mark

Built on a 512 grid (16 cells of 32):

| Part | Box (x, y, w, h) |
|---|---|
| Stem | 140, 104, 84, 304 |
| Top arm | 140, 104, 236, 80 |
| Middle arm | 140, 230, 176, 72 |
| Period | circle at 330, 364, r 44, sitting on the baseline y = 408 |

The source of truth is `tools/brand/build.py`. It writes `favicon.svg` and
`assets/brand/*.svg`; `tools/brand/render.ps1` renders `favicon-32.png`,
`apple-touch-icon.png` and `assets/og-image.png`.

| File | Use |
|---|---|
| `favicon.svg`, `assets/brand/fenderio-icon.svg` | Dark tile: favicon, nav, avatars |
| `assets/brand/fenderio-icon-light.svg` | Light tile, on dark surfaces |
| `assets/brand/fenderio-mark.svg` | Mark alone, ink on light |
| `assets/brand/fenderio-mark-light.svg` | Mark alone, paper on dark |
| `assets/brand/fenderio-games-pixel.svg` | Arcade: 16×16 pixel mark, gold period |

**Rules**

- Clear space around the mark: one period diameter (88 units) on every side.
- Smallest size: 16 px. Below 24 px use the tile, not the bare mark.
- Do not move, recolour or resize the period on its own.
- No gradients, outlines, shadows or rotation on the mark.
- The Studio mark keeps its red period everywhere, even in Arcade
  surroundings. Only the pixel mark carries gold.

## Colour

| Token | Studio | Arcade | Role |
|---|---|---|---|
| `--canvas-soft` | `#fafafa` | `#14141f` | Page |
| `--canvas` | `#ffffff` | `#1c1d2b` | Cards |
| `--ink` | `#171717` | `#f2efe8` | Headings, primary buttons |
| `--body` | `#4d4d4d` | `#b9bad3` | Body text |
| `--brand` | `#e63b2e` kite red | `#f9c74f` gold | The period, dots, rules, progress lines |
| `--link` | `#c22a1e` | `#f9c74f` | Link text |
| `--link-deep` | `#b3261e` | `#ffd27a` | Small link text, hover |

Contrast (WCAG): `--brand` red is 4.0:1 on `#fafafa`, so it is for marks and
large type only. Text links use `--link` (5.5:1) or `--link-deep` (6.3:1).
Gold is 11:1 on `#14141f`; never put gold on a light surface.

Accent discipline:

- One accent per mode. Studio never shows gold; Arcade never shows red,
  except the Studio mark itself.
- Primary buttons stay ink. Red is never a button fill, because red in UI
  also reads as *error*.
- Error and success states keep their own colours (`#b42318`, `#0a7a3d`),
  separate from the brand red.

## Type

| Role | Family | Weight | Notes |
|---|---|---|---|
| Display, headings | Geist | 600 | Tracking −0.02 to −0.035em, period in `--brand` |
| Body | Geist | 400 | 15–17 px, line height 1.6 |
| Labels, numbers, code | Geist Mono | 400 | Uppercase labels, tracking +0.04em |

## Shape and depth

- Radius: 5 px (nav mark), 8 px (chips), 12–16 px (cards), pill for CTAs.
- Hairlines (`--hairline`) before shadows. Shadows are stacked and quiet
  (`--shadow-2` to `--shadow-lift`).
- The app-icon tile radius is 112/512 (22%).

## Motion

- The page fades to Arcade when the Games section is on screen and back when
  it leaves (`games.js`, one cross-fade).
- The hero rule under "out the door" draws once.
- Respect `prefers-reduced-motion`: show the end state, skip the draw.

## Arcade mode (Fenderio Games)

- Night `#14141f`, gold `#f9c74f`, cream `#f2efe8`, dusk `#34375a`.
- Pixel art at whole-pixel scales, `image-rendering: pixelated`.
- The studio splash (`studio/logo.js`) draws the FENDERIO letters with the
  gold ramp: face `#F9C74F`, highlight `#FFF3B0`, shade `#E8833A`.

### itch.io theme

| Setting | Value |
|---|---|
| Background | `#14141F` |
| Text | `#F2EFE8` |
| Link | `#F9C74F` |
| Button background | `#F9C74F` |
| Button text | `#171717` |
| Avatar | `assets/brand/fenderio-games-pixel.svg`, exported as PNG |

## Voice in the system

Titles are short statements that end with the red period: "Projects.",
"Let's talk.", "Out the door." Write them so the full stop is earned.
