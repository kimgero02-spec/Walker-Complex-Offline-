import networkx as nx, random
from collections import defaultdict
def dp(T,order,par,wout,win_root,win_child,deg_fn):
    pass
def run(T,outw,newc,inedge,bd):
    order=list(nx.bfs_edges(T,0)); ch=defaultdict(list)
    for u,v in order: ch[u].append(v)
    nodes=[0]+[v for _,v in order]; O={};I={}
    for u in reversed(nodes):
        o=outw(T.degree(u)); i=1
        for v in ch[u]:
            o*=O[v]+I[v]*newc*bd
            i*=O[v]*bd+I[v]*inedge
        O[u]=o;I[u]=i
    return O[0]+I[0]*newc
def Pv(T,q,t):
    s=t-1; return run(T,lambda d:q**d,s,s+(q-1)**2,1)
def GDP(T,a,b,c): return run(T,lambda d:1,a,a*b,c)
def Fv(T,x,y): return run(T,lambda d:x,1,y,1)
for n in range(2,19):
    D=defaultdict(list); G=defaultdict(list); Fd=defaultdict(list)
    for T in nx.nonisomorphic_trees(n):
        p=(Pv(T,1009,100003),Pv(T,17,-31))
        D[p].append(T); G[(GDP(T,1000003,999983,7919),GDP(T,31,57,89))].append(T)
        Fd[(Fv(T,1000003,999983),Fv(T,31,57))].append(T)
    c=lambda X:sum(len(v)-1 for v in X.values())
    print(n,'trees',sum(map(len,D.values())),'Fcoll',c(Fd),'Pcoll',c(D),'GDPcoll',c(G),flush=True)
    for name,X in (('F',Fd),('P',D),('GDP',G)):
        g=[v for v in X.values() if len(v)>1]
        if g and n<=19 and (name!='F' or n<=10):
            for T in g[0][:2]: print('  ',name,sorted(T.edges()))
    if c(G) or c(D): break
