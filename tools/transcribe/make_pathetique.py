import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Tchaikovsky Symphony 6 'Pathetique', I, 2nd theme (Andante), pickup + bar 1, melody in octaves only.
# Source: IMSLP #61877 (arr. W. Niemann, Peters 1927), p.8 of the PDF. Inner voices/bass chords not transcribed.
rh = ['r:2 r:.5 F#5:.5 E5:.5 D5:.5', 'B4:.5 A4:.5 F#4:.5 A4:.5 D5:1.5 B4:.5']
lh = ['r:2 r:.5 F#4:.5 E4:.5 D4:.5', 'B3:.5 A3:.5 F#3:.5 A3:.5 D4:1.5 B3:.5']
build('pathetique_I_theme2_bars0-1', rh, lh, 2, '4/4', 69, sys.argv[1], dyn={1: 'p'})
