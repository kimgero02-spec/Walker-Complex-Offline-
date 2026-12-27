import networkx as nx, random, itertools, time
from tree import P, pinned
def code(A,r,p=None): return "("+"".join(sorted(code(A,c,r) for c in A[r] if c!=p))+")"
random.seed(5); R=lambda:random.randrange(2,P)
# 일반 2-상태 모형: GDP 수준 (d=1 의 모든 k,e 를 포함)
a,b,c,w=R(),R(),R(),R(); K=[[a,b*w%P],[b,c*w%P]]
t0=time.time()
for n in range(3,21):
    cnt=0
    for T in nx.nonisomorphic_trees(n):
        A={i:list(T[i]) for i in T}; s={}
        for v in A: s.setdefault(tuple(pinned(A,v,K)),[]).append(v)
        for vs in s.values():
            orb={}
            for v in vs: orb.setdefault(code(A,v),v)
            if len(orb)>1:
                cnt+=1
                if cnt==1: print("GADGET",n,[(x,y) for x in A for y in A[x] if x<y],list(orb.values()),flush=True)
    print(n,cnt,flush=True)
    if cnt or time.time()-t0>400: break
