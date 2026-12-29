# The real product, on the page

The strongest moment on a software page is when people notice the thing in front of them *works*. Not a screenshot, not a recording: the interface itself, rebuilt in HTML, following the story as they scroll, and theirs the moment they touch it.

## 1. Study it
Use the product, or watch the recording several times at quarter speed. Write down for the parts you will show:
- Sizes, spacing, corner radius, colours, type. Measure them, do not guess.
- What moves, from where, how long, does it overshoot.
- What each click gives back: press, hover, loading, done.
- The order things appear in.

Copy those exactly. Users of the product will notice the difference, and so will its maker.

## 2. Choose less
Three or four moments, one part of the interface each. Drop side bars, settings and everything that is not the point. If text would be under 12 pixels on the page, show a smaller part, larger.

## 3. Fill it with a believable life
Made-up, but specific: names from several countries, a typo, a Tuesday, a cat. No real customers, faces, addresses or screenshots without permission. If numbers look like results, write "Example data" next to it.

## 4. Build

```html
<section data-track data-sky="0 #dfeffa, 1 #20264a" style="--screens:5">
  <div data-pin>
    <ol class="steps">
      <li data-step data-tap="#send"><h3>Morning.</h3><p>…</p></li>
      <li data-step data-look="#inbox" data-zoom="1.6"><h3>Noon.</h3><p>…</p></li>
    </ol>
    <div class="frame" data-demo data-size="1200 760">
      <div data-ui>
        … real html, laid out for exactly 1200 by 760 …
        <div id="toast" data-from="1" data-to="1">Only visible in step 1 (steps count from 0)</div>
      </div>
    </div>
    <button data-demo-back>Give it back</button>
  </div>
</section>
```

- `data-size` is the size you design for. The kit scales it into the frame.
- The camera goes to `data-look` with `data-zoom`. Without it, it shows everything.
- `data-tap` sends a pointer there and presses. You get `living:tap`, then change the interface.
- The current step has `.is-now`. Style steps yourself: usually on top of each other, one visible.
- For anything beyond showing and hiding, listen and set state:

```js
demo.addEventListener("living:step", (e) => ui.dataset.screen = ["empty", "typing", "sent"][e.detail.index]);
```

- One small state object and a render function. The scroll and the visitor's clicks both go through it, so they cannot disagree.
- When someone clicks inside, it is theirs (`.is-theirs`): camera back, buttons work. Scrolling to the next step takes it back.
- **Every step must be right when jumped to directly, and backwards.** Set the whole state per step, never "add one more".

## 5. Make taking over obvious
A pointer cursor, a small "Try it" that disappears once they do, and controls that react on hover. Then make sure the three things people will click first do something. Everything else may gently say no (a small shake), but never nothing.

## A toy instead
No software to show, or a very simple one? Give them one thing to do that proves the promise. Ring the bell and see that she does not wake. Drag the hour and see what is still open. Type their own name into it. It should take under ten seconds, need no explanation, and answer every single try.

## On a phone
The frame goes under the text and becomes the phone version of the interface, or shows one part. Buttons in it at least 40 pixels after scaling. A demo of a phone app at half size is fine to look at, but check that people can still hit the buttons.

## Without motion
All steps still work through scroll, the camera cuts instead of gliding.
