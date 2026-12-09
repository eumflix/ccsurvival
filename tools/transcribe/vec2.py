import pymupdf as fitz, sys
from vec import staves,glyphs,NOTE,ACC
L=['C','D','E','F','G','A','B']
def name(step,clef):
    base=('E',4) if clef=='t' else ('G',2)
    i=L.index(base[0])+int(round(step)); o=base[1]+i//7
    return f"{L[i%7]}{o}"
d=fitz.open(sys.argv[1]); p=d[int(sys.argv[2])]; S=staves(p); G=glyphs(p)
# barlines: vertical lines spanning staff
bars=[]
for dr in p.get_drawings():
    for it in dr['items']:
        if it[0]=='l' and abs(it[1].x-it[2].x)<0.1 and abs(it[1].y-it[2].y)>12: bars.append((round(it[1].x),round(min(it[1].y,it[2].y)),round(max(it[1].y,it[2].y))))
for si in [int(a) for a in sys.argv[3:]]:
    s=S[si]; clef='t' if si%2==0 else 'b'; sp=(s[-1]-s[0])/4
    print('--staff',si,clef,'barlines x:',sorted(set(x for x,a,b in bars if a<s[0]+3 and b>s[-1]-3)))
    row=[]
    for c,x,y in sorted(G,key=lambda t:t[1]):
        st=(s[-1]-y)/(sp/2)
        if c in NOTE and -9<st<17: row.append((round(x),name(st,clef),NOTE[c]))
        if c in ACC and -9<st+0<17 and c in 'b#n' and abs(round(st)-st)<.3: row.append((round(x),'acc'+c+name(st-1 if c=='b' else st,clef),''))
    print(row)
