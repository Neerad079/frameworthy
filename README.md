<div align="center">

<a href="#install"><img src="docs/media/nav-install.svg" alt="Install" height="36"></a>
<a href="#demo"><img src="docs/media/nav-demo.svg" alt="Demo" height="36"></a>
<a href="#templates"><img src="docs/media/nav-templates.svg" alt="Templates" height="36"></a>
<a href="#how-it-works"><img src="docs/media/nav-how.svg" alt="How it works" height="36"></a>
<a href="#structure"><img src="docs/media/nav-structure.svg" alt="Structure" height="36"></a>
<a href="#faq"><img src="docs/media/nav-faq.svg" alt="FAQ" height="36"></a>
<a href="#credits"><img src="docs/media/nav-credits.svg" alt="Credits" height="36"></a>

<img src="docs/media/banner.svg" alt="Frameworthy: presentations that show instead of tell" width="100%">

**A Claude Code plugin that turns your content into an animated deck.**<br>
See it in at least five designs, pick one, and get a live slide deck plus a real PowerPoint file.

![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-ff6b1a?style=flat-square&labelColor=1c1a16)
![Native .pptx output](https://img.shields.io/badge/output-native_.pptx-ff6b1a?style=flat-square&labelColor=1c1a16)
![Python 3.10+](https://img.shields.io/badge/python-3.10+-ff6b1a?style=flat-square&labelColor=1c1a16)
![MIT licence](https://img.shields.io/badge/licence-MIT-ff6b1a?style=flat-square&labelColor=1c1a16)

<img src="docs/media/hero-lamp.gif" alt="The first two slides of a deck made with Frameworthy, playing in PowerPoint" width="100%">

<sub>Exported straight from PowerPoint, with its native animations and Morph transitions.</sub>

</div>

## Install

In Claude Code:

```
/plugin marketplace add Neerad079/frameworthy
```
```
/plugin install frameworthy@frameworthy
```

Then ask for a deck:

> Make me a pitch deck about &lt;your topic&gt;

<details>
<summary><b>Python packages it uses</b></summary>
<br>

Python 3.10 or newer, plus:

```bash
pip install python-pptx fonttools brotli skia-pathops uharfbuzz numpy scipy lxml playwright Pillow
playwright install chromium
```

Playwright runs the layout checker, which catches text that overlaps, wraps or runs off the slide.

</details>

<details>
<summary><b>Install it as a plain skill, without the plugin</b></summary>
<br>

```bash
git clone https://github.com/Neerad079/frameworthy
mkdir -p ~/.claude/skills
cp -r frameworthy/plugins/frameworthy/skills/frameworthy ~/.claude/skills/
```

</details>

## Demo

### Same pitch, different template
The deck above uses **Lamp**. This is the same pitch in **Ember**, where the title is built from squares that scatter and become the next slide.

<img src="docs/media/ember.gif" alt="The same pitch in the Ember template, with pixel squares assembling into the title" width="100%">

### Diagrams that run
Requests travel along the lines, and the risky one stops at the person who has to approve it.

<img src="docs/media/diagram.gif" alt="An architecture slide with requests moving between agents and an API" width="100%">

### Slides that morph
Shapes move to their place on the next slide instead of vanishing and coming back.

<img src="docs/media/morph.gif" alt="Yellow and black fields morphing from one slide into the next" width="100%">

<sub>Both decks are a real hackathon pitch. Presenter names are replaced with placeholders.</sub>

## Templates

Each template is made through a different design skill, using your content. These are the starting points, shown with sample text.

<img src="docs/media/templates.gif" alt="Six templates in turn: Poster, Terminal, Editorial, Studio, Ember and Lamp" width="100%">

| Template | Made with | The idea |
|---|---|---|
| **Poster** | awwwards | One idea, every frame a poster |
| **Terminal** | impeccable | Precision and restraint |
| **Editorial** | taste-skill | Content first and picture led |
| **Studio** | awesome-design-md | A product system written down as roles and rules |
| **Ember** | all four combined | The signature look, always included |
| **Lamp** | awwwards, second concept | A split field, added when it helps |

## How it works

<img src="docs/media/how-it-works.svg" alt="Eight steps: brief, concept, templates, you choose, build, animate, de-slop, deliver" width="100%">

**Four design skills do the art direction.** awwwards shapes every deck. The other three each bring their own template.

<img src="docs/media/skills.svg" alt="Your content goes through four design skills and becomes five templates. You pick one, and it ships as a live deck and a PowerPoint file" width="100%">

- **One idea per slide.** A slide holds 40 words at most. The detail goes into the speaker notes.
- **Nothing gets dropped.** Every topic in your material is listed first, then matched to a slide.
- **Nothing gets invented.** No made-up statistics, quotes or logos. Gaps become placeholders like `[Team name]`.
- **One accent colour,** used only for the thing that matters on each slide.

<details>
<summary><b>What the de-slop pass removes</b></summary>
<br>

| On the slide | In the words | In the motion |
|---|---|---|
| Walls of bullets | "Revolutionary", "seamless", "unlock" | Everything flying in at once |
| The same card four times | Titles that only name the topic | Bounces and spins with no meaning |
| Decorative icons and stock photos | Claims with no source | Content that only exists mid-animation |
| Gradient text, more than one accent | "Not X, it's Y" lines | Fast flashing |

The full list is in [`de-slop.md`](plugins/frameworthy/skills/frameworthy/references/de-slop.md).

</details>

## Structure

```
frameworthy/
├── .claude-plugin/marketplace.json     lets Claude Code find the plugin
├── docs/media/                         images in this README
└── plugins/frameworthy/
    ├── .claude-plugin/plugin.json
    └── skills/frameworthy/
        ├── SKILL.md                    the workflow Claude follows
        ├── references/                 rules for slides, motion, templates and de-slop
        │   └── skills/                 the four bundled design skills
        ├── themes/                     six starting themes, one JSON file each
        ├── scripts/                    builds the live deck and the .pptx, checks layouts
        ├── fonts/                      open-licensed fonts
        └── guide/                      the design guide as a PDF
```

<details>
<summary><b>Run the engine yourself</b></summary>
<br>

```bash
cd plugins/frameworthy/skills/frameworthy
pip install -r requirements.txt
python scripts/build.py scripts/example_deck.py --theme ember --out out/
python scripts/check.py out/
```

`--theme` takes `poster`, `terminal`, `editorial`, `studio`, `ember` or `lamp`. The build writes the live deck to `out/project/`, a local preview to `out/preview/` and the `.pptx` to `out/`.

To write your own slides, read [`deck-format.md`](plugins/frameworthy/skills/frameworthy/references/deck-format.md). To add a theme, read [`templates.md`](plugins/frameworthy/skills/frameworthy/references/templates.md).

</details>

## FAQ

<details>
<summary><b>Can I edit the PowerPoint file?</b></summary>
<br>

Yes. Shapes, labels, notes and animations are native. The exception is headlines: they are drawn as shapes so they look the same on every computer, which means they can't be retyped. Ask Claude to change them instead.

</details>

<details>
<summary><b>Which PowerPoint version do I need?</b></summary>
<br>

PowerPoint 2019 or Microsoft 365 for Morph. Older versions show a push transition instead.

</details>

<details>
<summary><b>How long are the decks?</b></summary>
<br>

7 to 10 slides by default. Tell Claude if you have a slide limit, a time limit or required sections.

</details>

## Credits

Frameworthy bundles four open-source design skills, unmodified, each under its own licence:
[awwwards](https://github.com/juliobsz/skills) by juliobsz, [impeccable](https://github.com/pbakaus/impeccable) by pbakaus, [taste-skill](https://github.com/Leonxlnx/taste-skill) by Leonxlnx and [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) by VoltAgent.

Frameworthy itself is [MIT licensed](LICENSE). Skill and font licences are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

<div align="center">
<br>

**Made a deck with it? Star the repo so others can find it.**

</div>
