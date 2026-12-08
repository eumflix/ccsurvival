import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Brahms Hungarian Dance No.5 (F# minor, 2/4), bars 1-4, melody only (RH). IMSLP #110610 (Brahms solo edition, PD), PDF p.15.
rh = ['C#4:1.5 F#4:.5', 'A4:1.5 F#4:.5', 'E#4:1.5 F#4:.25 G#4:.25', 'F#4:2']
build('hungarian_dance5_bars1-4', rh, None, 3, '2/4', 130, sys.argv[1], dyn={1: 'f'})
