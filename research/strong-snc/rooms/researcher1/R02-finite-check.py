import itertools
P=list(itertools.combinations(range(5),2)); bad=[];cnt=0
for st in itertools.product((0,1,2),repeat=10):   # 2 = 비인접
    O=[set() for _ in range(5)]
    for (i,j),s in zip(P,st):
        if s==0:O[i].add(j)
        elif s==1:O[j].add(i)
    for star in [None,0,1,2,3,4]:
        need=[2-(i==star) for i in range(5)]
        # e(U->Q)>=sum(6-d_U-a) <=20
        if any(len(O[i])<need[i] for i in range(5)): continue
        if sum(6-len(O[i])-(i==star) for i in range(5))>20: continue
        cnt+=1
        ok=False
        for u in range(5):
            if u==star or len(O[u])!=2: continue
            a,b=O[u]; R=set(range(5))-{u,a,b}
            if any(x!=y for x in O[a]&R for y in O[b]&R): ok=True
        if not ok: bad.append((star,[sorted(o) for o in O]))
print(cnt,len(bad),bad[:5])
