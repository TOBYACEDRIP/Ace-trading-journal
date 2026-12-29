# The kit

`living.js` is one 45 KB file with no dependencies. It reads `data-` attributes from ordinary HTML and runs everything on one clock. `living.css` holds only what is needed for it to work. The readable source is in `assets/kit/src`.

**Contents:** start · tracks and beats · colour · words · photo · cards · wave · portal · grow · live demo · companion · status · tilt · 3D · from code · your own parts · rebuilding

## Start

```html
<link rel="stylesheet" href="kit/living.css">
<main data-living> … </main>
<script src="kit/living.js"></script>
<script>const page = Living.mount("[data-living]");</script>
```
Or `<script src="kit/living.js" data-auto></script>` and nothing else.

`Living.mount(element, options)`:

| Option | Default | What |
|---|---|---|
| `glide` | 9 | How closely scenes follow the scroll. 7 floats, 14 is tight |
| `phone` | 760 | Width below which `page.phone` is true and `.is-phone` is set |
| `fps` | 60 | Upper limit |
| `calm` | from the system | Force the still version |
| `scroller` | window | An element that scrolls instead of the window |
| `cards`, `faces` | | Card settings and card painting from code, see `cards-and-3d.md` |
| `wave` | rainbow | Default colours for light waves |
| `manual` | false | Do not run the clock, for filming and tests |

Classes on the root: `is-living`, `is-ready`, `is-calm`, `is-phone`, `on-dark`.

## Tracks and beats

```html
<section data-track style="--screens:4">
  <div data-pin>
    <div data-beat="0 .3" data-fade data-name="mirror"> … </div>
    <div data-beat=".3 1"> … </div>
  </div>
</section>
```
- `data-track` is as tall as `--screens`, `data-pin` stays on screen inside it. The track gets `--p`, 0 to 1.
- `data-beat="from to"` is on for that part of the track. It gets `--u`, 0 to 1, and `.is-on`, later `.is-past`. Off means hidden, as a hard cut. `data-fade` softens it, `data-stay` keeps it visible.
- Write scenes in CSS with those two numbers: `transform: translateY(calc((1 - var(--u)) * 40vh))`. This is the simplest and fastest way to add your own movement.
- `data-range=".2 .8"` on any engine element makes it use only that slice.
- An element that is not in a track uses its trip up the screen instead. `data-of="track"` ignores the beat, `data-of="view"` ignores both.
- On a phone: `@media(max-width:760px){ .thing{--screens:3} }`. To stop pinning altogether set `--screens:1` and `[data-pin]{position:static;height:auto}`.

## Colour

`data-sky="#fbf1df"` on a section, or a journey inside a track: `data-sky="0 #cfe8ff, .5 #ffb27a, 1 #141a3c"`. The page background glides between sections and never shows a seam. Do not give these sections a background of their own.

You get `--bg`, `--bg-rgb` and `--ink`. Set `--ink-on-light` and `--ink-on-dark`. The text flips by itself when the background gets dark. `data-sky-join="cut"` switches hard instead.

## Words: `data-act`

| Act | What | Settings |
|---|---|---|
| `drop` | Letters fall and bounce | `data-by` .7: finished at this point |
| `slam` | Slices fly in and lock | `data-slices` 7, `data-by` .55. `.is-hit` when it lands |
| `light` | Words light up as you read | `data-dim` .16 |
| `strike` | A hand-drawn line crosses it out | `data-after` seconds instead of scroll, `data-path`, CSS `--strike`, `--strike-w`, `--strike-y`. `.is-struck` |
| `rise` | Comes up out of a blur, once | CSS `--wait` |
| `shake` | Rattles more and more | `data-force` |
| `swell` | Light to heavy, letter by letter | Needs a variable font |
| `count` | Counts | `data-start`, `data-end` |
| `type` | Types itself | |

The full text stays in the page for screen readers.

## Living photo, cards
`data-photo`: see `living-photo.md`. `data-cards`, `data-form`, `data-keep`, `data-slot`, `data-shape`: see `cards-and-3d.md`.

## Light wave: `data-wave`
Last child of a pinned screen. Wipes everything away and leaves the next section's colour.
```html
<div data-wave data-range=".45 .97" data-colors="#a,#b,#c,#d,#e,#f" style="--to:#ffd65a"></div>
```
`--to` must equal the next section's first colour. In the same track, let `data-sky` jump to it at the very end (`.97 old, 1 new`). `data-bow` is how curved it is, `data-strength` how bright.

## Portal: `data-portal`
Flies the camera through an opening.
```html
<div data-portal data-range="0 .8" style="--x:50%;--y:46%">
  <div data-depth="30" class="sky"></div><div data-depth="9" class="hills"></div><div data-depth="1" class="wall"></div>
</div>
```
`--x`, `--y` is the middle of the hole. Depth 1 is the wall. Sets `--through` 0 to 1 and `.is-through`.

## Grow: `data-grow`
From a small thing to the whole screen. CSS `--w0`, `--h0` (percent of its parent), `--r0` (corner), `--y0`. Gives `--grown` and `.is-full`.

## Live demo: `data-demo`
See `live-product.md`.

## Companion: `data-friend`
```html
<div data-friend style="width:120px" aria-hidden="true"><img src="img/friend.webp" alt=""></div>
…
<span data-perch data-mood="asleep" style="width:80px"></span>
```
It flies to the perch nearest the middle of the screen, sized to that perch. Sets `data-mood` on itself, and `--look-x`, `--look-y` (-1 to 1, toward the pointer) and `--speed`, so pupils, wings or a lean can be done in CSS. `data-perch="first"` wins over others, `data-tilt` turns it. No perch on screen: it waits above.

## Status: `data-status`
A small fixed bar whose `[data-status-text]` shows the `data-say` of the section or beat in the middle of the screen. An empty `data-say=""` hides it (`.is-empty`).

## Tilt and float
`data-tilt="8"` leans toward the pointer. `data-float="6"` hovers. Together or alone.

## Real 3D: `data-object`
Needs `living-3d.js` (about 690 KB, 180 KB compressed). See `cards-and-3d.md`. Leave the file out if you do not use it.

## From code

```js
const page = Living.mount("[data-living]");
page.get("photo", "#hero").wake(3);       // photo, cards, demo, friend, wave, object …
page.progress(element);                    // 0..1
page.phone; page.calm; page.pointer; page.w; page.h; page.quality;
page.destroy();                            // always when a framework removes the page
```
Events bubble from the element: `living:beat`, `living:formation`, `living:step`, `living:tap`, `living:take`, `living:release`, `living:wake`, `living:sleep`, `living:poke`, `living:perch`, `living:ink`, `living:quality`. Details are in `event.detail`.

## Your own parts

This is how a page gets a signature move nobody else has. Do it. The kit is the floor, not the ceiling.

```js
Living.part("tide", (page, el) => {
  const { spring, pull } = Living.tools, y = spring();
  return {
    el, name: "tide",
    step(time, dt) {
      if (!page.near(el, 0.1)) return;            // nothing off screen
      pull(y, page.progress(el), 50, 0.8, dt);
      el.style.transform = `translate3d(0,${y.x * 100}px,0)`;
    },
    stop() {},
  };
});                                                 // before mount. Then: <div data-tide>
```

`Living.tools` has `clamp`, `mix`, `range`, `smooth`, `outCubic`, `back`, `spring`, `pull`, `program` (a WebGL helper) and `image`.

## Changing the kit itself

Edit `src`, then: `npx esbuild src/index.js --bundle --minify --format=iife --global-name=Living --outfile=living.js`. For the 3D file, `npm i three` first, then `npx esbuild src3d/index.js --bundle --minify --format=iife --outfile=living-3d.js`. The kit is free to change. `living-3d.js` contains three.js, which has an MIT licence: keep its notice.
