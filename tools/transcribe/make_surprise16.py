import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Haydn Symphony 94 'Surprise', II Andante, bars 1-16 (melody RH + ff chord of the "surprise" at bar 16). IMSLP #30133 (PD), PDF p.9.
a = ['C4:.5 C4:.5 E4:.5 E4:.5', 'G4:.5 G4:.5 E4:1', 'F4:.5 F4:.5 D4:.5 D4:.5', 'B3:.5 B3:.5 G3:1',
     'C4:.5 C4:.5 E4:.5 E4:.5', 'G4:.5 G4:.5 E4:1', 'C5:.5 C5:.5 F#4:.5 F#4:.5', 'G4:1 r:1']
rh = a + a[:7] + ['G4:.5 r:.5 [B4,D5,G5]:1']
lh = ['r:2'] * 15 + ['r:1 G2:1']
build('surprise_andante_bars1-16', rh, lh, 0, '2/4', 100, sys.argv[1], dyn={1: 'p', 9: 'pp', 16: 'ff'})
