from tree import *
P1=params(1); P2=params(2); P3=params(3)
for n in range(6,19):
    cl={}
    for T in nx.nonisomorphic_trees(n):
        A={i:list(T[i]) for i in T}
        cl.setdefault(Z(A,*P1),[]).append(A)
    col=[c for c in cl.values() if len(c)>1]
    n2=n3=0; ex=None
    for c in col:
        s={}
        for A in c: s.setdefault(Z(A,*P2),[]).append(A)
        for c2 in s.values():
            if len(c2)>1:
                n2+=1; s3={}
                for A in c2: s3.setdefault(Z(A,*P3),[]).append(A)
                for c3 in s3.values():
                    if len(c3)>1: n3+=1; ex=c3
    print(n,"d1 classes",len(col),"d2",n2,"d3",n3,flush=True)
    if col:
        a,b=col[0][:2]
        print("  d1 pair",[(u,v) for u in a for v in a[u] if u<v],[(u,v) for u in b for v in b[u] if u<v])
    if ex: print("  d3 ex",ex[:2])
