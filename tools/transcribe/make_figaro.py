"""Mozart - Le nozze di Figaro, Sinfonia (Presto), bars 1-8, piano.
Source: IMSLP #433663, arr. Emanuele Delucchi, CC BY-SA 4.0 (hand-read from the score image)."""
from music21 import stream, note, chord, meter, key, tempo, dynamics, clef, instrument, bar
E, Q = 0.5, 1.0
def n(p, d): return note.Note(p, quarterLength=d)
def r(d): return note.Rest(quarterLength=d)
def eights(ps, o=0):
    out=[]
    for p in ps:
        out.append(n(p, E))
    return out
# melody (RH octave 4, LH octave 3)
def line(octv):
    s=lambda x: x.replace('@',str(octv))
    b1=eights(['D@','C#@','D@','C#@'].__iter__().__class__ and [s(x) for x in ['D@','C#@','D@','C#@']])+[n(s('D@'),Q),r(Q)]
    b2=eights([s(x) for x in ['D@','C#@','D@','E@','F#@','E@','F#@','G@']])
    b3=eights([s(x) for x in ['A@','G#@','A@','G#@']])+[n(s('A@'),Q),r(Q)]
    b4=eights([s(x) for x in ['A@','G#@','A@','A#@','B@','A@','G@','F#@']])
    b5=eights([s(x) for x in ['E@','D#@','E@','F#@','G@','F#@','E@','D@']])
    b6=eights([s(x) for x in ['C#@','D@','E@','D@','C#@','A3','B3','C#@']]) if octv==4 else eights(['C#3','D3','E3','D3','C#3','A2','B2','C#3'])
    return [b1,b2,b3,b4,b5,b6]
rh=line(4); lh=line(3)
rh.append([n('D4',Q),r(Q),r(2*Q)])
rh.append([chord.Chord(['F#4','A4','D5','F#5'],quarterLength=3*Q),chord.Chord(['E4','A4','C#5','E5'],quarterLength=Q)])
lh.append([n('D2',E)]+eights(['D3']*7))
lh.append(eights(['D3']*8))
def mk(bars, cl):
    p=stream.Part(); p.insert(0,cl); p.insert(0,key.Key('D')); p.insert(0,meter.TimeSignature('4/4'))
    for i,b in enumerate(bars,1):
        m=stream.Measure(number=i)
        for x in b: m.append(x)
        p.append(m)
    return p
P1=mk(rh,clef.TrebleClef()); P2=mk(lh,clef.BassClef())
P1.partName='Piano RH'; P2.partName='Piano LH'
P1.measure(1).insert(0,tempo.MetronomeMark(number=168))
P1.measure(1).insert(0,dynamics.Dynamic('pp')); P1.measure(8).insert(0,dynamics.Dynamic('p'))
s=stream.Score(); s.insert(0,P1); s.insert(0,P2)
import sys
out=sys.argv[1] if len(sys.argv)>1 else '.'
s.write('musicxml',out+'/figaro_overture_bars1-8.musicxml'); s.write('midi',out+'/figaro_overture_bars1-8.mid')
