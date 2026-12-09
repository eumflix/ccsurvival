import sys; sys.path.insert(0, 'tools/transcribe')
from lib import build
# Mozart Symphony 41 "Jupiter", IV Finale, 4-note fugue subject C-D-F-E (whole notes), bars 1-4, from Meves piano arr. IMSLP #107362 (PD), PDF p.15.
rh = ['C4:4', 'D4:4', 'F4:4', 'E4:4']
build('jupiter_IV_subject_bars1-4', rh, None, 0, '4/4', 150, sys.argv[1], dyn={1: 'p'})
