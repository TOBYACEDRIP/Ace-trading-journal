---
name: living-page
description: Designs and builds cinematic, scroll-driven landing pages, sales pages, launch and waitlist pages that feel alive. One still picture that breathes, blinks and notices the visitor, a flock of 3D cards that changes shape through the page, words that act out what they say, camera moves, light that travels from morning to night, and a working copy of the product people can touch. Ships with a small ready engine, a photo rigging tool, page checks and guides. Use it whenever someone wants a website or landing page that is premium, immersive, animated, 3D, Apple-like, award-level, "mind-blowing", "not boring" or "not AI-looking", wants scroll animation or a living hero image, wants a mascot or product to come alive on a page, or asks to make a plain page feel special. Works in Claude Design, artifacts, plain HTML, Next.js and Astro. Always starts from a story, using page-story if it is installed.
---

# Living page

People do not remember pages that move. They remember pages where something was *alive*, and where they felt led somewhere. This skill gives you the machinery for both. The look, the story, the living thing and the colours are new every time.

**Nothing in here is a house style.** The kit has no colours, fonts, shapes or words of its own. If two pages made with this skill look like sisters, something went wrong.

## The order of work

Do these in order. Most disappointing pages come from starting at step 4.

### 1. Story first
If there is a `story.md`, read it. If not, use the `page-story` skill. If that is not installed, follow `references/story-short.md` and write the same file yourself. Do not design until there is a spine, a flow and real words. No lorem ipsum: words decide the layout, not the other way round.

### 2. Choose a direction
Read `references/direction.md`. Write ten lines at the top of a `direction.md`: the feeling, the living thing, the colour journey from first to last section, the type, the light, the one signature move, and three things this page will *not* do. If the person gave references, name what is good about each in a few words, then put them away.

If the person is there and wants choices, show two or three first screens that differ in *idea*, not in colour. When they pick, take the best parts of the others with you. If they already know what they want, go straight to one.

### 3. Get the living thing
One picture carries the page. Read `references/hero-art.md` to make or choose it, then `references/living-photo.md` to bring it to life.

```
python scripts/make_hero.py asleep.png --awake awake.png --out site/img
```
Then open `assets/tools/photo-rigger.html` to tune it by eye, or edit the rig by hand.

### 4. Build
Copy `assets/kit` next to the page as `kit/`, and start from `assets/starter`. Read `references/engine.md` for the attributes and `references/scenes.md` for how to build each kind of scene. Build the whole page rough, top to bottom, before polishing any part. You can only judge a flow when there is a flow.

- `references/motion.md` for numbers: springs, curves, timing.
- `references/cards-and-3d.md` for the flock and real 3D objects.
- `references/live-product.md` for putting the real product on the page.

### 5. Look, hard
```
python scripts/check_page.py site/index.html --out check
```
Open the contact sheets and look at every screen, on desktop, on the phone and with motion off. Then read `references/quality.md` and go through its list. Fix, look again. Plan on three rounds. The first round always has something embarrassing in it.

### 6. Hand over
`references/platforms.md` covers Claude Design, artifacts, one single file, Next.js, Astro and site builders. Tell the person in a few plain sentences what the page does, what is still a placeholder, and what they need to supply.

## What makes it feel expensive

1. **One living thing, and it means something.** It breathes from the first second. It reacts to the visitor, a little. It comes back at the end, changed. Everything around it is calmer than it is.
2. **Everything has weight.** Springs, not timers. Things overshoot once and settle. Nothing jitters, nothing loops nervously, nothing fades in just because it can.
3. **Each scene becomes the next.** Same cards, new shape. Same light, later hour. The colour a section ends on is the colour the next one starts on. No visible joins.
4. **Huge, tight, confident type,** and then lots of nothing.
5. **They can touch it.** Something works, right there. The product is on the page, not a video of it.
6. **It is real.** Real pictures, real light, real shadows, real interface, true words.

## What makes it feel cheap

These come from real pages and real complaints. `references/lessons.md` has the longer list with the cures.

- The theme takes over: menus, labels and buttons all in costume.
- A mascot that is there because there is a mascot.
- Animated eyes, faces or hands that look drawn on. If it cannot look real, keep it closed, turned away or further off.
- The whole product interface dumped on the page, tiny and unreadable.
- Someone else's page with the words changed.
- Three spectacular moments in a row.
- A laptop fan. If the page makes the computer hot, it is not finished.
- Purple gradients, glass cards, three icons in a row, everything centred.

## House rules for the build

- The page must work without the engine: real text, real `<img>`, real links, real form, in the right order. The engine adds life on top. This also means search engines and screen readers get everything.
- `prefers-reduced-motion` gets a finished, beautiful still page, not a broken one. The kit handles most of it. Look at it anyway.
- Phones are designed, not shrunk. Check every pinned scene at 390 pixels wide.
- Text never sits under moving things. Mark it `data-keep`.
- One clock. If you add your own movement, add it as a part (`Living.part`) or in CSS. Do not start another animation loop.
- Only use pictures, faces, logos, names and recordings the person has the right to use. Ask when unsure. Never put private recordings in a public page.
- Say what is not real yet: "Coming", "Example data".
- Never show invented reviews, numbers or customer logos, even as placeholders. Leave a marked gap.

## What is in the folder

| Where | What | When |
|---|---|---|
| `references/story-short.md` | The story method, condensed | Only if `page-story` is not installed |
| `references/direction.md` | Finding a look that belongs to this product | Step 2 |
| `references/hero-art.md` | Making, choosing and preparing the picture | Step 3 |
| `references/living-photo.md` | Rigs, recipes for animals, plants, water, objects, people | Step 3 |
| `references/engine.md` | Every attribute and option of the kit | Step 4, keep open |
| `references/scenes.md` | Twelve scenes with working code | Step 4 |
| `references/motion.md` | Springs, curves, durations, rhythm | Step 4 |
| `references/cards-and-3d.md` | Formations, card faces, 3D objects, your own shapes | When used |
| `references/live-product.md` | Rebuilding the product as a live demo | When there is software to show |
| `references/quality.md` | Speed, phones, accessibility, final checks | Step 5 |
| `references/platforms.md` | Where the page is going to live | Steps 4 and 6 |
| `references/lessons.md` | What went wrong before, and the fix | Read once, early |
| `assets/kit/` | `living.js` (45 KB, no dependencies), `living.css`, `living-3d.js` (optional, large), and the readable source | Copy into every page |
| `assets/starter/` | An unstyled page with the wiring done | Start here |
| `assets/tools/photo-rigger.html` | Mark what moves in a picture, see it live, copy the rig | Open in a browser |
| `assets/example/` | A finished page for an invented product, with its `story.md` | To see how the wiring looks in a real page. **Do not reuse its look, words, chick or order** |
| `scripts/` | `make_hero.py`, `check_page.py`, `film_page.py`, `bundle.py` | Run with `--help` first |
