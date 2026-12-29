# Scenes

Building blocks, with code that works. Each one has a job in the story. Choose by the job, then change it until it belongs to this page. All styles here are the minimum: the look is yours.

**Contents:** 1 Living hero · 2 Light wave exit · 3 A sentence that gets interrupted · 4 Too much · 5 The slam · 6 They become something · 7 Through the opening · 8 A paragraph that lights up · 9 A day with the product · 10 A toy · 11 While you were asleep · 12 The screen takes over

## 1. Living hero — hook
The headline, the living thing, one plain line, one button. Calm.
```html
<section class="hero" data-track data-sky="0 #fbf1df, .97 #fbf1df, 1 #ffd65a" style="--screens:1.9">
  <div data-pin>
    <h1 data-keep>Nobody needs you right now.</h1>
    <div class="alive"><div data-photo="#rig"><img src="img/hero.webp" width="2000" height="1125" alt="…" fetchpriority="high"></div>
      <i class="mouth" data-form="drain" data-count="60"></i><i class="face" data-keep></i></div>
    <div class="lead" data-keep><p>What it is, for whom.</p><a class="btn" href="#join">The action</a></div>
    <!-- wave, see 2 -->
  </div>
</section>
```
Place `.alive` absolutely, larger than feels right, running off the bottom. `drain` or `fountain` sits exactly on the object the living thing touches. An empty `data-keep` protects its face.

## 2. Light wave exit — hand-over by colour
```html
<div data-wave data-range=".45 .97" data-colors="#fff3c9,#ffc22e,#fffbe9,#ff9d5c,#ffb52e,#ffd65a" style="--to:#ffd65a"></div>
```
Pick the six colours from the page: a light one third, the next section's colour last. One wave per page.

## 3. A sentence that gets interrupted — mirror to pile-up
```html
<div class="fill" data-beat="0 .16" data-fade><h2>You sat down to do one thing<span data-perch class="stop"></span></h2></div>
<div class="fill" data-beat=".165 .42"><h2 data-act="shake" data-keep>Ping</h2><i class="fill" data-form="swarm"></i></div>
```
The first beat fades. The second has no `data-fade`: it cuts in. That is the interruption.

## 4. Too much — pile-up
Swarm, rain or a stack of real things (`final_v2`, `final_FINAL`), a rising `count`, a background that heats up with `data-sky` stops. It should become slightly funny before it stops.

## 5. The slam — turn
```html
<div class="fill" data-beat=".43 .6"><h2 data-act="slam" data-by=".5">Shh.</h2><i data-form="none"></i></div>
```
One word, 30% of the width, on a new plain colour (`.42 #ff7d52, .43 #fffaf0`). Everything else gone. Follow it with stillness.

## 6. They become something — introduction
```html
<div data-beat=".6 1"><i class="shape" data-form="shape" data-shape="#mark" data-stiffness="34"></i><div data-keep><h2 data-act="rise">Meet …</h2></div></div>
<svg id="mark" viewBox="0 0 80 100"><path d="…"/></svg>
```
Solid shapes with a clear outline work: an egg, a house, a key, the real logo if it is simple. Thin lines do not. 70 to 120 cards.

## 7. Through the opening — air
A window, a door, a keyhole, a ring, a tent flap. Layers as pictures with transparency, see `data-portal` in `engine.md`.
```css
[data-depth]{background-size:cover;background-position:center}
.out h2{opacity:calc((var(--through) - .93)*16)}
```
The wall needs real thickness and light at the edge of the hole. The hole must be the exact middle given in `--x --y`. On a phone it still works if the hole is near the centre of the picture.

## 8. A paragraph that lights up — reason
```html
<section class="why" data-sky="#4d6420"><p data-act="light" data-dim=".28">Forty to sixty words.</p></section>
```
No pinning. Large type, 45 to 60 pixels on desktop.

## 9. A day with the product — day
Steps left, live product right, the sky passing behind.
```html
<section class="day" data-track data-sky="0 #bfe3f5, .45 #ffeec2, .72 #ff9a62, 1 #3a2a5c" style="--screens:5.4">
```
```css
.sun{left:calc(40% + var(--p)*26%);top:calc(96% - 4*var(--p)*(1 - var(--p))*88%)}
```
See `live-product.md`. Keep the text column clear of the sun.

## 10. A toy — touch
One control, one immediate consequence, a count or a trace of what they did, and a way to finish. In normal scroll, never pinned. Must work with the keyboard. See the bell in `assets/example`.

## 11. While you were asleep — meanwhile
A phone or a door at night. Things arrive by themselves as the visitor scrolls (`data-beat` for each), the light turns to morning. A `helix` or `ribbon` of cards leaving behind it. Good for anything that works without them.

## 12. The screen takes over — close
```html
<section id="join" data-track style="--screens:2.6"><div data-pin>
  <div class="screen" data-grow data-range=".08 .8"> … living thing, awake now … <form> … </form></div>
</div></section>
```
A small screen, door or card grows until it *is* the page, and the form is inside. The living thing is back, changed.

## Joining scenes

- Same `data-sky` colour at the end of one and the start of the next.
- Same flock, new shape. The travelling between shapes *is* the transition.
- The companion's next perch is in the next section, so it leads the way.
- Between two pinned scenes, leave a bit of normal scrolling.

## Before you add a thirteenth

Ask what the visitor knows or feels after it that they did not before. And if the answer is "it looks cool", put that energy into scene 1.
