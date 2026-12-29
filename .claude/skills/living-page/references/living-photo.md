# Living photo

One still picture, bent from the inside by a small program on the graphics card. Nothing is generated, nothing is drawn: every pixel you see is a pixel of the photo, moved a little. That is why it looks real, and why it costs almost nothing.

```html
<div data-photo="#rig">
  <img src="img/hero.webp" width="2000" height="1125" alt="A dog asleep on a windowsill" fetchpriority="high">
</div>
<script type="application/json" id="rig">{ "size": [2000,1125], "awake": "img/hero-awake.webp", "parts": [ ... ] }</script>
```

The `<img>` loads first and stays for search, screen readers and anyone without WebGL. `data-photo` takes `#id`, a `.json` address, or the JSON itself.

**Tune it by eye** in `assets/tools/photo-rigger.html`: open it in a browser, drop the picture in, place parts, copy the rig.

## The rig

| Key | What |
|---|---|
| `size` | Width and height the positions below are written in. The served picture can be smaller |
| `parts` | What moves. Up to 14, plus up to 4 eyes |
| `awake` | A second picture, identical except for what changes. Used by `eye` and `swap` |
| `still` | A mask: white stays put. For a table, a laptop, a wall behind the subject |
| `depth` + `relief` | A depth map (white is near). Gives real parallax as the pointer moves. `relief` in pixels, 20 to 60 |
| `iris` | A square photo of an iris, for eyes without an awake picture |
| `lid` | Colour of bare lid skin, when `fold` is used |
| `lights` | `{"does":"follow" or "flicker" or "hold","at":[x,y],"radius":300,"strength":0.4,"color":"#ffd9a0"}` |
| `wake` | `at` (where it feels you), `near` (how close, 0 turns it off), `hold` (seconds), `peek` ([9,16] seconds between small wake-ups, false for never), `click` (false to ignore), `always` |

Every part has `name`, `does`, `at` [x,y], `reach` [across,down], `soft` 0 to .9 (0.2 is firm, .35 for bodies), and what fits its kind:

| `does` | For | Main settings |
|---|---|---|
| `breathe` | Chest, belly, a sleeping back, dough, a tent | `amount` .015 to .035, `every` 4 to 6 seconds, `pivot` where it touches the ground |
| `tilt` | A head | `amount` .03 to .06, `follow` leans to the pointer, `pivot` the neck, `when` "awake" |
| `twitch` | Ears, tail tip, a flag | `amount` .1 to .25, `every` [2.4,7], `pivot` the root |
| `nudge` | Nose, paw, finger | `amount` 3 to 8 pixels, `dir` [0,1] |
| `lift` | A head that rises | `amount` pixels, `dir` [0,-1], `when` "awake" |
| `sway` | Leaves, hair, grass, a hanging lamp | `amount` .02 to .06, `every` 3 to 7, `pivot` the stem |
| `ripple` | Water, cloth, steam, curtains | `amount` 1 to 4 pixels, `scale` .01 to .05, `speed` .6 to 2 |
| `swap` | A lamp turning on, a mouth, a screen | shows `awake` inside the ellipse, `when` "awake" |
| `eye` | Eyes | `from`, `to` the two corners, `up` and `down` how far it opens, `round` 1 for birds and toys, 0 for almond, `gaze`, `first` the eye that opens alone |

`when`: "always", "awake", "peek" (any wake), "asleep".

Order matters: parts are applied from first to last, so go from big to small. Body, then head, then ears.

## Recipes

**Sleeping animal.** `breathe` on the body with the pivot on the ground. `tilt` on the head, awake only. `twitch` on each ear, with different timing. `nudge` on the nose. Eyes with an awake picture. This is the strongest one there is: people come closer to check.

**Plant.** Three to five `sway` parts, each leaf group with its own stem as pivot and its own `every` (3.1, 4.3, 5.2, so they never line up). A `follow` light for sun.

**Food or drink.** `ripple` on steam, `breathe` at .01 on dough, a slow `flicker` light for a candle. Nothing else.

**Room or landscape.** `depth` map for parallax, `sway` on a curtain, `ripple` on water, `swap` for a window that lights up on scroll (`data-wake="0.4 0.8"`).

**Object or gadget.** Do not make it breathe. Use `depth`, a `follow` light, and `swap` for the screen turning on.

**Person.** Be very careful. Only with their permission, only `breathe` at .008 on the chest and `sway` on hair. No eyes, mouths or faces: it goes wrong, and it is not yours to animate.

## Eyes, the hard part

- **Best:** a second picture, made from the first, where *only the eyes* differ. Same size, same crop, same light. `make_hero.py --awake` checks that and writes the eye settings.
- **Second best:** `iris` with a real photo of an iris, on a picture where the eyes are closed. Set `"iris":{"at":[x,y],"radius":45,"narrow":.3}` on the eye and `fold` 1.
- **Otherwise keep them closed.** Breathing and an ear are plenty.
- Open one eye first. It is funnier and more alive than two.
- Never add outlines, white dots or painted lids.

## Telling it what to do

```js
const pet = page.get("photo", "#hero");
pet.wake(3, 2);          // three seconds, fully. 1 = one eye
pet.twitch("ear");       // one part, or all without a name
el.addEventListener("living:wake", …);   // also living:sleep, living:poke
```

`data-wake="0.55 0.8"` on the element wakes it during that part of its track.

## When it looks wrong

| You see | Do |
|---|---|
| The table breathes as well | Add a `still` mask, or cut the subject out and put the table on its own layer |
| Jelly | Halve `amount`. Then halve it again |
| A visible oval edge | Larger `reach`, `soft` .35 or more |
| Straight lines behind it bend | Subject and background need to be separate pictures |
| A hard rectangle around it on a coloured page | The cut-out's shadow touches the border. Run `make_hero.py`, it fades the edge |
| Blurry on a big screen | Picture too small. 2000 pixels across for full width |
| Nothing moves | Look at the console. Opened as a file? Pictures need a server or `bundle.py` |
