---
name: page-story
description: Works out the story, flow and copy of a landing page, sales page, waitlist page, launch page or homepage before anyone designs it. Finds the one feeling the page is about, orders the sections so each one makes the reader want the next, writes every word on the page, and checks the claims are true. Use it whenever someone wants a page that sells or explains something, says their page "looks good but does not convert", has weak or AI-sounding copy, asks for a headline, hero text, page structure, section order, user journey, scroll story or a rewrite of an existing page, even if they only say "make me a website for my product". Use it before any design or build skill, including living-page, so nobody ends up with a beautiful page that says nothing.
---

# Page story

A page is a short film the reader plays with their thumb. Design decides how good each shot looks. This skill decides what the film is about, what order the shots come in, and what is said. Do this first. A plain page with a strong story still sells. A stunning page with no story gets shared once and forgotten.

What you hand over is one file, `story.md`, that a designer or the `living-page` skill can build from without guessing.

## How to work

1. **Get the facts.** Read everything the person gave you before asking anything: site, app, screenshots, docs, reviews, earlier chat. Then use `references/interview.md` to see what is still missing. Ask at most four questions, in one go, and only ones that change the story. If they are not around or say "you decide", make the call, write it down as an assumption and keep moving.
2. **Find the spine.** Five short lines, below. Nothing else gets written until these are good.
3. **Pick an arc.** `references/arcs.md` has eight, matched to kinds of product. Take the closest and bend it. Do not stack two.
4. **Lay out the sections.** For each one: its job, what is seen, what is said, what moves, and how it hands over to the next. `references/sections.md` lists the jobs a section can have, and the ones pages usually do not need.
5. **Write every word.** Headlines, body, buttons, form states, errors, footer, page title. `references/copy.md` has the method and the tests.
6. **Check it.** Run `python scripts/copycheck.py story.md`, then do the read-aloud and the cover-the-logo tests by hand. Fix, run again.
7. **Hand over** `story.md`, filled in from `assets/story-template.md`. Show the person the spine and the headlines in chat, not the whole file. Those are what they need to react to.

`references/worked-examples.md` has three complete spines and flows for very different products. Read it when you are unsure how bold to be. Do not reuse their lines or their order.

## The spine

| Line | Question | Good sign |
|---|---|---|
| **Love** | What does this person love doing, or badly want? | It has nothing to do with the product |
| **Villain** | What gets between them and it? | You can film it. "Folders called final_v7", not "inefficiency" |
| **Turn** | What flips? One sentence. | It would make them stop scrolling if it were alone on a black screen |
| **New life** | What does an ordinary day look like after? | It is about their day, not your features |
| **One action** | What should they do before they leave? | One verb. The same button everywhere |

Then one more, because it decides the art: **the living thing.** What person, animal, object or place could stand for the *feeling after*? A sleeping dog for "it is handled". A lit window for "someone is home". A plant for "it grows by itself". This becomes the hero, and later the companion that ties the page together. It has to mean something. If you cannot say what it stands for in five words, it is decoration.

### Why this order

People do not arrive wanting your product. They arrive in the middle of their own life. Start with what they love and they feel seen. Name the villain precisely and they think "yes, exactly". Only then does the turn land, because now there is something to be saved from. If the product shows up before the pain, it is an answer to a question nobody asked.

This is also why features come late and are shown as a day, not a list. A list has to be imagined. A day has already been lived.

## Rules that keep the flow alive

- **One idea per screen.** If a section needs an "and", it is two sections, or one of them is not needed.
- **Every section ends by opening the next.** Write the hand-over down: a colour, an object, a sentence left unfinished. If two sections could swap places and nobody would notice, the flow is broken.
- **Loud, then quiet.** After a big moment, give a calm one. Two spectacles in a row cancel out.
- **Let them touch it by the middle.** Somewhere before the questions, the reader should use the thing: a toy, a live piece of the product, a slider with their own number. Being told is weaker than having done.
- **Show the whole life of the product, not one trick.** Before, during, after, and what happens while they are not looking.
- **Cut whatever does not move the story.** The usual suspects: a wall of logos nobody recognises, a section that only shows your logo in 3D, three icon cards, "how it works" repeated after you already showed it. Ask of each section: what does the reader know, feel or want after this that they did not before? No answer, no section.
- **The theme serves the product.** If the idea is a train, a kitchen or outer space, use it for feeling and light. The moment labels, menus and buttons join in ("Boarding now", "Next stop: pricing"), the reader is decoding a costume instead of understanding you.

## Honesty is part of the craft

One invented number costs more trust than ten real ones earn.

- No made-up reviews, customers, logos, counts, ratings or awards. If there is no proof yet, use what is true: who made it, why, what it does today, the demo itself.
- Label what is not real. "Example data". "Coming". "Early preview". Said plainly, it reads as confidence.
- Every claim in `story.md` gets a source in the claims table. No source, no claim.
- Scarcity and deadlines only if they are real.
- If the person asks for fake proof, say why you will not and offer the strongest true version.

## What good looks like

Read only the headlines from top to bottom. They should tell the whole story to someone who sees nothing else, in the voice of a person, and at least one should make you smile or wince. If they read like a contents page, go back to the spine.

## Working with other skills

If the person also wants the page designed or built, pass `story.md` on to the `living-page` skill if it is there. If it is not, hand the file to whatever builds the page and stay around: when a layout does not fit the words, change the layout first, then the words, and the story last.
