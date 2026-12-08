import sys,os
from music21 import stream,note,chord,key,meter,tempo,instrument,articulations,metadata,dynamics,expressions,layout
Q=1.0;E=0.5
def C(p,ql,vel=None,stacc=False):
    c=chord.Chord(p); c.quarterLength=ql
    if stacc: c.articulations.append(articulations.Staccato())
    if vel: c.volume.velocity=vel
    return c
def N(p,ql,vel=None):
    n=note.Note(p); n.quarterLength=ql
    if vel: n.volume.velocity=vel
    return n
def R(ql): return note.Rest(quarterLength=ql)
def build(midi):
    s=stream.Score(); s.insert(0,metadata.Metadata()); s.metadata.title='Symphony No.3 "Eroica" Op.55 - I. Allegro con brio (piano arrangement, bars 1-7)'; s.metadata.composer='Ludwig van Beethoven'
    rh=stream.Part(); lh=stream.Part()
    rh.insert(0,instrument.Piano()); lh.insert(0,instrument.Piano())
    from music21 import clef
    rhm=[];lhm=[]
    def M(n,part): m=stream.Measure(number=n); return m
    PAIR=['B-3','G4']
    # RH
    m=stream.Measure(number=1); m.insert(0,clef.TrebleClef()); m.insert(0,key.KeySignature(-3)); m.insert(0,meter.TimeSignature('3/4')); m.insert(0,tempo.MetronomeMark(number=180))
    m.append(C(['G4','B-4','E-5','G5'],0.5 if midi else 1,100,True))
    if midi: m.append(R(0.5))
    m.append(R(1)); m.append(R(1)); rhm.append(m)
    m=stream.Measure(number=2); m.append(C(['G4','B-4','E-5','G5'],0.5 if midi else 1,100,True))
    if midi: m.append(R(0.5))
    m.append(R(1)); m.append(R(1)); rhm.append(m)
    for b in (3,4):
        m=stream.Measure(number=b)
        for _ in range(6): m.append(C(PAIR,E,55))
        rhm.append(m)
    m=stream.Measure(number=5)            # 원본: 위 성부 8분음표 6개, 아래 성부 4개
    for i in range(6): m.append(C(PAIR,E,55) if i<4 else N('G4',E,55))
    rhm.append(m)
    m=stream.Measure(number=6)
    for _ in range(6): m.append(C(PAIR,E,55))
    rhm.append(m)
    m=stream.Measure(number=7)
    m.append(C(PAIR,E,60))
    m.append(N('G5',Q,75)); m.append(N('G5',Q,80)); m.append(N('G5',E,85))
    rhm.append(m)
    # LH
    CH=['E-2','B-2','E-3','G3']
    m=stream.Measure(number=1); m.insert(0,clef.BassClef()); m.insert(0,key.KeySignature(-3)); m.insert(0,meter.TimeSignature('3/4'))
    m.append(C(CH,0.5 if midi else 1,100,True))
    if midi: m.append(R(0.5))
    m.append(R(1)); m.append(R(1)); lhm.append(m)
    m=stream.Measure(number=2); m.append(C(CH,0.5 if midi else 1,100,True))
    if midi: m.append(R(0.5))
    m.append(R(1)); m.append(R(1)); lhm.append(m)
    m=stream.Measure(number=3); m.append(N('E-3',2.0,60)); m.append(N('G3',Q,60)); lhm.append(m)
    m=stream.Measure(number=4); m.append(N('E-3',2.0,60)); m.append(N('B-2',Q,60)); lhm.append(m)
    m=stream.Measure(number=5); m.append(N('E-3',Q,60)); m.append(N('G3',Q,60)); m.append(N('B-3',Q,60)); lhm.append(m)
    m=stream.Measure(number=6); m.append(N('E-3',2.0,60)); m.append(N('D3',Q,60)); lhm.append(m)
    m=stream.Measure(number=7)
    v1=stream.Voice(); v1.append(N('C#3',3.0,70))
    v2=stream.Voice(); v2.append(R(E))
    for i in range(5): v2.append(C(PAIR,E,60+i*6))
    m.insert(0,v1); m.insert(0,v2); lhm.append(m)
    for m in rhm: rh.append(m)
    for m in lhm: lh.append(m)
    sg=layout.StaffGroup([rh,lh],symbol='brace'); s.insert(0,rh); s.insert(0,lh); s.insert(0,sg)
    return s
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    build(False).write('musicxml',fp=f'{out}/eroica_I_piano_bars1-7.musicxml')
    build(True).write('midi',fp=f'{out}/eroica_I_piano_bars1-7.mid')
    print('ok')
