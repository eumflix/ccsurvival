import pymupdf as fitz, sys, json
NOTE={'œ':'q','˙':'h','w':'w'}
ACC={'b':-1,'#':1,'n':0}
def staves(p):
    ys=set()
    for dr in p.get_drawings():
        for it in dr['items']:
            if it[0]=='l' and abs(it[1].y-it[2].y)<0.1 and abs(it[1].x-it[2].x)>100: ys.add(round(it[1].y,1))
    ys=sorted(ys); out=[]; cur=[]
    for y in ys:
        if cur and y-cur[-1]>6: out.append(cur); cur=[]
        cur.append(y)
    out.append(cur)
    return [s for s in out if len(s)==5]
def glyphs(p):
    g=[]
    for b in p.get_text('rawdict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['font']=='Maestro':
                    for ch in s['chars']: g.append((ch['c'],ch['origin'][0],ch['origin'][1]))
    return g
if __name__=='__main__':
    d=fitz.open(sys.argv[1]); p=d[int(sys.argv[2])]; S=staves(p); G=glyphs(p)
    print([ (s[0],s[-1]) for s in S])
    for c,x,y in sorted(G,key=lambda t:(t[1])):
        if c in NOTE or c in ACC:
            # nearest staff
            best=min(S,key=lambda s:abs((s[0]+s[-1])/2-y)); sp=(best[-1]-best[0])/4
            step=(best[-1]-y)/(sp/2)
            print(c,round(x),round(y,1),'staff',round(best[0]),'step',round(step,1))
