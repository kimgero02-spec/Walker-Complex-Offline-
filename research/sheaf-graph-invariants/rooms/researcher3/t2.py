import networkx as nx, time, itertools
P=(1<<61)-1
pts=[(1000003,998877665),(7777777,123456789),(31415926,27182818)]
def treeH(G,q,N):
    root=next(iter(G));order=[root];par={root:None}
    for v in order:
        for u in G[v]:
            if u!=par[v]: par[u]=v;order.append(u)
    Z={v:[1,q-1] for v in G}
    a,b,c,d=q*q%P,q*N*1%P,q,(q+N-1)%P
    for v in reversed(order[1:]):
        z0,z1=Z[v];p=par[v]
        Z[p][0]=Z[p][0]*(a*z0+b*z1)%P; Z[p][1]=Z[p][1]*(c*z0+d*z1)%P
    return (Z[root][0]+N*Z[root][1])%P
def k1(G): return tuple(treeH(G,q,1) for q,_ in pts)
def full(G): return tuple(treeH(G,q,N) for q,N in pts)
# check recursion against formula
exec(open('rooms/researcher3/t1.py').read().split('graphs=')[0])
for G in (nx.path_graph(5),nx.star_graph(4)):
    q,N=5,7; t=N*(q-1)+1
    print('check',(H(G,q,t)-treeH(G,q,N))%P)
for n in range(4,19):
    D1={};D={};
    for T in nx.nonisomorphic_trees(n):
        D1.setdefault(k1(T),[]).append(T);D.setdefault(full(T),[]).append(T)
    c1=[v for v in D1.values() if len(v)>1];c=[v for v in D.values() if len(v)>1]
    print(n,'trees',sum(map(len,D.values())),'k=1 collision classes',len(c1),'full collisions',len(c),flush=True)
    if c1 and n<=12: print(' k1 ex',[sorted(x.edges) for x in c1[0]])
    if c:
        print(' full ex',[sorted(x.edges) for x in c[0]]);break
