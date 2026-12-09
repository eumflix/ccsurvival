import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Mahler Symphony 1, III (Frere Jacques in minor), bars 1-8, piano transcription by Bjorn Breimo, IMSLP #464158, CC BY-SA 4.0.
# Pitches read from PDF glyph coordinates (vec2.py); rhythm checked against the image.
fj = 'D3:1 E3:1 F3:.5 E3:.5 D3:1'
fga = 'F3:1 G3:1 A3:2'
dn = 'A3:.75 B3:.25 A3:.5 G3:.5 F3:.5 E3:.5 D3:1'
rh = ['r:4', 'r:4', fj, fj, fga, fga, dn, dn]
lh = ['D2:1 A1:1 D2:1 A1:1'] * 8
build('mahler1_mvt3_bars1-8', rh, lh, -1, '4/4', 56, sys.argv[1], dyn={1: 'pp'})
