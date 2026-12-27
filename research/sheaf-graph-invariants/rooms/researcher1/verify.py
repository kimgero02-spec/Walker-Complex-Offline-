import networkx as nx, itertools, sympy as sp
from fractions import Fraction
from collections import defaultdict
q,s,a,b,c=sp.symbols('q s a b c')
A=[(0,7),(1,0),(1,2),(1,5),(1,6),(2,3),(2,4),(7,8),(7,10),(8,9)]
B=[(0,5),(0,10),(1,0),(1,2),(2,3),(2,4),(5,6),(5,8),(5,9),(6,7)]
def tree(E): T=nx.Graph(E); assert nx.is_tree(T); return T
A,B=tree(A),tree(B)
print('iso',nx.is_isomorphic(A,B),sorted(d for _,d in A.degree()),sorted(d for _,d in B.degree()))
def run(T,states,mult,vweight,edge):
    def down(u,p):
        vec={x:mult[x]*vweight(x,T.degree(u)) for x in states}
        for v in T[u]:
            if v!=p:
                ch=down(v,u)
                vec={x:vec[x]*sum(edge(x,y)*ch[y] for y in states) for x in states}
        return vec
    return sp.expand(sum(down(0,None).values()))
# exact GDP and h0 generating polynomial (s=t-1) for d=1
def GDP(T): return run(T,[0,1],{0:1,1:1},lambda x,d:a**x,lambda x,y:b if x and y else (c if x!=y else 1))
def P(T):
    w=s+(q-1)**2
    return run(T,[0,1],{0:1,1:1},lambda x,d: q**d if x==0 else s, lambda x,y: w/s if x and y else 1)
print('GDP equal',sp.expand(GDP(A)-GDP(B))==0)
print('P equal',sp.cancel(P(A)-P(B))==0)
# k-th moment with vertex dim d, edge dim e over F_2: state = row space in F_2^k
def moment(T,d,e,k,p=2):
    def span(vs):
        S={tuple([0]*k)}
        for v in vs:
            S={tuple((x+l*y)%p for x,y in zip(w,v)) for w in S for l in range(p)}
        return frozenset(S)
    mult=defaultdict(int)
    for M in itertools.product(itertools.product(range(p),repeat=k),repeat=d): mult[span(M)]+=1
    states=list(mult)
    dim=lambda S: round(sp.log(len(S),p))
    dm={(x,y):dim(span(list(x)+list(y))) for x in states for y in states}
    m=T.number_of_edges()
    return run(T,states,mult,lambda x,dg:1,lambda x,y: p**(2*d*e-e*dm[x,y]))
for d,e,k in [(1,1,1),(1,1,2),(1,1,3),(2,1,1),(2,1,2),(2,2,2)]:
    u,v=moment(A,d,e,k),moment(B,d,e,k)
    print('d,e,k',d,e,k,'equal',u==v,'' if u==v else (u,v))
