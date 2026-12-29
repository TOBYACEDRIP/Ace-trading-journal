# The flock and real 3D

## The flock

One set of cards lives on the whole page and only changes shape. That is what turns ten sections into one film: the visitor recognises the same objects going through a story. Choose what a card *is* from the product: messages, photos, receipts, seeds, songs, tickets, letters, bricks. It should be the thing the product deals with.

```html
<div data-cards="#cards"></div>
<script type="application/json" id="cards">
{ "images":["img/a.webp","img/b.webp"], "count":84, "phoneCount":54, "size":150, "phoneSize":104, "ratio":1.3, "radius":0.12 }
</script>
```

| Setting | What |
|---|---|
| `images` | Pictures, cut to fit |
| `sheet` + `grid` | One picture holding all faces, `[columns, rows]`. Faster to load |
| `video` + `grid` + `poster` | One video that is a sheet of clips. Every card plays, one video decodes |
| `count`, `phoneCount` | 60 to 110 on desktop is plenty |
| `size`, `ratio`, `radius` | Width in pixels, height divided by width, corner as a share of the short side |
| `shadow`, `gloss`, `fade` | 0 to 1. `fade` darkens far cards, only for dark pages |
| `back` | Colour behind pictures with transparent parts |
| `cell` | Pixels per face on the sheet, e.g. `[420,168]` for text that must be read |

**Painting faces in code** gives real, sharp, translatable text and no image files:
```js
Living.mount("[data-living]", { faces: { count: 12, draw(ctx, w, h, i) { /* canvas drawing */ } } });
```

### Shapes

Put `data-form` on an empty element where the cards should gather. Its box is the size of the shape. The one nearest the middle of the screen, in a beat that is on, wins.

| `data-form` | Feels like |
|---|---|
| `fountain` / `drain` | Pouring out of something / being swallowed |
| `rain`, `scatter` | Falling / hanging in the air around you |
| `swarm` | Too much. Grows with the scroll |
| `shape` | They become a picture. `data-shape="#svg-id"`, a picture address, or `text:HI` |
| `helix`, `ring`, `ribbon`, `tunnel` | Travelling, turning, streaming, flying through |
| `grid`, `stack`, `fan` | Order at last / a neat pile / a hand of cards |
| `slots` | Each card lands exactly in a `[data-slot]` inside the anchor |
| `burst`, `none` | Blown past you / gone |

Settings on the anchor: `data-count`, `data-size`, `data-cols`, `data-stiffness` (30 slow, 90 quick), `data-damping`, `data-range`.

**Tell a story with them.** Fountain → swarm → none → shape is: it pours in, it is too much, silence, it became something. If you cannot say the sentence, use fewer shapes. Three to five on a page.

`data-keep` on text: cards fade before they touch it. Put it on every headline and button that shares a screen with cards. It works on an empty element too, to keep a face clear.

### Your own shape
```js
Living.formation("orbit", (i, c) => {
  const a = i / c.n * 6.283 + c.t * 0.2;
  return [c.b.x + Math.cos(a) * c.b.w / 2, c.b.y + Math.sin(a) * c.b.h / 2, Math.sin(a) * 200,  0, a, 0,  c.size, c.size * c.ratio,  1, 0];
});  // x, y (up is plus), toward you,  turns,  width, height,  opacity, bend
```
`c` has time `t`, progress `p`, screen `W` `H`, the anchor's box `b`, its `slots`, and four fixed random numbers per card in `r`. You only say where a card *wants* to be. The springs do the travelling. The example page has one that throws cards out of a bell each time it is rung.

## Real 3D objects

For the one or two things worth walking round. Add `living-3d.js` after `living.js`.

```html
<div data-object='{"svg":"#bell","material":"metal","color":"#ffc23d","turn":[-20,340]}' style="height:60vh"></div>
```

| Setting | What |
|---|---|
| `svg` | An id or file. Flat drawing in, solid object with soft edges out. Best for logos (the real one, from the person) and icons |
| `glb` | A 3D model. Under 2 MB, please |
| `make` | `ball`, `coin`, `pill`, `ring`, `card`, `box`, with `image` to print on it |
| `material` | `clay`, `gloss`, `metal`, `glass`, `paper` |
| `look` | Your own numbers: `{"roughness":.2,"metalness":1}` |
| `color`, `keepColors` | One colour, or the drawing's own |
| `depth`, `bevel`, `size` | Thickness, softness of the edge, scale |
| `turn`, `pitch` | Degrees at the start and end of the scroll, tilt |
| `lean`, `knock`, `swing` | Follows the pointer, springs when clicked, hangs like a bell |
| `studio` | Three colours the shiny parts reflect: `["#sky","#horizon","#floor"]`. **Match them to the section**, that is what makes it sit in the page |

Rules:
- Two on screen at once, at most. They are set up when they come near.
- Metal and glass are nothing without something to reflect. If it looks like grey plastic, change `studio`, not the material.
- `glass` draws the scene twice. Not on phones.
- Do not spin a logo because you can. It needs a reason: a coin that pays, a bell that rings, a lid that opens.

## Bigger scenes in 3D

When a whole place is needed, look at what the camera really does. If it only moves in and out, use pictures on layers with `data-portal`: rendered once, beautifully, they beat live 3D in looks and cost nothing. Go for a live scene only when people can move around in it. Then bake the light into the pictures on the objects, keep one light live, and switch everything off as soon as it leaves the screen.
