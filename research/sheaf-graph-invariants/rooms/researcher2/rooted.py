from tree import *
P1=params(1); P2=params(2); P3=params(3); P4=params(4)
def code(A,r,p=None): return "("+"".join(sorted(code(A,c,r) for c in A[r] if c!=p))+")"
found={1:None,2:None,3:None}
for n in range(3,19):
    cnt={1:0,2:0,3:0}
    for T in nx.nonisomorphic_trees(n):
        A={i:list(T[i]) for i in T}
        s={}
        for v in A: s.setdefault(tuple(pinned(A,v,P1[0])),[]).append(v)
        for vs in s.values():
            orb={}
            for v in vs: orb.setdefault(code(A,v),v)
            if len(orb)<2: continue
            reps=list(orb.values())
            for u,v in itertools.combinations(reps,2):
                cnt[1]+=1; ok=1
                for d,P in ((2,P2),(3,P3)):
                    if pinned(A,u,P[0])==pinned(A,v,P[0]): cnt[d]+=1; ok=d
                    else: break
                for d in range(1,ok+1):
                    if not found[d]:
                        found[d]=(n,[(a,b) for a in A for b in A[a] if a<b],u,v); print("FOUND d",d,found[d],flush=True)
    print(n,cnt,flush=True)
