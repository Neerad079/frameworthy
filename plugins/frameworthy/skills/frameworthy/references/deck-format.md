# Writing a deck file

A deck is a short Python file. `build.py` turns it into a live deck, a local preview and a PowerPoint file.

```python
from kit import *                       # the engine, the theme's colours and ready-made pieces
TITLE = 'Sentinel: Round 1'
SECTIONS = {'a': {'description': 'The idea', 'start': 'cover'}}   # optional
DECK = []

s = S(1, 'cover', 'Sentinel: agents investigate, a person approves',
      'Speaker notes: the full explanation, in a speaking voice.')
DECK.append(s)
s.text('GENISYS ’27, problem 06', 128, 112, 900, 32, MUTED, [('fade', .2, .6)])
s.head('Agents investigate.', 128, 600, 72, INK, [('wipeL', 1.8, .6)], tag='h1')
foot(s, 'The idea', 1, 10)

s = S(2, 'flow', 'How it works', 'Notes...')
DECK.append(s)
top(s, 'Agents ask, the platform acts', 'One line of context.', n=2)
elbow(s, [(428, 456), (500, 456)], 1.3)
s.packet([(278, 456), (650, 456)], 2.0, 2.4, ACC, 20)   # before the boxes, so it passes under them
box(s, 128, 420, 300, 72, 'Orchestrator', [('fade', 1.1, .35)])
box(s, 500, 420, 300, 72, 'Analyst approves', fill=ACC, c=ON, m='gate')
foot(s, 'How it works', 2, 10)
```

Run: `python3 scripts/build.py my_deck.py --theme ember --out out/` then `python3 scripts/check.py out/`.

## The canvas
1920 × 1080 px. Margins 128 px. Content between y 128 and 920; the footer sits at y 984. Text is at least 24 px.

## Colours (from the theme)
`INK` text, `PAPER` ground, `PANEL` box fill, `MUTED` secondary text, `LINE` hairlines, `ACC` the accent, `ON` text on the accent, `TINT` a soft accent fill, `STRONG` accent-coloured text on the ground.

## Slide calls
| Call | Draws |
|---|---|
| `S(n, id, title, notes)` | A new slide. `title` is read by screen readers; `notes` are the speaker notes |
| `s.text(t, x, y, w, size, colour, anims, b=False, al='left', lh=1.3, mono=False)` | Body text. `\n` breaks a line. Editable in PowerPoint |
| `s.head(t, x, y, size, colour, anims, w='O' or 'D', right=False, ls=0)` | A headline in the heading (`O`) or display (`D`) face, drawn as a shape in PowerPoint. `y` is the top of the capitals |
| `s.cen(t, x, w, y, size, colour, anims)` | A headline centred in a box of width `w` |
| `s.rect(x, y, w, h, fill, anims, bw=0, bc=None, sh=False, m=None)` | A rectangle; `bw`/`bc` border, `sh` the theme's offset shadow |
| `s.dot(...)` | Same, as an ellipse |
| `s.line(x1, y1, x2, y2, colour, w, anims, head=False, dash=False)` | A straight line or arrow |
| `s.poly(points, colour, w, anims, head=False, dash=False)` | An elbowed line or arrow |
| `s.path(d, x, y, w, h, viewbox, fill, stroke, sw, anims)` | A drawn icon from an SVG path (M L H V C Q Z only) |
| `s.packet(points, begin, dur, colour, size)` | A square that travels the path forever: a request, data |
| `s.travel(x, y, w, h, fill, segments)` | A one-off journey ending at (x, y); each segment `(t0, t1, (dx0, dy0), (dx1, dy1))` |
| `s.runner(x, y, size, fill, (border, colour), points, dur)` | A marker circling a closed loop |
| `s.vhead(t, x, y, w, h, size, colour, fill)` | A filled bar with vertical text |

## Kit pieces
| Call | Draws |
|---|---|
| `top(s, title, lead, n=2)` | The standard heading block with the slide number (pixel squares in Ember) |
| `box(s, x, y, w, h, label, anims, size=30, fill=None, c=None, sub=None, m=None)` | A labelled box in the theme's style |
| `elbow(s, points, start, colour=None, dash=False)` | An animated elbow arrow |
| `foot(s, section, n, total)` | The footer |
| `word(text, x, y, size)` + `put_pixels(s, pts, colour)` | A word made of squares (pixel fonts only) |
| `match(prev, targets)` | Pairs squares between slides so Morph moves each to its nearest new place |

## Order matters
Later calls paint on top. Draw lines and travelling packets first, then the boxes they connect, then labels. A packet that starts and ends under a box looks like it comes out of one and goes into the other.

## Moving between slides
Give an element the same `m='name'` on two neighbouring slides, and it glides from one place to the other (Morph in PowerPoint, magic move live). Use this for the accent block, the rule under the title, the logo.

## Limits
- At most 200 elements a slide.
- A box plays at most two animations.
- Keep slide ids to letters, digits, `-` and `_`.
