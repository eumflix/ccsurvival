import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Mozart Symphony 41 'Jupiter', I Allegro vivace, bars 1-2 (opening motif, piano arr. Meves, IMSLP #107362). RH octave doubling, LH A/F-less simplification: C3.
t = '[C4,C5]:1 r:.5 G4:1/6 A4:1/6 B4:1/6'
rh = [f'{t} {t}', '[C4,C5]:1 r:1 r:1 C5:.5 r:.5']
lh = ['[C3,C4]:1 r:.5 G3:1/6 A3:1/6 B3:1/6 [C3,C4]:1 r:.5 G3:1/6 A3:1/6 B3:1/6', '[C3,C4]:1 r:3']
build('jupiter_I_bars1-2', rh, lh, 0, '4/4', 144, sys.argv[1], dyn={1: 'f'})
