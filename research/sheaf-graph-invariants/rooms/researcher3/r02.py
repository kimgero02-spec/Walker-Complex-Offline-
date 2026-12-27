# R02: Gamma_+ sheaves, pi_0 of total graph. brute force vs formula; small examples only
import itertools
from fractions import Fraction
from collections import Counter

def brute(n,E,ell,k,w):
    G=list(itertools.product(range(ell),repeat=k)); r=len(G)
    add=[[G.index(tuple((a+b)%ell for a,b in zip(x,y))) for y in G] for x in G]
    tot=0
    for F in itertools.product(range(-1,r),repeat=2*len(E)):  # -1 = collapse to basepoint
        N=(n+len(E))*(r+1); par=list(range(N))
        def find(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        z=0
        for i,(u,v) in enumerate(E):
            if F[2*i]<0 and F[2*i+1]<0: z+=1
            for side,x in ((0,u),(1,v)):
                g=F[2*i+side]
                for s in range(r+1):  # s=r is basepoint
                    t=r if (s==r or g<0) else add[g][s]
                    par[find(x*(r+1)+s)]=find((n+i)*(r+1)+t)
        tot+=w**z*len({find(x) for x in range(N)})
    return tot

def ncomp(vs,E):
    par={v:v for v in vs}
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    for u,v in E:
        if u in par and v in par: par[find(u)]=find(v)
    return len({find(v) for v in vs})

def C(n,E):
    c=Counter()
    for k in range(1,n+1):
        for U in itertools.combinations(range(n),k):
            if ncomp(U,E)==1:
                S=set(U); e=sum(u in S and v in S for u,v in E); d=sum((u in S)!=(v in S) for u,v in E)
                c[(k,e,d)]+=1
    return c

def formula(n,E,ell,k,w):
    r=ell**k; m=len(E); Y=r*r+2*r+w
    tot=ncomp(range(n),E)*Y**m + m*r*w*Y**(m-1)
    for (size,e,d),cnt in C(n,E).items():
        b=e-size+1
        tot+=cnt*r**(2*e+d)*Y**(m-e-d)*(1+Fraction(r-1,ell**b))
    return tot

tests={'P3':(3,[(0,1),(1,2)]),'K3':(3,[(0,1),(1,2),(0,2)]),'paw':(4,[(0,1),(1,2),(0,2),(2,3)]),'C4':(4,[(0,1),(1,2),(2,3),(0,3)]),'2K2':(4,[(0,1),(2,3)])}
for nm,(n,E) in tests.items():
    for ell,k,w in [(2,1,1),(2,1,5),(3,1,1),(2,2,7)]:
        if (ell**k+1)**(2*len(E))>70000: continue
        a,b=brute(n,E,ell,k,w),formula(n,E,ell,k,w)
        print(nm,ell,k,w,a,b,a==b)

def parse(s): return [(int(a),int(b)) for a,b in s.split()]
A=parse("01 05 12 16 23 26 34 45"); B=parse("03 04 12 13 14 25 26 56")
CA,CB=C(7,A),C(7,B)
beta=lambda c:{b:sum(v for (s,e,d),v in c.items() if e-s+1==b) for b in range(3)}
print('beta counts A',beta(CA),'B',beta(CB))
for ell,k in [(2,1),(3,1),(2,2)]:
    print(ell,k,formula(7,A,ell,k,1),formula(7,B,ell,k,1))
for name,c in (('A',CA),('B',CB)):
    print(name,sorted((key,v) for key,v in c.items() if key[1]-key[0]+1>=1 and key[0]<=4))
