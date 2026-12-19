# The reference skills

These four open-source skills are this skill's design brain. They are bundled unmodified, each with its licence. Each skill's own SKILL.md is renamed `SKILL.original.md`, so that this package holds only one SKILL.md. They were written for websites; this file says how to use each one for slides, and which files to read.

| Skill | Role here | Used for |
|---|---|---|
| **awwwards** | **The primary skill. Used on every deck, about 90% of the design thinking** | Concept, art direction, type, poster frames, one signature moment, motion, quality bar. Also its own template |
| impeccable | Second lens | A precise, restrained template; the critique and polish pass |
| taste-skill | Second lens | A content-first, picture-led template; copy and diagrams |
| awesome-design-md | Second lens | A product-system template; writing the look down as one file of roles and rules |

Every template is made **through** one of these skills (see `../templates.md`). Awwwards is applied on top of all of them, because its rules (one idea, poster frames, one signature moment, continuous motion) are what make a deck catch the eye.

---

## awwwards (primary): `awwwards/`

Read `awwwards/SKILL.original.md` in full before step 3 of every deck, and again before step 5.

**Translation from a website to a deck**

| In the website skill | In a deck |
|---|---|
| The site, the visitor | The deck, the audience |
| Concept Card in DESIGN.md | A Concept Card for the deck, written before the templates |
| Section | Slide |
| Hero / loader | The cover |
| Page transitions, "continuous motion between states" | Morph and magic move between slides (shared `m=` names) |
| Signature moment | One for the deck, plus one small moment per slide |
| "Every static frame is a poster" | The finished frame of every slide must look composed |
| Usability 30%: "know where you are in 3 seconds" | One idea per slide, readable in 3 seconds |
| Composition plan, a different layout family per section | A layout per slide in the outline; vary the families |
| Genericness test | Run it on every template before showing it |

**Read**
- `SKILL.original.md`: "What makes a site win", Phase 1 (Concept) and Phase 2 (Art direction), the Hard rules.
- `references/concepts.md`: finding the deck's idea from the subject's own world. Write three concepts from different territories, score them, pick one.
- `references/art-direction.md`: palettes by role, the AI-default palettes to avoid.
- `references/typography.md`: display type as an image; roles first.
- `references/layout.md`: composition and rhythm.
- `references/motion.md`: the motion verb, choreography, durations. This drives step 5.
- `references/content.md`: specific words over generic ones.
- `references/quality-bar.md`: the rubric. Score each template and the final deck against it.

**Skip for slides**: `nextjs.md`, `astro.md`, `webgl.md`, `engine.md`, `ship.md`, `quality.md` (web performance and SEO), and `scripts/` (they serve and audit websites).

**The Concept Card for a deck**
```
Idea:        one sentence a stranger understands
Metaphor:    the world the deck borrows its rules from (from the subject, not from trends)
Signature:   the one moment people will remember, and which slide carries it
Emotion:     what the first 3 seconds of the cover should feel like
Motion verb: how things move here ("lock into place", "settle like paper", "route like packets")
Screenshot:  the slide someone would photograph
```

---

## impeccable: `impeccable/`

A design director's toolkit of named moves. Read `impeccable/SKILL.original.md`, then only the reference files for the move you are making.

| When | Read |
|---|---|
| Making its template | `reference/shape.md`, `reference/craft.md`, `reference/typeset.md`, `reference/colorize.md`, `reference/layout.md` |
| The de-slop pass (step 6) | `reference/critique.md`, `reference/critique-rubric.md`, `reference/audit.md` |
| A slide is too loud or too dull | `reference/quieter.md`, `reference/bolder.md` |
| Too much on a slide | `reference/distill.md`, `reference/clarify.md` |
| A diagram or figure | `reference/visualize.md` |
| Motion | `reference/animate.md`, `reference/delight.md` |

**Not bundled**: its `scripts/` (the browser detector and CLI). If its instructions call a script, apply the rule by eye instead, or install impeccable from its repository.

---

## taste-skill: `taste-skill/`

Anti-slop, content-first page building. Read `taste-skill/SKILL.original.md` sections "House rules", "The kind of business decides everything" and "Never".

| When | Read |
|---|---|
| Making its template | `references/system.md`, `references/layout-v4.md`, `library/palettes.json`, `library/type.json` |
| Writing slide words | `references/copy.md`, `references/copy-voice.md`, `references/copy-tells.md` |
| Diagrams and cards | `references/diagrams.md`, `references/cards.md` |
| Photos | `references/photos.md` (real or licensed pictures only) |
| A signature moment | `references/moments.md` |

**Not bundled**: `assets/` and `scripts/` (38 MB of web components and a browser checker). Where it points to them, apply the idea with this skill's engine.

---

## awesome-design-md: `awesome-design-md/`

The idea that a whole look fits in one file of roles and rules, which is what `themes/*.json` is. Read `README.md` for the method and the three files in `examples/` for the format (colour roles, type scale, components, do and don't).

The examples describe real companies' sites. Use them **only for their structure**. Never copy a company's colours, fonts or name into a template.

---

## Licences
Each folder keeps its own licence: `awwwards/LICENSE` (MIT), `impeccable/LICENSE` (Apache 2.0) with `impeccable/NOTICE.md`, `taste-skill/LICENSE` (MIT), `awesome-design-md/LICENSE` (MIT).
