import networkx as nx, itertools
from networkx.generators.atlas import graph_atlas_g
exec(open('rooms/researcher3/t3.py').read().split('print(nx.is_iso')[0].split('q,N,x,y=')[0])
exec('def rank'+open('rooms/researcher3/t3.py').read().split('def rank')[1].split('for p,d,k in')[0])
# independent edge weight: brute count of (A,B) with AX=BY over F_2, d=k=2
M=[((a,b),(c,d)) for a,b,c,d in itertools.product(range(2),repeat=4)]
mul=lambda A,X: tuple(tuple(sum(A[i][l]*X[l][j] for l in range(2))%2 for j in range(2)) for i in range(2))
img=[[mul(A,X) for A in M] for X in M]
from collections import Counter
C=[Counter(r) for r in img]
W=[[sum(n*C[j][m] for m,n in C[i].items()) for j in range(16)] for i in range(16)]
def mom2(G):
    def msg(v,par):
        z=[1]*16
        for u in G[v]:
            if u!=par:
                c=msg(u,v);z=[z[i]*sum(W[i][j]*c[j] for j in range(16)) for i in range(16)]
        return z
    return sum(msg(0,None))
A=nx.Graph([(0,7),(1,0),(1,2),(1,5),(1,6),(2,3),(2,4),(7,8),(7,10),(8,9)])
B=nx.Graph([(0,5),(0,10),(1,0),(1,2),(2,3),(2,4),(5,6),(5,8),(5,9),(6,7)])
a,b=mom2(A),mom2(B);print('brute-weight d2k2:',a,b,a-b, a==mom(A,2,2,2), b==mom(B,2,2,2))
# general graphs <=7 : H at random points by subset DP
def Hnum(G,q,t):
    V=list(G);n=len(V);idx={v:i for i,v in enumerate(V)};E=[(1<<idx[u])|(1<<idx[v]) for u,v in G.edges]
    e=[sum(1 for x in E if x&U==x) for U in range(1<<n)]
    w=q-1;s=t-1;conn=[0]*(1<<n);al=[1]+[0]*((1<<n)-1);F=[1]+[0]*((1<<n)-1)
    for U in range(1,1<<n):
        low=U&-U;tot=pow(q,e[U],P);R=U^low;S=R;val=0
        while True:
            C=S|low
            if C!=U: tot-=conn[C]*pow(q,e[U^C],P)
            if S==0: break
            S=(S-1)&R
        conn[U]=tot%P
        S=R;f=0
        while True:
            C=S|low
            f+=conn[C]*s*pow(w,bin(C).count('1')-1,P)*F[U^C]
            if S==0: break
            S=(S-1)&R
        F[U]=f%P
    deg=[G.degree(v) for v in V];full=(1<<n)-1
    return sum(pow(q,sum(deg[i] for i in range(n) if not T>>i&1),P)*F[T] for T in range(1<<n))%P
exec(open('rooms/researcher3/t1.py').read().split('graphs=')[0])
for G in (nx.complete_graph(4),nx.cycle_graph(5)): print('dpcheck',(H(G,5,9)-Hnum(G,5,9))%P)
D={}
for G in graph_atlas_g()[1:]:
    D.setdefault((len(G),G.number_of_edges(),Hnum(G,1000003,998877665),Hnum(G,31415926,27182818)),[]).append(G)
c=[v for v in D.values() if len(v)>1]
print('graphs<=7 H-collision classes',len(c))
for v in c[:5]: print(len(v[0]),[sorted(x.edges) for x in v])
def ising(G): return Counter((s,G.subgraph(S).number_of_edges()) for s in range(len(G)+1) for S in itertools.combinations(G,s))
for v in c[:5]: print('ising eq',ising(v[0])==ising(v[1]))
# n=10 tree pair: Z1 equal, H differ: bivariate Ising?
D={}
for T in nx.nonisomorphic_trees(10): D.setdefault(k1(T),[]).append(T)
for v in D.values():
    if len(v)>1: print('n10 ising eq',ising(v[0])==ising(v[1]))
