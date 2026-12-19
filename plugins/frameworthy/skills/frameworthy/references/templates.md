# Templates: one per skill

Templates are not picked from a shelf. Each one is **made through one of the reference skills** (`references/skills/`), applied to the user's own content. The themes in `themes/` are each skill's starting point. Change their colours, fonts and signature whenever the skill's method, run on this content, says so.

Always show at least five:

| # | Template | Made with | Starting theme | What the skill contributes |
|---|---|---|---|---|
| 1 | **Awwwards** | awwwards | `poster` (or `lamp`) | The deck's Concept Card made visible: one idea from the subject's world, display type as an image, every frame a poster, one signature move |
| 2 | **Impeccable** | impeccable | `terminal` | Shape and craft: exact type scale, restraint, one signal colour, nothing extra |
| 3 | **Taste** | taste-skill | `editorial` | Content first: plain words in a voice of its own, real pictures, one section per slide |
| 4 | **Design file** | awesome-design-md | `studio` | A product-like system written down as roles and rules: tokens, components, do and don't |
| 5 | **Ember** | all four combined | `ember` | The signature look, always included: Outfit, Doto and Space Mono, orange on paper, offset shadows, pixel squares |

Add a sixth when it helps, usually a second awwwards concept from a different territory (the `lamp` split field is a good base).

## Awwwards runs through all of them
The awwwards skill is the primary skill. Before making any template:
1. Read `references/skills/awwwards/SKILL.original.md`, `references/concepts.md` and `references/art-direction.md`.
2. Write the deck's **Concept Card** (format in `references/skills/README.md`). Every template expresses the same idea, in a different skill's hand.
3. After each template is built, run awwwards' **genericness test** ("would a generic model land here?") and its poster-frame test (does the finished frame look composed?). Fix what fails.

## How to make one template
1. Read the files that `references/skills/README.md` lists for that skill.
2. Copy its starting theme to `themes/<deck>-<skill>.json` and apply the skill's method to the user's content: palette by role, type roles, signature, motion verb. Use only fonts in `fonts/`, or add an open-licensed font together with its licence in `licenses/`.
3. Build the three preview slides (cover, the key diagram, one number or statement) with `scripts/sampler.py` or a 3-slide deck of the user's content.
4. Run `scripts/check.py` and fix every problem.

## What to show the user
For each template: the picture, its name, **the skill that made it**, and one line on its idea, e.g.
> **2 · Impeccable** (made with impeccable): a hairline grid where only the approval step is lit.

Then stop and let them choose.

## The starting themes
| Theme | Skill | Type | Colours |
|---|---|---|---|
| `poster` | awwwards | Rubik 800/900, Rubik | bottle green, bone, soft pink accent |
| `lamp` | awwwards | Big Shoulders Display, Host Grotesk, JetBrains Mono | near-black, cream, yellow field |
| `terminal` | impeccable | Geist, Geist Mono | deep green-black, acid-lime signal |
| `editorial` | taste-skill | Newsreader (+ italic), Rubik | cream paper, ink, oxblood |
| `studio` | awesome-design-md | Overpass | off-white, near-black, cobalt |
| `ember` | all four | Outfit, Doto, Space Mono | warm paper, ink, hot orange |

## Making a new theme file
- `colors` needs `bg`, `text`, `panel`, `muted`, `line`, `accent`, `tint`, `accent_text` and `on_accent` (the text colour on the accent; check it is readable). Text on ground must reach 4.5 : 1 contrast, large text 3 : 1.
- `fonts` needs `heading`, `display`, `body` and `mono`, each with a `file` in `fonts/` and a `google` link if the family is on Google Fonts.
- `signature` is one of `pixel`, `split`, `grid`, `editorial`, `poster` or `cards`.
- Set `skill` to the skill that made it.
