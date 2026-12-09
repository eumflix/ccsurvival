import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Mahler Symphony 2, V Chorale "Aufersteh'n" opening, bars 472-477 (6 bars), solo piano arr. A. Gergiev (public domain, dedicated),
# ed. E. Pouliot, IMSLP #985850 (CC BY-SA 4.0 for the edition). Pitches read from vector PDF glyph positions; rhythm checked against the image.
rh = ['[G-3,B-3,D-4]:2 [G-3,B-3,E-4]:2',
      '[G-3,B-3,D-4]:2 r:1 [F3,B-3]:.5 D-4:.5',
      '[B-3,D-4,G-4]:1 [B-3,D-4,F4]:1 [G-3,B-3,E-4]:2',
      '[G-3,B-3,D-4]:2 r:1 [F3,B-3]:.5 D-4:.5',
      '[D-4,F4,A-4]:2 [B-3,E-4,G-4]:2',
      '[D-4,F4,A-4]:2 [D-4,F4,B-4]:2']
lh = ['G-2:2 [E-2,E-3]:2',
      '[D-2,D-3]:2 r:1 B-1:.5 D-2:.5',
      '[G-2,G-3]:1 [F2,F3]:1 [E-2,E-3]:2',
      '[D-2,D-3]:2 r:1 B-1:.5 D-2:.5',
      '[D-2,D-3]:2 [E-2,E-3]:2',
      '[D-2,D-3]:2 [B-1,B-2]:2']
build('mahler2_finale_chorale_bars1-6', rh, lh, -6, '4/4', 48, sys.argv[1], dyn={1: 'ppp'})
