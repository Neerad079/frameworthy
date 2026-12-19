# Motion

The source for everything here is the awwwards skill: read `references/skills/awwwards/references/motion.md` first. Its motion verb, choreography and "continuous motion between states" are the rules; this file maps them onto this engine and PowerPoint.

Animation is added last, after the user has chosen a template and the still deck works. Motion should explain something: where a request goes, which step matters, what changed. If it explains nothing, leave it out.

## Principles
1. **One signature moment per slide.** The request that stops at the approval line, the number that lands, the squares that become a word. Everything around it stays quiet.
2. **Every frame is a poster.** Pause anywhere and the slide should still look composed. The finished frame shows everything, because exports, printouts and judges who don't press play only see that frame.
3. **Continuous between slides.** Objects that exist on both slides move to their new place instead of disappearing and reappearing (Morph in PowerPoint, magic move in the live deck). Give them the same `m=` name on both slides.
4. **Reading order.** Title first, then the main visual, then its labels, then the footnote. Left to right on light ground; from the dark side toward the light side when a slide is split.
5. **Short.** A slide is fully shown within about 1.5 seconds. Story slides (architecture, workflow) may take up to 7 seconds, then hold or loop gently.
6. **Meaningful loops only.** Data travelling along a line, a gentle pulse on the thing waiting for a person. Never loops beside body text.

## Timing
| Move | Duration | Note |
|---|---|---|
| Fade, small rise | 0.4 to 0.6 s | Most labels and text |
| Wipe along a line | 0.25 to 1.0 s | Arrows and rules draw in the direction they point |
| Big title from off-slide | 0.9 to 1.0 s | Once per deck, usually the cover |
| A dot travelling | 1.5 to 5 s | Constant speed reads as data |
| Gap between staged items | 0.1 to 0.3 s | |
| Slide to slide (Morph) | 1.0 to 1.3 s | |

## The engine's moves
Write them in an element's `a` list as `(name, start, duration)`.

| Name | What it does | PowerPoint effect |
|---|---|---|
| `fade` | Appears | Fade |
| `inL` `inR` `inU` `inD` | Slides in a short way from that side | Float in |
| `farL` `farR` | Flies in from beyond the edge | Fly in |
| `wipeL` `wipeR` `wipeU` `wipeD` | Revealed in that direction | Wipe |
| `pop` | Grows from a point | Zoom |
| `pulse` | Breathes larger and back, forever | Pulse (repeat) |
| `glow` | Fades softly in and out, forever | Transparency (repeat) |

Travelling things have their own calls: `s.packet(points, begin, dur, colour)` loops along a path, `s.travel(...)` makes a one-off journey that ends at its resting place, `s.runner(...)` circles a loop. See `deck-format.md`.

## By template
Each theme file has a `motion` line. Ember assembles and re-forms squares; Lamp moves its yellow field; Terminal draws lines and sends packets; Editorial fades slowly; Poster has one big move per slide; Studio behaves like an interface (cards rise, a cursor clicks).

## Limits to respect
- In the live deck, a box can play two animations at most. A loop that jumps back to its start must be drawn inside an SVG (the engine's `packet` does this).
- PowerPoint can't test-play here. Say so when you hand over, and keep motion simple enough that it degrades well: with Morph unavailable, PowerPoint falls back to a push transition.
