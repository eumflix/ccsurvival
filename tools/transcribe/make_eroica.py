import sys,os
from music21 import stream,note,chord,key,meter,tempo,instrument,articulations,metadata,layout,clef,tie
Q=1.0;E=0.5
PAIR=['B-3','G4']; OCT=['G4','G5']; CH_R=['G4','B-4','E-5','G5']; CH_L=['E-2','B-2','E-3','G3']
def C(p,ql,vel=None,stacc=False,tp=None):
    c=chord.Chord(p) if isinstance(p,list) else note.Note(p); c.quarterLength=ql
    if stacc: c.articulations.append(articulations.Staccato())
    if vel: c.volume.velocity=vel
    if tp: c.tie=tie.Tie(tp)
    return c
def R(ql): return note.Rest(quarterLength=ql)

# ---- 데이터: 마디별 (오른손, 왼손) 이벤트. 이미지(IMSLP 스캔) 1~8마디 ----
def xml_score():
    s=stream.Score(); s.insert(0,metadata.Metadata())
    s.metadata.title='Symphony No.3 "Eroica" Op.55 - I. Allegro con brio (piano arrangement, bars 1-8)'; s.metadata.composer='Ludwig van Beethoven'
    rh=stream.Part(); lh=stream.Part(); rh.insert(0,instrument.Piano()); lh.insert(0,instrument.Piano())
    def hdr(m,cl,bpm=False):
        m.insert(0,cl); m.insert(0,key.KeySignature(-3)); m.insert(0,meter.TimeSignature('3/4'))
        if bpm: m.insert(0,tempo.MetronomeMark(number=180))
    R_=[]; L_=[]
    for b in (1,2):
        m=stream.Measure(number=b)
        if b==1: hdr(m,clef.TrebleClef(),True)
        m.append(C(CH_R,1,100,True)); m.append(R(1)); m.append(R(1)); R_.append(m)
        m=stream.Measure(number=b)
        if b==1: hdr(m,clef.BassClef())
        m.append(C(CH_L,1,100,True)); m.append(R(1)); m.append(R(1)); L_.append(m)
    for b in (3,4,6):
        m=stream.Measure(number=b)
        for _ in range(6): m.append(C(PAIR,E,55))
        R_.append(m)
    m=stream.Measure(number=5)
    for i in range(6): m.append(C(PAIR,E,55) if i<4 else C('G4',E,55))
    R_.insert(4,m)  # 5마디 위치
    # R_ 순서 정리: 1,2,3,4,5,6
    R_=[x for x in R_ if x.number<=2]+sorted([x for x in R_ if x.number>2],key=lambda x:x.number)
    m=stream.Measure(number=7); m.append(C(PAIR,E,60)); m.append(C(OCT,Q,75)); m.append(C(OCT,Q,80)); m.append(C(OCT,E,85,tp='start')); R_.append(m)
    m=stream.Measure(number=8); m.append(C(OCT,E,85,tp='stop')); m.append(C(OCT,Q,90)); m.append(C(OCT,Q,95)); m.append(C(OCT,E,100)); R_.append(m)
    for b,(a,bq) in {3:(('E-3',2.0),('G3',1.0)),4:(('E-3',2.0),('B-2',1.0)),6:(('E-3',2.0),('D3',1.0))}.items():
        m=stream.Measure(number=b); m.append(C(a[0],a[1],60)); m.append(C(bq[0],bq[1],60)); L_.append(m)
    m=stream.Measure(number=5); m.append(C('E-3',1,60)); m.append(C('G3',1,60)); m.append(C('B-3',1,60)); L_.append(m)
    L_=[x for x in L_ if x.number<=2]+sorted([x for x in L_ if x.number>2],key=lambda x:x.number)
    for b,(n,tp) in {7:(5,'start'),8:(6,'stop')}.items():
        m=stream.Measure(number=b)
        v1=stream.Voice(); v1.append(C('C#3',3.0,70+(b-7)*10,tp=tp))
        v2=stream.Voice()
        if b==7: v2.append(R(E))
        for i in range(n): v2.append(C('B-3',E,60+i*5+(b-7)*10))
        m.insert(0,v1); m.insert(0,v2); L_.append(m)
    for m in R_: rh.append(m)
    for m in L_: lh.append(m)
    s.insert(0,rh); s.insert(0,lh); s.insert(0,layout.StaffGroup([rh,lh],symbol='brace')); return s

def midi_score():
    s=stream.Score(); s.insert(0,tempo.MetronomeMark(number=180))
    def part(): p=stream.Part(); p.insert(0,instrument.Piano()); return p
    rh=part(); lb=part(); lr=part()
    # 오른손
    for _ in (1,2): rh.append(C(CH_R,0.5,100)); rh.append(R(2.5))
    for b in (3,4):
        for _ in range(6): rh.append(C(PAIR,E,55))
    for i in range(6): rh.append(C(PAIR,E,55) if i<4 else C('G4',E,55))
    for _ in range(6): rh.append(C(PAIR,E,55))
    rh.append(C(PAIR,E,60)); rh.append(C(OCT,Q,75)); rh.append(C(OCT,Q,80))
    rh.append(C(OCT,1.0,85))   # 7마디 끝 8분음표 + 붙임줄로 이어진 8마디 첫 8분음표
    rh.append(C(OCT,Q,90)); rh.append(C(OCT,Q,95)); rh.append(C(OCT,E,100))
    # 왼손 저음
    for _ in (1,2): lb.append(C(CH_L,0.5,100)); lb.append(R(2.5))
    lb.append(C('E-3',2,60)); lb.append(C('G3',1,60)); lb.append(C('E-3',2,60)); lb.append(C('B-2',1,60))
    lb.append(C('E-3',1,60)); lb.append(C('G3',1,60)); lb.append(C('B-3',1,60)); lb.append(C('E-3',2,60)); lb.append(C('D3',1,60))
    lb.append(C('C#3',6.0,75))  # 7~8마디 붙임줄
    # 왼손 반복음 (7마디 8분쉼표 후)
    lr.append(R(18.0)); lr.append(R(E))
    for i in range(5): lr.append(C('B-3',E,60+i*5))
    for i in range(6): lr.append(C('B-3',E,75+i*5))
    for p in (rh,lb,lr): s.insert(0,p)
    return s
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    xml_score().write('musicxml',fp=f'{out}/eroica_I_piano_bars1-8.musicxml')
    midi_score().write('midi',fp=f'{out}/eroica_I_piano_bars1-8.mid'); print('ok')
