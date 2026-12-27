import networkx as nx, sympy as sp, itertools, numpy as np
exec(open('rooms/researcher3/t2.py').read().split('for n in range(4,19)')[0].split('# check recursion')[0])
A=nx.Graph([(0,7),(1,0),(1,2),(1,5),(1,6),(2,3),(2,4),(7,8),(7,10),(8,9)])
B=nx.Graph([(0,5),(0,10),(1,0),(1,2),(2,3),(2,4),(5,6),(5,8),(5,9),(6,7)])
print(nx.is_isomorphic(A,B),sorted(d for _,d in A.degree()),sorted(d for _,d in B.degree()))
q,N,x,y=sp.symbols('q N x y')
def symH(G):
    root=0;order=[root];par={root:None}
    for v in order:
        for u in G[v]:
            if u!=par[v]: par[u]=v;order.append(u)
    Z={v:[sp.Integer(1),q-1] for v in G}
    for v in reversed(order[1:]):
        z0,z1=Z[v];p=par[v]
        Z[p][0]=sp.expand(Z[p][0]*(q*q*z0+q*N*z1));Z[p][1]=sp.expand(Z[p][1]*(q*z0+(q+N-1)*z1))
    return sp.expand(Z[root][0]+N*Z[root][1])
print('symbolic full diff',sp.expand(symH(A)-symH(B)))
def ising(G):
    d={}
    for s in range(len(G)+1):
        for S in itertools.combinations(G,s):
            k=(s,G.subgraph(S).number_of_edges());d[k]=d.get(k,0)+1
    return d
print('bivariate Ising equal',ising(A)==ising(B))
# stalk dim d, moment k over F_p (tree DP)
def rank(M,p):
    M=[list(r) for r in M];rk=0
    for c in range(len(M[0])):
        piv=next((i for i in range(rk,len(M)) if M[i][c]%p),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk];inv=pow(M[rk][c],p-2,p)
        for i in range(rk+1,len(M)):
            f=M[i][c]*inv%p;M[i]=[(a-f*b)%p for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
def mom(G,p,d,k):
    st=[tuple(v[i*k:(i+1)*k] for i in range(d)) for v in itertools.product(range(p),repeat=d*k)]
    W=[[p**(d*(2*d-rank(a+b,p))) for b in st] for a in st]
    def msg(v,par):
        z=[1]*len(st)
        for u in G[v]:
            if u!=par:
                c=msg(u,v);z=[z[i]*sum(W[i][j]*c[j] for j in range(len(st))) for i in range(len(st))]
        return z
    return sum(msg(0,None))
for p,d,k in [(2,1,2),(2,2,1),(2,2,2),(2,2,3),(3,2,2),(2,3,2),(2,3,3)]:
    a,b=mom(A,p,d,k),mom(B,p,d,k);print('q,d,k',p,d,k,'equal',a==b,flush=True)
