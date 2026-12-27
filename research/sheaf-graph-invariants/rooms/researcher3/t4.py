import networkx as nx, itertools, numpy as np
def poly(G,q):
    n=len(G);c=[0]*(n+1)
    for s in range(n+1):
        for S in itertools.combinations(G,s): c[s]+=q**G.subgraph(S).number_of_edges()
    return c
def Z(G,q): return sum(c*(q-1)**(len(G)-s) for s,c in enumerate(poly(G,q)))
gs={'K33':nx.complete_bipartite_graph(3,3),'prism':nx.circular_ladder_graph(3),'cube':nx.hypercube_graph(3),'petersen':nx.petersen_graph()}
for nm,G in gs.items():
    d=3
    for q in (2,3,5):
        r=np.roots(poly(G,q)[::-1]); m=np.abs(r)*q**(d/2)
        print(nm,q,'|z|q^{d/2} in',m.min().round(5),m.max().round(5),
              'clique ok',Z(G,q)**(1/len(G))<=Z(nx.complete_graph(4),q)**0.25+1e-9,
              'FKG ok',Z(G,q)*q**G.number_of_edges()>= q**len(G)*(q**G.number_of_edges()) * (1+(q-1)/q**2)**G.number_of_edges()-1e-6)
# h0 distribution: real-rootedness of generating function (decisive small cases)
exec(open('rooms/researcher3/t1.py').read().split('graphs=')[0])
for nm,G in [('P4',nx.path_graph(4)),('C4',nx.cycle_graph(4)),('K4',nx.complete_graph(4)),('K13',nx.star_graph(3)),('K33',nx.complete_bipartite_graph(3,3))]:
    for q in (2,5):
        c=sp.Poly(sp.expand(H(G,q,t_)),t_).all_coeffs();r=np.roots([float(v) for v in c])
        a=[int(v) for v in c[::-1]];
        lc=all(a[i]**2>=a[i-1]*a[i+1] for i in range(1,len(a)-1))
        print('t',nm,q,'maxim',np.abs(r.imag).max().round(4),'logconcave',lc,a)
