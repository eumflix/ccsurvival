"""Tiny spec -> MusicXML/MIDI helper. Token grammar per bar (space separated):
  C4:0.5  note (pitch:quarterLength)   r:1  rest   [C4,E4,G4]:2  chord
"""
import sys
from music21 import stream, note, chord, meter, key, tempo, dynamics, clef

def tok(t):
    h, d = t.rsplit(':', 1); d = float(eval(d)) if '/' in d else float(d)
    if h == 'r': return note.Rest(quarterLength=d)
    if h.startswith('['): return chord.Chord(h[1:-1].split(','), quarterLength=d)
    return note.Note(h, quarterLength=d)

def part(bars, cl, ks, ts):
    p = stream.Part(); p.insert(0, cl); p.insert(0, key.KeySignature(ks)); p.insert(0, meter.TimeSignature(ts))
    for i, b in enumerate(bars, 1):
        m = stream.Measure(number=i)
        for t in b.split(): m.append(tok(t))
        p.append(m)
    return p

def build(name, rh, lh, ks, ts, bpm, out, dyn=None, extra=None):
    """rh/lh: list of bar strings; ks: sharps(+)/flats(-)."""
    P1 = part(rh, clef.TrebleClef(), ks, ts)
    P1.partName = 'Piano RH'
    parts = [P1]
    if lh:
        P2 = part(lh, clef.BassClef(), ks, ts); P2.partName = 'Piano LH'; parts.append(P2)
    P1.measure(1).insert(0, tempo.MetronomeMark(number=bpm))
    for bar, d in (dyn or {}).items(): P1.measure(bar).insert(0, dynamics.Dynamic(d))
    s = stream.Score()
    for p in parts: s.insert(0, p)
    s.write('musicxml', f'{out}/{name}.musicxml'); s.write('midi', f'{out}/{name}.mid')
    import mido
    m = mido.MidiFile(f'{out}/{name}.mid'); print(name, 'sec=%.1f' % m.length, 'notes=%d' % sum(1 for t in m.tracks for x in t if x.type=='note_on' and x.velocity>0))
