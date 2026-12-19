# The design system

A deck's look is a few decisions made once and kept on every slide. This file names those decisions and the five moves the skill follows to make them.

## What a look is made of

| Part | What it decides |
|---|---|
| Colour roles | Ground, text, muted text, panel, line, one accent and the colour that sits on it. Roles, not loose hex codes |
| Type | A heading face, a display face for big numbers and titles, a body face, a mono face for labels. A size scale with big jumps |
| Grid and spacing | 128 px margins, a fixed title position, a footer band, consistent gaps |
| Shape | One border weight, one corner rule, one shadow rule (or none) |
| Motion | What moves, how fast, and the one move this look is known for |
| Pieces | Boxes, arrows, rows, number blocks, footers, drawn the same way every time |
| Voice | Short, concrete titles that state the point. No hype words |
| Bans | The things this look never does (`de-slop.md`) |

Each template in `themes/` fixes all of these in one JSON file, so changing the look of a whole deck means changing one word.

## The five moves

### 01 Brief: find what must be said
Read the material and list every topic that must appear, who is watching, and the hard limits. Nothing on that list is dropped later.
- Ask for the organiser's rules if there are any; they decide slide count and format.
- Note what the audience already knows, so you don't explain it.
- Write the one sentence the audience should remember.

> **Prompt.** Read my material and list: the audience, the one sentence they should remember, every topic that must appear, and the limits (slides, time, format). Don't write slides yet.

### 02 Pick: one template per skill
Make at least five templates, each through a different reference skill, from the user's own content, and let them choose. Awwwards shapes all of them.
- Awwwards, Impeccable, Taste (taste-skill), Design file (awesome-design-md), and Ember (all four combined, always included).
- Write the deck's Concept Card first with awwwards; every template expresses the same idea in a different skill's hand.
- Label each preview with the skill that made it. No animation yet, only still slides.

> **Prompt.** Write my deck's Concept Card with the awwwards skill, then make my cover, my key diagram and one number slide as five templates, one per reference skill, plus Ember. Label each with its skill and let me choose.

### 03 Build: one idea per slide
Write the full deck in the chosen look. Every slide has a visual and one accent. Detail goes to the notes.
- Use the patterns in `visual-first.md`.
- Check each slide against the word limits.
- Run `check.py` until it prints no problems.

> **Prompt.** Build the whole deck in the template I chose. Keep every topic from the brief, at most 40 words a slide, and put the explanation in the speaker notes.

### 04 De-slop: cut the generic
Go through `de-slop.md`, critique with impeccable, score against awwwards' quality bar, fix every hit, then answer the two questions.
- Look at the slides as a stranger would, at a glance.
- Any slide that looks like a default template gets one real decision: a bigger number, a cropped word, a real diagram.

> **Prompt.** Review my deck against the bans. List each hit with its slide number, fix it, and show me before and after.

### 05 Animate: make it move with meaning
Add motion last, following awwwards' `references/motion.md` and this skill's `motion.md`. Motion should explain something (a request travelling, a step lighting up), never just decorate.
- One signature moment per slide.
- Continuous motion between slides.
- The finished frame shows everything.

> **Prompt.** Animate the deck: stage each slide in reading order, give each one signature moment, and make the transitions continuous.

## The reference skills
Four open-source skills are bundled in `references/skills/`, unmodified and with their licences. `references/skills/README.md` says how each applies to slides.

| Skill | Role | Main files |
|---|---|---|
| **awwwards** (MIT) | **Primary. Used on every deck**: concept, art direction, type, poster frames, signature moment, motion, quality bar | `SKILL.original.md`, `references/concepts.md`, `art-direction.md`, `typography.md`, `motion.md`, `quality-bar.md` |
| impeccable (Apache 2.0) | Makes the Impeccable template; drives critique and polish | `SKILL.original.md`, `reference/shape.md`, `craft.md`, `critique.md`, `distill.md` |
| taste-skill (MIT) | Makes the Taste template; copy, diagrams, real pictures | `SKILL.original.md`, `references/system.md`, `copy.md`, `diagrams.md` |
| awesome-design-md (MIT) | Makes the Design file template; a look written as one file of roles and rules | `README.md`, `examples/` (structure only) |

## Checklist
- [ ] Every topic from the brief has a slide and a place on it
- [ ] Concept Card written with awwwards
- [ ] At least five templates shown, each labelled with the skill that made it, one chosen by the user
- [ ] Every slide has one idea, one visual and one accent
- [ ] Word limits kept; the detail is in the notes
- [ ] `check.py` prints no problems
- [ ] De-slop pass done and both questions answered
- [ ] Motion added last; the finished frames show everything
- [ ] Placeholders listed for the user; untested parts named
