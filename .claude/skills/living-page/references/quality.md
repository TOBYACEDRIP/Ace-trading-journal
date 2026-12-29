# Quality: fast, usable by everyone, finished

Go through this after the first look at the contact sheets. Everything here has gone wrong before.

## Fast

The page should stay cool in a lap. Google's measure of a good page is: main content shown within 2.5 seconds, reaction to a tap within 200 ms, and layout shift under 0.1, for three out of four visits.

- **First screen under 1 MB.** Hero picture under 350 KB as WebP, preloaded, with width and height. Two font files at most.
- **Nothing is drawn that is not seen.** The kit does this for its own parts. Yours: start `step` with `if (!page.near(el, .1)) return;`.
- **One clock.** No second `requestAnimationFrame`, no scroll listener that changes the layout, no animation library next to the kit.
- **Move with `transform` and `opacity`.** Never animate width, top, margin or shadow in a loop. Blur only for short arrivals, never on something large that stays.
- **Few live canvases:** one flock, up to three living photos, one or two 3D objects.
- **Videos:** muted, `playsinline`, `preload="none"`, playing only when visible. Several small ones? Join them into one sheet.
- **3D file only if used.** Load it with `defer`.
- The kit lowers drawing quality by itself when frames run late. If that happens on an ordinary laptop, there is too much on the screen. Take something away.
- **Try it on a five-year-old laptop** on battery, or slow the processor four times in the browser's developer tools. Listen for the fan.

## Phones

More than half of the visitors. Design these screens on purpose.

- Heights in `svh`, not `vh`, so the address bar does not cut things.
- Headlines 14 to 20% of the width. The living thing bigger than the screen, cropped. It is better than small and complete.
- Side by side becomes on top of each other: words first, picture after.
- Shorter pins: about two thirds of the desktop length.
- Tap targets at least 44 pixels, 8 apart.
- No hover-only anything.
- Fewer cards, no glass.
- Check 390 by 844 and 360 by 640, and one landscape.
- A fixed bar at the bottom must not cover the form or the last line.

## For everyone

- One `h1`. Headings in order. Real buttons, real links, real labels.
- The page reads correctly with the styles switched off.
- Everything that works with a mouse works with the Tab key and Enter, in a sensible order, with a visible ring.
- A "skip to the questions" link first. Long scenes are tiring without a mouse.
- Contrast at least 4.5 to 1 for text, 3 to 1 for headlines, **also in the middle of a colour change and over pictures**.
- Pictures that say something have an `alt` that says it. Decorations have `alt=""`.
- Nothing flashes more than three times a second.
- Status messages in forms use `role="status"`.
- **Motion off:** open the page with "reduce motion" on. Every section complete, nothing missing, still beautiful. `check_page.py` shows this as `calm.jpg`.

## The form
- Works. Really sent, really stored, tested once with a real address.
- Says what happens next. Handles a bad address, no connection and a second click.
- The privacy note is true.

## The finish

Walk through slowly, once per line:

- [ ] Every join between sections. Any line, jump or flash of the wrong colour?
- [ ] Any screen with nothing on it, or two things on top of each other?
- [ ] Text near a moving thing: always readable?
- [ ] Orphans: one lonely word on the last line of a headline?
- [ ] Optical alignment of big type with small type. Large letters need a small nudge to the left.
- [ ] Hover, focus, pressed, disabled for every control.
- [ ] Scroll up. Scroll very fast. Jump with the End key. Reload in the middle.
- [ ] Resize the window while in the middle of a scene.
- [ ] Zoom to 200%.
- [ ] Page title, sharing picture (1200 by 630), icon, colour of the phone's top bar.
- [ ] Every link goes somewhere. Every claim is in the claims table.
- [ ] No placeholder, private file, test address or `console.log` left.
- [ ] Safari as well as Chrome. On a real iPhone if there is one.

Then the last question: **which one thing would you remove?** Remove it.
