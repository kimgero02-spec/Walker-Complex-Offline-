import itertools, random
def rank2(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def kernel(rows,n):
    return [x for x in range(1<<n) if all(bin(x&r).count('1')%2==0 for r in rows)]
def test(nv,E,p,trials=2000):
    nH=max(p)+1
    for _ in range(trials):
        co=[(random.randint(0,1),random.randint(0,1)) for _ in E]
        rows=[(c[0]<<u)^(c[1]<<v) for (u,v),c in zip(E,co)]
        h0=nv-rank2(rows); h1=len(E)-rank2(rows)
        secs=[]; h1f=0
        for w in range(nH):
            vs=[i for i in range(nv) if p[i]==w]; inner=[r for (u,v),r in zip(E,rows) if p[u]==w==p[v]]
            h1f+=len(inner)-rank2(inner)
            mask=sum(1<<i for i in vs)
            secs.append([x for x in kernel(inner,nv) if x&~mask==0])
        outer=[r for (u,v),r in zip(E,rows) if p[u]!=p[v]]
        cnt=0; img=set()
        for combo in itertools.product(*secs):
            x=0
            for s in combo: x^=s
            val=tuple(bin(x&r).count('1')%2 for r in outer)
            img.add(val); cnt+= not any(val)
        h1H=len(outer)-(len(img).bit_length()-1)
        assert cnt==2**h0 and h1==h1H+h1f,(co,h0,h1,h1H,h1f)
    return True
print('fold P3->K2',test(3,[(0,1),(1,2)],[0,1,0]))
print('cycle+tail collapsed',test(5,[(0,1),(1,2),(2,0),(2,3),(3,4),(0,4)],[0,0,0,1,1]))
