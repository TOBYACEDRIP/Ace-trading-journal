# The picture that carries the page

Spend a third of your time here. A great picture with a plain page beats the reverse.

## What makes a good one

- **One subject, readable as a shape** when you squint.
- **Resting, not posing.** Asleep, waiting, half turned away. Then every small movement is an event.
- **It touches the product's world.** The animal lies *on* the thing. The plant grows *out of* it. That contact is the idea.
- **Space around it** for a headline. Know where the words go before you make it.
- **Light from one side,** with a real shadow on the ground.
- **At least 2000 pixels wide.**
- Cut out with its shadow (PNG or WebP with transparency) if the page changes colour behind it. A full picture if the place matters.

## Where it can come from

1. **The person's own photo.** Always the most honest. Check they have the rights, and that people in it agreed.
2. **A photo shoot at home.** A phone, a window, a plain sheet. Lock the phone on something. Take the sleeping one and the awake one without moving it.
3. **An image model,** if one is available. Ask for the resting picture first. Then *edit that same picture*: "identical image, only the eyes are open". Never two separate generations: nothing will line up. Say what you do not want: no text, no extra limbs, no border, no studio props.
4. **Rendered in 3D.** If Blender (or its Python version, `pip install bpy`) is available, this is the most controllable: exact alignment, any light, transparent background with a shadow catcher, a second render with only the eyes swapped. Soft creatures, objects, products, still lifes work beautifully.
5. **Free photo libraries,** with a licence that allows it. Expect to see the same picture elsewhere.
6. **The product itself,** if it is a physical thing.

No luck with any? Choose a living thing that is not a picture: type that behaves, a flock of cards, light. Do not ship a weak picture.

Never use a character, mascot, artwork or product that belongs to somebody else, or a picture of a real person who has not agreed.

### Rendering a creature or object: what matters

- Fur, grass and feathers are thousands of thin hairs with a soft diffuse material and a touch of light passing through. Vary length, direction and colour in clumps.
- One large soft light from the front left, one warm strong one from behind right for the glowing edge, a dim sky for the rest.
- Transparent film plus a floor that only catches shadow.
- Test at 500 pixels wide until you love it, then render once at 2000.
- For the awake version render only the small area that changes, from exactly the same camera, and put it on top.

### Writing the request for an image model

```
[subject, resting, doing what], [touching which object from the product's world],
[camera: eye level, 85 mm, slightly above], [light: soft window light from the left, warm edge light from behind],
real photograph, fine detail in [fur / skin / grain], plain [colour] background, soft shadow on the ground,
subject in the lower [centre / right], empty space above for a headline, 16:9, very high resolution.
No text, no logo, no border, nothing else in the frame.
```
Make six. Pick on shape, not on detail. Then make the awake edit from the chosen one.

## Preparing it

```
python scripts/make_hero.py asleep.png --awake awake.png --out site/img
```
It fades the outer edge, writes light WebP files for desktop and phone, checks the two pictures line up, finds the eyes and writes a first `rig.json`.

- Plain background? Add `--cut`. Fur or hair on a busy background needs a proper cut-out tool.
- Things that must not move (a table, a phone, a laptop) go on their own layer if you can get one: a second `<img>` placed on top of or under the living one. Otherwise paint a `still` mask, white where nothing may move, soft edge.
- Serve the small one to phones: `<img src="hero.webp" srcset="hero-phone.webp 1200w, hero.webp 2000w" sizes="(max-width:760px) 170vw, 80vw">`. Do the same for `awake` only if weight is a problem.

## Other pictures on the page

They must share the hero's light and material. A page with one rendered creature, two stock photos and flat icons looks like three pages. If you rendered the hero, render the rest from the same kit of lights: a window, a hill, an object. Keep each under 250 KB as WebP, except the hero.
