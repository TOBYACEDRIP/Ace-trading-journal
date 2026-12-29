# Where the page will live

## One file to send or publish as an artifact
```
python scripts/bundle.py site/index.html page.html
```
Everything goes inside: styles, scripts, fonts, pictures, rigs. It opens with a double click. For a Claude artifact, publish that file, or publish the folder's files side by side if the tool accepts several files (lighter, and pictures can be cached). Scripts from other sites are usually blocked there, so do not link to a CDN.

Opening the *unbundled* `index.html` by double click shows still pictures only, because browsers do not hand picture files to WebGL without a server. While building, run `python -m http.server` in the folder.

## Claude Design (the canvas)
When the person wants to look at versions side by side, comment and edit by hand.

1. Create a design from the Design type and follow the instructions that come with it. They are the authority on file names and format, and they change.
2. Upload `living.js`, `living.css` (or paste it into the page's styles), pictures, rig files and fonts as assets. Use the addresses you get back everywhere, also *inside* rigs and card settings.
3. One board per page or version. Give boards plain names: "First screen, quiet", "First screen, messages".
4. Start the kit when the board's root element exists, and stop it when it goes away. In a component that looks like this:
```js
componentDidMount() { this.wait(0); }
wait(n) { if (this.gone) return; if (!window.Living || !this.el) { if (n < 400) setTimeout(() => this.wait(n + 1), 50); return; } this.page = Living.mount(this.el); }
componentWillUnmount() { this.gone = true; if (this.page) this.page.destroy(); }
```
5. The canvas shows a page in one very tall frame. The kit notices (`maxScreen`, default 1700) and treats a screen as 900 pixels: it sets `--screen`. In your own CSS write `calc(var(--screen, 100svh) * .6)` instead of `60vh` for anything inside a pinned scene.
6. Before saving over a board, read its current version again. The person may have moved or edited something. Change only your own boards.

## Next.js and React
- Put `kit/` in `public/`, or import the source from `assets/kit/src` and let the bundler handle it.
- The page is ordinary server-rendered HTML with `data-` attributes. Only one small client component is needed:
```jsx
"use client";
import { useEffect, useRef } from "react";
export default function LivingRoot({ children }) {
  const ref = useRef(null);
  useEffect(() => { let page, dead = false;
    import("@/kit/src/index.js").then((L) => { if (!dead) page = L.mount(ref.current); });
    return () => { dead = true; page && page.destroy(); };
  }, []);
  return <main data-living ref={ref}>{children}</main>;
}
```
- Mount once, after everything in it exists. Do not let React re-render elements the kit has split into letters (`data-act`): keep those static.
- `next/image` works for the hero if you set `data-src` on the `data-photo` element to the plain file, so the kit reads the full picture and not a resized one.
- Import `living-3d.js` only on the page that uses it.

## Astro, Vite, plain HTML
Copy `kit/` into `public/`. Add the two tags. With Astro view transitions, mount on `astro:page-load` and destroy on `astro:before-swap`.

## Webflow, Framer, WordPress, Shopify
- Upload `living.js`, `living.css` and the pictures, add the tags in the custom code area, and put `data-` attributes on elements in the element settings.
- `position: sticky` stops working if any parent has `overflow: hidden`. That is the usual reason a scene does not pin.
- Page builders often wrap elements. `data-pin` must be inside `data-track`, not necessarily directly.
- Pictures for WebGL must allow cross-origin use. If the photo stays still and the console says so, host the picture on the same address as the page.

## Putting it online
Any static host works. Turn on compression, cache `kit/` and `img/` for a year with a version in the name, and serve over https. Check the live address on a phone before telling anyone.

## Handing it to another Claude or a developer
Give them the site folder, `story.md` and `direction.md`, and this line: "Read story.md and direction.md first. The kit's guide is in the living-page skill, references/engine.md. Keep the story, the words and the order. Ask before you change the living thing."
