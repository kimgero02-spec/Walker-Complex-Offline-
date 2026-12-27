# 모든 sink-free 바탕(k<=6): n>=0 연속, 증거 이진. 점 v 별 min out_v (정수 blow-up δ+ 의 하한), def>=1
import numpy as np, sys
from scipy.optimize import milp, LinearConstraint, Bounds
B=100
def rows(out,k):
    R=[]
    for i in range(k):
        L=[]
        o=[j for j in range(k) if out[i]>>j&1]
        for m in range(1,1<<len(o)):
            r=np.zeros(k);U=0
            for b,j in enumerate(o):
                if m>>b&1: r[j]+=1;U|=out[j]
            U&=~out[i]
            for l in range(k):
                if U>>l&1:r[l]-=1
            if r.max()>0: L.append(r)
        K=[]
        for r in sorted(L,key=lambda r:-r.sum()):
            if not any((s>=r).all() for s in K): K.append(r)
        if not K: return None
        R.append(K)
    return R
def solve(k,R,v,out,ub=None):
    ny=sum(map(len,R));N=k+ny;A=[];lo=[];y=k
    for i,K in enumerate(R):
        sel=np.zeros(N)
        for r in K:
            M=B*(-r[r<0].sum())+1
            row=np.zeros(N);row[:k]=r;row[y]=-M;A.append(row);lo.append(1-M);sel[y]=1;y+=1
        A.append(sel);lo.append(1)
    c=np.zeros(N)
    if v is not None:
        for j in range(k):
            if out[v]>>j&1:c[j]=1
    res=milp(c,constraints=LinearConstraint(np.array(A),lo,np.inf),integrality=np.r_[np.zeros(k),np.ones(ny)],bounds=Bounds(0,[B]*k+[1]*ny),options={'time_limit':20})
    return res
k=int(sys.argv[1]);part,npart=int(sys.argv[2]),int(sys.argv[3])
best=1e9;feas=0;odd=0;tot=0
for idx,line in enumerate(open(sys.argv[4])):
    if idx%npart!=part:continue
    out=list(map(int,line.split()));R=rows(out,k)
    if R is None:continue
    r=solve(k,R,None,out)
    if r.status==2:continue
    if r.status!=0:odd+=1;continue
    feas+=1
    for v in range(k):
        s=solve(k,R,v,out)
        if s.status!=0:odd+=1;continue
        if s.fun<best-1e-6:
            best=s.fun;print("best",round(best,4),"v",v,"out",out,"n",np.round(s.x[:k],3).tolist(),flush=True)
print("done k",k,"part",part,"feasible",feas,"odd",odd,"best",best)
