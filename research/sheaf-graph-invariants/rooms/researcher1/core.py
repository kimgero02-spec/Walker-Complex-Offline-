import itertools, networkx as nx, sympy as sp
q,t,x,y=sp.symbols('q t x y')
def rank_modp(M,p):
    M=[r[:] for r in M]; rk=0; n=len(M[0]) if M else 0
    for c in range(n):
        piv=next((i for i in range(rk,len(M)) if M[i][c]%p),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; inv=pow(M[rk][c],p-2,p)
        for i in range(rk+1,len(M)):
            f=M[i][c]*inv%p
            if f: M[i]=[(a-f*b)%p for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
def brute(G,p):
    V=list(G); E=list(G.edges()); n=len(V); ix={v:i for i,v in enumerate(V)}
    D=[0]*(n+1)
    for c in itertools.product(range(p),repeat=2*len(E)):
        M=[]
        for k,(u,v) in enumerate(E):
            r=[0]*n; r[ix[u]]=c[2*k]; r[ix[v]]=-c[2*k+1]%p; M.append(r)
        D[n-rank_modp(M,p)]+=1
    return D
def subsets(V):
    for k in range(len(V)+1): yield from itertools.combinations(V,k)
def Pdict(G):
    """{(c, qexp, rexp): count}; P = sum q^qexp (q-1)^rexp (t-1)^c"""
    from collections import Counter
    m=G.number_of_edges(); C=Counter(); V=list(G)
    for U in subsets(V):
        H=G.subgraph(U); E=list(H.edges())
        W=set(V)-set(U); qe=m+G.subgraph(W).number_of_edges()-len(E)
        for A in subsets(E):
            par={u:u for u in U}
            def f(a):
                while par[a]!=a: par[a]=par[par[a]]; a=par[a]
                return a
            c=len(U)
            for a,b in A:
                a,b=f(a),f(b)
                if a!=b: par[a]=b; c-=1
            C[(c,qe,len(U)+len(A)-c)]+=1
    return C
def Ppoly(G):
    return sp.expand(sum(k*q**a*(q-1)**b*(t-1)**c for (c,a,b),k in Pdict(G).items()))
def Npolys(G):
    P=sp.Poly(Ppoly(G),t)
    return [sp.factor(P.coeff_monomial(t**j)) for j in range(len(G)+1)]
def F(G):
    V=list(G); n=len(V)
    return sp.expand(sum(x**(n-len(S))*y**G.subgraph(S).number_of_edges() for S in subsets(V)))
