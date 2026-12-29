# Motion

The words for how this should move: **calm, heavy, physical.** Things have weight. They arrive, go slightly too far once, and settle. Then they are still.

## Why springs

A timer knows when it ends. A spring knows where it is going. When the visitor changes their mind halfway, a spring bends its path, a timer jumps. Use springs for anything that follows the scroll, the pointer or another object. Use CSS curves for small one-way changes.

`Living.tools.pull(spring, target, stiffness, damping, dt)`

| What | Stiffness | Damping | Feels like |
|---|---|---|---|
| Camera over a scene | 40 to 44 | .95 | Someone careful holding it |
| Companion moving between places | 52 | .66 | A small flight |
| Cards waiting in the air | 48 | .82 | Hanging in water |
| Cards diving somewhere | 48 | 1 | Purpose |
| Leaning toward the pointer | 40 to 60 | .75 | Attention |
| A phone or button that got hit | 200 | .32 | A bump |
| Letters | 150 | .42 | Light, a bit of fun |
| An ear, a nose | 120 to 320 | .16 to .24 | A twitch |

## Curves for CSS

| Curve | For |
|---|---|
| `cubic-bezier(.2,1,.3,1)` | Settling into place. The default |
| `cubic-bezier(.2,1.2,.35,1)` | The same with a small overshoot. Panels, menus |
| `cubic-bezier(.2,1.6,.3,1)` | A pop. Buttons, badges |
| `linear` | Only for things that never stop, like slow drifting |

Never `ease-in-out` for something entering. It hesitates.

## Durations

- Press: 100 ms down, 400 to 500 back up.
- Text arriving: 600 to 900 ms, starting .12 s after the old text began to leave.
- Text leaving: 300 to 350 ms. Always faster out than in.
- Arrival: 26 pixels up, out of 8 pixels of blur. Not more.
- Stagger: 30 to 60 ms between neighbours, no more than half a second in all.
- Breathing: 4 to 5 seconds. Blink: about .13 s closed.

## Scroll

- The kit smooths progress (`glide`, default 9). Higher follows the finger more tightly, lower floats. Stay between 7 and 14.
- Scrolling itself is never hijacked. The page moves exactly as far as the person moved it.
- Something visible changes within the first tenth of a screen of any pinned scene, so nobody thinks it is stuck.
- Leave the first and last 8% of a scene still, so it can be read.
- Everything plays backwards. If a scene looks wrong in reverse, it is a timer in disguise.

## Rhythm of a whole page

Draw a line for loudness from first to last section. It should look like hills, not a wall:

`quiet · rising · LOUD · silence · wide · calm · steady · playful · plain · warm`

Rules of thumb: one shock per page. A calm screen after every loud one. The part just before the form is quiet.

## One thing at a time

At any moment, one thing leads. If text is arriving, the cards drift. If the cards are gathering, the text waits. Eyes go to whatever is moving, and to living movement first, so do not let the living thing perform while someone is meant to read.

## With motion turned off

Each scene shows its *finished* state: letters landed, words lit, cards in formation, camera at the end. The kit does this for its own parts. For anything you add, check `page.calm`.
