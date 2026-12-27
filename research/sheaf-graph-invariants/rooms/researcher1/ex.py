from core import *
ex={'K2':nx.path_graph(2),'P3':nx.path_graph(3),'P4':nx.path_graph(4),'K13':nx.star_graph(3),'C3':nx.cycle_graph(3),'C4':nx.cycle_graph(4),'K4-e':nx.Graph([(0,1),(1,2),(2,3),(3,0),(0,2)]),'K4':nx.complete_graph(4)}
for nm,G in ex.items():
    N=Npolys(G)
    ok=[]
    for p in (2,3,5):
        if p**(2*G.number_of_edges())<=100000:
            ok.append((p,brute(G,p)==[int(e.subs(q,p)) for e in N]))
    print(nm,ok)
    for j,e in enumerate(N):
        if e!=0: print('   N_%d ='%j,e)
    print('   mom1/q^m =',sp.factor(F(G).subs({x:q-1,y:q})))
    print('   F =',F(G))
