# 바탕 A(k점)+증거 I_i 국소탐색, LP: min out_0 + 1000*sum(slack), s.t. def_i(n) >= 1 - slack_i, n>=0
import numpy as np, random, sys, time
from scipy.optimize import linprog
def lp(A,W):
    k=len(A); C=np.zeros((k,k))
    for i in range(k):
        for j in W[i]:
            C[i,j]+=1
        U=set()
        for j in W[i]: U|={l for l in range(k) if A[j][l]}
        for l in U:
            if not A[i][l]: C[i,l]-=1
    c=np.concatenate([np.array(A[0],float),1000*np.ones(k)])
    Aub=-np.hstack([C,np.eye(k)])
    r=linprog(c,A_ub=Aub,b_ub=-np.ones(k),bounds=(0,None),method='highs-ds',options={'presolve':False})
    return (r.fun, r.x[:k]) if r.status==0 else (1e18,None)
def randW(A,i):
    o=[j for j in range(len(A)) if A[i][j]]
    if not o: return []
    s=[j for j in o if random.random()<.6]
    return s or [random.choice(o)]
def run(k,T,seed):
    random.seed(seed); best=1e18; t0=time.time(); rs=0
    while time.time()-t0<T:
        rs+=1
        A=[[0]*k for _ in range(k)]
        for i in range(k):
            for j in range(i+1,k):
                c=random.choice([0,1,2,1,2])
                if c==1:A[i][j]=1
                if c==2:A[j][i]=1
        W=[randW(A,i) for i in range(k)]; cur,n=lp(A,W); stall=0
        while stall<1500 and time.time()-t0<T:
            B=[r[:] for r in A]; V=[w[:] for w in W]
            for _ in range(random.choice([1,1,1,2,3])):
                if random.random()<.5:
                    i,j=random.sample(range(k),2); c=random.randrange(3)
                    B[i][j]=int(c==1);B[j][i]=int(c==2)
                    for a,b in ((i,j),(j,i)):
                        V[a]=[z for z in V[a] if B[a][z]]
                        if B[a][b] and random.random()<.5 and b not in V[a]: V[a].append(b)
                        if not V[a]: V[a]=randW(B,a)
                else:
                    i=random.randrange(k); V[i]=randW(B,i)
            v,m=lp(B,V)
            if v<=cur+1e-7:
                stall=0 if v<cur-1e-7 else stall+1
                A,W,cur,n=B,V,v,m
                if v<best-1e-6:
                    best=v
                    print(k,"val",round(v,4),"n",np.round(n,3).tolist(),"A",[''.join(map(str,r)) for r in A],"W",W,flush=True)
            else: stall+=1
    print("done",k,best,"restarts",rs)
run(int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]))
