"""The example from references/deck-format.md. python3 build.py example_deck.py --theme ember --out OUT"""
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
