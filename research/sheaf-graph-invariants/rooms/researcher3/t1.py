import itertools, networkx as nx, sympy as sp
q_,t_=sp.symbols('q t')
def rank(rows,p):
    rows=[r[:] for r in rows];rk=0
    if not rows: return 0
    for c in range(len(rows[0])):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk];inv=pow(rows[rk][c],p-2,p)
        for i in range(rk+1,len(rows)):
            f=rows[i][c]*inv%p
            rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[rk])]
        rk+=1
    return rk
def brute(G,p):
    V=list(G);E=list(G.edges);idx={v:i for i,v in enumerate(V)};out={}
    for ab in itertools.product(range(p),repeat=2*len(E)):
        M=[]
        for j,(u,v) in enumerate(E):
            r=[0]*len(V);r[idx[u]]+=ab[2*j];r[idx[v]]-=ab[2*j+1];M.append(r)
        h=len(V)-rank(M,p);out[h]=out.get(h,0)+1
    return out
def H(G,q,t):
    tot=0;V=list(G)
    for s in range(len(V)+1):
        for S in itertools.combinations(V,s):
            T=G.subgraph(set(V)-set(S));E=list(T.edges);w=q**sum(G.degree(v) for v in S)
            for a in range(len(E)+1):
                for A in itertools.combinations(E,a):
                    F=nx.Graph();F.add_nodes_from(T);F.add_edges_from(A)
                    c=nx.number_connected_components(F) if len(F) else 0
                    tot+=w*(q-1)**(a+len(F)-c)*(t-1)**c
    return tot
graphs={'K2':nx.complete_graph(2),'P4':nx.path_graph(4),'K13':nx.star_graph(3),'C3':nx.cycle_graph(3),
 'C4':nx.cycle_graph(4),'paw':nx.Graph([(0,1),(1,2),(2,0),(2,3)]),'K4-e':nx.Graph([(0,1),(1,2),(2,0),(2,3),(1,3)]),'P2+K1':nx.Graph([(0,1)])}
graphs['P2+K1'].add_node(2)
for name,G in graphs.items():
    P=sp.Poly(sp.expand(H(G,q_,t_)),t_)
    for p in (2,3):
        f={j[0]:int(c.subs(q_,p)) for j,c in zip(P.monoms(),P.coeffs())}
        f={k:v for k,v in f.items() if v}
        b=brute(G,p); print(name,p,f==b,b)
# cycle transfer matrix
for n in (3,4,5):
    q,t=q_,t_;N=(t-1)/(q-1)
    tr=q**2+(q-1)*(q+N-1);det=q**2*(q-1)**2
    s=[2,tr]
    for i in range(2,n+1): s.append(sp.expand(tr*s[-1]-det*s[-2]))
    print('cycle',n,sp.simplify(s[n]+(N-1)*(q-1)**(2*n)-H(nx.cycle_graph(n),q,t)))
# dual identity k=1
for name,G in graphs.items():
    q=q_;E=list(G.edges)
    D=sum((q-1)**a*q**(-len({x for e in A for x in e})) for a in range(len(E)+1) for A in itertools.combinations(E,a))*q**(2*len(E))*q**(len(G)-len(E))
    print('dual',name,sp.simplify(D-H(G,q,q)))
