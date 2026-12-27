# forest: distribution of pi_0 vs GDP-type formula (Gamma = Z/l)
import itertools
from collections import Counter
def pi0(n,E,r,F):
    N=(n+len(E))*(r+1); par=list(range(N))
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    for i,(u,v) in enumerate(E):
        for side,x in ((0,u),(1,v)):
            g=F[2*i+side]
            for s in range(r+1):
                t=r if (s==r or g<0) else (g+s)%r
                par[find(x*(r+1)+s)]=find((n+i)*(r+1)+t)
    return len({find(x) for x in range(N)})
def comps(U,E):
    return len(U)-sum(u in U and v in U for u,v in E)
def test(n,E,r,t):
    m=len(E)
    lhs=sum(t**((pi0(n,E,r,F)-1)//r) for F in itertools.product(range(-1,r),repeat=2*m))
    rhs=0
    for k in range(n+1):
        for U in itertools.combinations(range(n),k):
            e=sum(u in U and v in U for u,v in E); d=sum((u in U)!=(v in U) for u,v in E)
            rhs+=(t-1)**comps(U,E)*r**(2*e+d)*(r*r+2*r+t)**(m-e-d)
    return lhs,rhs,lhs==rhs
for n,E in [(3,[(0,1),(1,2)]),(4,[(0,1),(0,2),(0,3)]),(4,[(0,1),(1,2),(2,3)])]:
    for r in (1,2,3):
        print(n,E,r,test(n,E,r,5))
