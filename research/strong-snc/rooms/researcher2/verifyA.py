# 검증 A: Hall 조건 직접 탐색(S 를 작은 크기 제한 없이 DP 비트마스크), 내부는 임의 방향(무작위 3회 포함)
import random
Q={0:[1,4,5],1:[3,4,5],2:[0,1,3],3:[0,4],4:[2,5],5:[2,3]}
n=(7,3,11,3,9,3)
V=[(i,a) for i in range(6) for a in range(n[i])]; idx={v:k for k,v in enumerate(V)}
def build(inner,seed):
    r=random.Random(seed); G=[set() for _ in V]
    for (i,a) in V:
        for j in Q[i]:
            G[idx[i,a]]|={idx[j,b] for b in range(n[j])}
    for i in range(6):
        for a in range(n[i]):
            for b in range(a+1,n[i]):
                c={'indep':2,'trans':0}.get(inner,r.randrange(3))
                if c==0:G[idx[i,a]].add(idx[i,b])
                if c==1:G[idx[i,b]].add(idx[i,a])
    return G
def violated(G,x):
    N=sorted(G[x]); m=[sum(1<<w for w in G[u] if w not in G[x] and w!=x) for u in N]
    U=[0]*(1<<len(N))
    for s in range(1,1<<len(N)):
        low=s&-s; U[s]=U[s^low]|m[low.bit_length()-1]
        if bin(U[s]).count('1')<bin(s).count('1'): return True
    return False
for inner,seed in [('indep',0),('trans',0),('rand',1),('rand',2),('rand',3)]:
    G=build(inner,seed)
    assert all(u not in G[u] and all(u not in G[v] for v in G[u]) for u in range(len(V)))
    print(inner,seed,all(violated(G,x) for x in range(len(V))),"minout",min(map(len,G)),flush=True)
