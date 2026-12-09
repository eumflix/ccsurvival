import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Mahler Symphony 5, IV Adagietto, bars 3-7 (theme, RH top voice). Piano transcription by Bjørn Breimo,
# IMSLP #468210, CC BY-SA 4.0. Pitches read from the PDF's vector glyph positions; rhythm checked against the image.
rh = ['E4:1 F4:1.5 F4:.5 B-4:.5 A4:.5',
      'A4:1 G4:1.5 G4:.5 A4:.5 B-4:.5',
      'C5:1.5 C5:.5 D5:1.5 C5:.5',
      'C5:1 B4:1.5 B-4:.5 D5:.5 B-4:.5',
      'B-4:1 A4:1.5 C5:.5 B-4:.5 F#4:.5']
build('mahler5_adagietto_theme_bars3-7', rh, None, -1, '4/4', 50, sys.argv[1], dyn={1: 'pp'})
