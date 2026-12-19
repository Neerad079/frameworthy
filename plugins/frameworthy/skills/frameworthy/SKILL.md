---
name: frameworthy
description: Frameworthy makes presentations that show instead of tell. Builds at least five templates from the user's content, each made through a different design skill (awwwards first), then turns the chosen one into an animated deck (a live slide deck and a native PowerPoint file). Use for any request for slides, a deck, a pitch or a presentation.
---

# Frameworthy

A deck is something people watch, not something they read. Every slide here carries one idea, says it with a picture, a diagram, a number or a short statement, and leaves the detail in the speaker notes. A deck that keeps all the important topics but never feels heavy is the goal.

## The reference skills are the core

`references/skills/` bundles four design skills. They decide how every deck looks and moves. Start with `references/skills/README.md`, which says how each one applies to slides and which files to read.

- **awwwards is the primary skill. Use it on every deck.** Its rules shape the concept, art direction, type, poster frames, the signature moment and all the motion. Read `references/skills/awwwards/SKILL.original.md` before the templates (step 3) and again before animating (step 5).
- **impeccable, taste-skill and awesome-design-md** each make one template, and impeccable also drives the de-slop pass.
- Each template is made through one skill. The themes in `themes/` are only each skill's starting point.

Also read, in this order: `references/visual-first.md` (word limits, text into pictures), `references/design-system.md` (the parts of a look and the five moves), `references/de-slop.md` (what never ships). Read `references/templates.md` at step 3, `references/motion.md` at step 5 and `references/deck-format.md` when you write slides.

## The workflow

### 1. Brief
Read everything the user gave you. Write down in a few lines:
- who will watch, and what they should think or do afterwards,
- hard limits (slide count, file format, time, required sections),
- every topic that must appear. Nothing on this list may be dropped later. Shorten it, never cut it.

Ask at most one question, and only if a wrong guess would waste the build. Otherwise state your assumption in one line and go on.

### 2. Concept and outline (awwwards)
Following awwwards Phase 1 (`references/skills/awwwards/references/concepts.md`), write three concepts from different territories, score them, and pick one. Write the deck's **Concept Card** (format in `references/skills/README.md`).

Then outline: one line per slide, with its title, its single idea and the visual you will use (`visual-first.md`). Vary the layout families across slides. Default length is 7 to 10 slides. Check the outline against the topic list from step 1.

### 3. Templates: one per skill, at least five
Follow `references/templates.md`:
1. **Awwwards**, from the awwwards skill,
2. **Impeccable**, from impeccable,
3. **Taste**, from taste-skill,
4. **Design file**, from awesome-design-md,
5. **Ember**, all four combined, always included.

For each one, read that skill's files, apply its method to this content to set the theme (palette, type, signature, motion verb), and build the same three slides: the cover, the key diagram, one number or statement. Apply awwwards on top of every template: same Concept Card, genericness test, every frame a poster.

- Build with `python3 scripts/build.py <3-slide deck> --theme NAME --out OUT/NAME --no-pptx` (or `scripts/sampler.py` as the deck).
- Run `python3 scripts/check.py OUT/NAME` and fix every problem it prints.
- Show them side by side. Label each with its name, **the skill that made it**, and one line on its idea.
- Templates are still. **No animation yet.**
- Ask the user to choose. Stop and wait for the answer.

### 4. Build the chosen template
Write the full deck in the chosen theme (`references/deck-format.md`). Keep the skill that made the template open while you build, and apply its rules to every slide. Keep each slide within the word limits, and put the full explanation in each slide's notes, in a speaking voice. Run `check.py` and fix problems until it prints none.

### 5. Animate (awwwards)
Read `references/skills/awwwards/references/motion.md`, then `references/motion.md` for how its ideas map to this engine. Use the Concept Card's motion verb everywhere. Give the deck one signature moment and each slide a small one, and make motion between slides continuous. Requests and data travel along the diagrams. The finished frame must show everything, because some viewers never press play. Check with `check.py OUT --at 0.5,1.5,3`.

### 6. De-slop pass (impeccable and awwwards)
Go through `references/de-slop.md` slide by slide. Then critique the deck with impeccable (`reference/critique.md`, `reference/critique-rubric.md`) and score it against awwwards' `references/quality-bar.md`. Fix every hit, then answer the two questions at the end of `de-slop.md`.

### 7. Deliver
- `build.py` writes three things: `project/` (files for a Slides artifact), `preview/` (local HTML) and a `.pptx` with native animations, Morph between slides and speaker notes.
- If the session offers a Slides artifact type, create one and send the `project/` files. Upload the theme's font files as assets first, write the returned URLs to a JSON file (`{"Outfit-600.woff2": "/_blob/..."}`) and rebuild with `--font-urls` so the live deck uses the real fonts.
- Send the `.pptx` when the user needs a file. Tell them that Morph needs PowerPoint 2019 or Microsoft 365, and that headlines are drawn as shapes so they look the same everywhere but can't be retyped.
- Say in one line what you could not test.

## Rules that hold everywhere
- Every word on a slide is the user's material or written from it. Never invent a statistic, a result, a quote or a logo. Use a bracketed placeholder such as `[Team name]` and list the placeholders at hand-over.
- Never copy a real company's colours, fonts or name from awesome-design-md's examples into a template.
- Text is at least 24 px on a 1920 × 1080 slide. Nothing below y 920 except the footer.
- One accent colour, used for the one thing that matters on each slide.
- The reference skills were written for websites. Use their ideas, not their web stack (Next.js, WebGL, their scripts).
