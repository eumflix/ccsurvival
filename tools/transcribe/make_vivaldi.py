import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from score_data import VIVALDI
from music21 import stream,note,key,meter,tempo,instrument,expressions,metadata
def build(d,expand_trill):
    s=stream.Score(); s.insert(0,metadata.Metadata()); s.metadata.title=d['title']; s.metadata.composer='Antonio Vivaldi'
    p=stream.Part(); p.insert(0,instrument.Violin())
    bars=d['bars']; num=1 if d['pickup'] is None else 0
    for i,b in enumerate(bars):
        m=stream.Measure(number=(i if d['pickup'] else i+1))
        if i==0:
            m.insert(0,key.KeySignature(d['key'])); m.insert(0,meter.TimeSignature(d['ts'])); m.insert(0,tempo.MetronomeMark(number=d['bpm']))
        for ev in b:
            pn,ql=ev[0],ev[1]
            if pn=='r': m.append(note.Rest(quarterLength=ql)); continue
            n=note.Note(pn.replace('#','#')); n.quarterLength=ql
            if len(ev)>2 and ev[2]=='tr':
                if expand_trill:
                    up=note.Note(pn); up.pitch.transpose(2 if pn[0]!='G' else 1,inPlace=True)  # 윗이웃음(장2도/단2도는 조표 기준 근사)
                    k=int(ql/0.125); 
                    for j in range(k):
                        x=note.Note(n.pitch.nameWithOctave) if j%2==0 else note.Note(up.pitch.nameWithOctave)
                        x.quarterLength=0.125; m.append(x)
                    continue
                n.expressions.append(expressions.Trill())
            m.append(n)
        p.append(m)
    s.append(p); return s
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    for k,d in VIVALDI.items():
        build(d,False).write('musicxml',fp=f'{out}/vivaldi_spring_{k}.musicxml')
        build(d,True).write('midi',fp=f'{out}/vivaldi_spring_{k}.mid')
        print('ok',k)
