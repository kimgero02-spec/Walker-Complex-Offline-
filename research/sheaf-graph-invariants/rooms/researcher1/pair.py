import networkx as nx, sympy as sp
from core import *
A=nx.Graph([(0,1),(0,5),(1,2),(1,6),(2,3),(2,6),(3,4),(4,5)])
B=nx.Graph([(0,3),(0,4),(1,2),(1,3),(1,4),(2,5),(2,6),(5,6)])
print(F(A)==F(B), F(A))
res={}
for nm,G in (('A',A),('B',B)):
    N=Npolys(G); res[nm]=N
    c4=sum(1 for c in nx.simple_cycles(G.to_directed(),length_bound=4) if len(c)==4)//2
    L=sp.Matrix([[G.degree(u) if u==v else -int(G.has_edge(u,v)) for v in range(7)] for u in range(7)])
    print(nm,'cycles',[sorted(c) for c in nx.cycle_basis(G)],'allcyc',sorted(len(c) for c in nx.simple_cycles(G)),'tau',L[1:,1:].det())
for j in range(8):
    d=sp.factor(res['A'][j]-res['B'][j]); 
    if d!=0: print('N_%d(A)-N_%d(B)='%(j,j),d)
