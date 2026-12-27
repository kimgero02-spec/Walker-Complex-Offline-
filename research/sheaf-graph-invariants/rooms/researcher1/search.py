import networkx as nx, sympy as sp, itertools
from collections import defaultdict
def data(G):
    n=G.number_of_nodes(); ix={v:i for i,v in enumerate(G)}
    E=[(1<<ix[u])|(1<<ix[v]) for u,v in G.edges()]
    e=[sum(1 for f in E if f&S==f) for S in range(1<<n)]
    return n,len(E),e
def Pval(n,m,e,q,t):
    r=q-1; C=[0]*(1<<n); R=[0]*(1<<n); R[0]=1
    for S in range(1,1<<n):
        low=S&-S; rest=S^low
        s=(1+r)**e[S]; T=rest
        subs=[]
        while True:
            A=T|low; subs.append(A)
            if T==0: break
            T=(T-1)&rest
        for A in subs:
            if A!=S: s-=C[A]*(1+r)**e[S^A]
        C[S]=s
        R[S]=sum((t-1)*r**(bin(A).count('1')-1)*C[A]*R[S^A] for A in subs)
    full=(1<<n)-1
    return sum(q**(m+e[full^U]-e[U])*R[U] for U in range(1<<n))
def Fc(n,m,e):
    d=defaultdict(int)
    for S in range(1<<n): d[(n-bin(S).count('1'),e[S])]+=1
    return tuple(sorted(d.items()))
def F1(F,q): return sum(c*(q-1)**a*q**b for (a,b),c in F)
L=[G for G in nx.graph_atlas_g() if G.number_of_nodes()>=1]
rec=[]
for G in L:
    n,m,e=data(G); F=Fc(n,m,e)
    rec.append(dict(G=G,n=n,m=m,F=F,F1=(n,m,F1(F,1009)),P=(n,m,Pval(n,m,e,101,7919),Pval(n,m,e,13,-5))))
def show(G): return (G.number_of_nodes(),G.number_of_edges(),sorted(G.edges()),'deg',sorted(d for _,d in G.degree()))
def collide(key,diff,name,k=3):
    D=defaultdict(list)
    for r in rec: D[r[key]].append(r)
    pairs=[]
    for g in D.values():
        for a,b in itertools.combinations(g,2):
            if diff(a,b): pairs.append((a,b))
    pairs.sort(key=lambda p:(p[0]['n'],p[0]['m']))
    print('=== same',key,'differ',name,':',len(pairs))
    for a,b in pairs[:k]: print('  A',show(a['G']),'\n  B',show(b['G']))
def inv(G):
    c4=sum(1 for c in nx.simple_cycles(G.to_directed(),length_bound=4) if len(c)==4)//2
    L=[[G.degree(u) if u==v else -int(G.has_edge(u,v)) for v in G] for u in G]
    tau=sp.Matrix([r[1:] for r in L[1:]]).det() if len(G)>1 else 1
    return dict(comp=nx.number_connected_components(G),bip=nx.is_bipartite(G),c4=c4,tau=tau)
collide('F1',lambda a,b:a['F']!=b['F'],'F')
collide('F',lambda a,b:True,'graph(any)')
for k in ['comp','bip','c4','tau']:
    collide('F',lambda a,b:inv(a['G'])[k]!=inv(b['G'])[k],k,1)
collide('F',lambda a,b:a['P']!=b['P'],'P',2)
collide('P',lambda a,b:True,'graph(any)')
collide('P',lambda a,b:a['F']!=b['F'],'F')
