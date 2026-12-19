# frameworthy

A skill that makes presentations that show instead of tell. It bundles four design skills (awwwards first, used on every deck), makes one template per skill from your own content, builds the one you choose as a full deck, adds meaningful animation, runs a de-slop pass, and delivers a live slide deck plus a native PowerPoint file with animations, Morph transitions and speaker notes.

## What's inside
| Path | What it is |
|---|---|
| `SKILL.md` | The workflow the agent follows |
| `references/skills/` | **The four bundled design skills: awwwards (primary, used on every deck), impeccable, taste-skill, awesome-design-md** |
| `references/` | Visual-first rules, the design system and its five moves, de-slop bans, motion, templates, deck format |
| `themes/` | Six templates: Ember, Lamp, Terminal, Editorial, Poster, Studio |
| `scripts/` | The engine (`build.py`, `engine.py`, `kit.py`, `pptx_out.py`), the template sampler, the checker, an example deck |
| `fonts/` | Open-licensed fonts used by the templates |
| `guide/` | The design guide as a PDF |
| `licenses/`, `THIRD_PARTY_NOTICES.md` | Licences of the references and fonts |

## Requirements
Python 3.10+ with `pip install -r requirements.txt`. The checker also needs Playwright with a Chromium or Chrome browser.

## Try it
```bash
python3 scripts/build.py scripts/example_deck.py --theme ember --out out/
python3 scripts/check.py out/
```

## Publishing
The skill is plain files, so one public GitHub repository can serve several places at once.

**Claude Code plugin marketplace.** Lay the repository out like this:
```
.claude-plugin/marketplace.json
plugins/frameworthy/.claude-plugin/plugin.json
plugins/frameworthy/skills/frameworthy/   (this folder)
```
`marketplace.json`:
```json
{
  "name": "neerad-skills",
  "owner": { "name": "Neerad S Ramesh" },
  "plugins": [
    { "name": "frameworthy", "source": "./plugins/frameworthy",
      "description": "Visual-first, animated presentations with five templates to choose from." }
  ]
}
```
`plugin.json`:
```json
{ "name": "frameworthy", "version": "1.0.0",
  "description": "Visual-first, animated presentations with five templates to choose from.",
  "author": { "name": "Neerad S Ramesh" }, "license": "MIT" }
```
People then install it with `/plugin marketplace add <owner>/<repo>` and `/plugin install frameworthy@neerad-skills`. Check the current Claude Code plugin docs before publishing, as the format may change.

**Skill directories.** The same repository can be listed in skill directories that index GitHub repositories, and installed with their command-line tools where they offer one.

## Licence
MIT for the skill's own text and code (see `LICENSE`). Fonts are under the SIL Open Font License; reference credits are in `THIRD_PARTY_NOTICES.md`.
