import pymupdf as fitz, sys, os
from vec import staves
NOTE={0xe0a4:'q',0xe0a3:'h',0xe0a2:'w'}; ACC={0xe260:'b',0xe261:'n',0xe262:'#'}
L=['C','D','E','F','G','A','B']
def name(step,clef):
    base=('E',4) if clef=='t' else ('G',2)
    i=L.index(base[0])+int(round(step)); return L[i%7],base[1]+i//7
d=fitz.open(sys.argv[1]); p=d[int(sys.argv[2])]; S=staves(p)
G=[]
for b in p.get_text('rawdict')['blocks']:
    for l in b.get('lines',[]):
        for s in l['spans']:
            if s['font'] in('Bravura','Leland'):
                for ch in s['chars']: G.append((ord(ch['c']),ch['origin'][0],ch['origin'][1]))
KS=set(os.environ.get('KS','').split(','))-{''}
for si in [int(a) for a in sys.argv[3:]]:
    s=S[si]; clef='t' if si%2==0 else 'b'; sp=(s[-1]-s[0])/4; row=[]
    for c,x,y in sorted(G,key=lambda t:t[1]):
        st=(s[-1]-y)/(sp/2)
        if abs(st-round(st))>.3 or not (-9<st<17): continue
        if c in NOTE:
            n,o=name(st,clef); row.append((round(x),f"{n}{'b' if n in KS else ''}{o}",NOTE[c]))
        elif c in ACC and c!=0:
            n,o=name(st,clef); row.append((round(x),f"ACC{ACC[c]}@{n}{o}",''))
    print('--staff',si,clef,[round(s[0])]); print(row)
