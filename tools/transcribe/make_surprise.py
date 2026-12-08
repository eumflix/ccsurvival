import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Haydn Symphony 94 'Surprise', II Andante, bars 1-8 (RH only; LH rests). IMSLP #30133 (Horn arr.)
rh = ['C4:.5 C4:.5 E4:.5 E4:.5', 'G4:.5 G4:.5 E4:1', 'F4:.5 F4:.5 D4:.5 D4:.5', 'B3:.5 B3:.5 G3:1',
      'C4:.5 C4:.5 E4:.5 E4:.5', 'G4:.5 G4:.5 E4:1', 'C5:.5 C5:.5 F#4:.5 F#4:.5', 'G4:1 r:1']
lh = ['r:2'] * 8
build('surprise_andante_bars1-8', rh, lh, 0, '2/4', 100, sys.argv[1], dyn={1: 'p'})
