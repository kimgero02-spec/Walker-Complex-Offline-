# 가중 base 의 min_i def_i/out_i 최대화 (옵션: balanced => in=out). 교대법: witness 고정 LP + 이분탐색
import numpy as np, random, sys, time
from scipy.optimize import linprog
def tables(A):
    k=len(A); out=A
    res=[]
    M=np.array([[(I>>j)&1 for j in range(k)] for I in range(1<<k)],bool)
    for i in range(k):
        o=[j for j in range(k) if A[i][j]]
        sub=np.array([[(s>>a)&1 for a in range(len(o))] for s in range(1,1<<len(o))],bool).reshape(-1,len(o))
        rows=np.zeros((len(sub),k))
        if len(o):
            S=np.zeros((len(sub),k),bool); S[:,o]=sub
            U=(S.astype(int)@A)>0; U&=~(A[i]>0)
            rows=S.astype(float)-U.astype(float)
        res.append(rows)
    return res
def solve(A,balanced,w0,iters=12):
    k=len(A); T=tables(A)
    if any(len(r)==0 for r in T): return -1,None
    w=w0; best=-1; bw=None; t=0.0
    for it in range(iters):
        O=A@w
        ch=[r[np.argmax(r@w - t*O[i])] for i,r in enumerate(T)]
        # maximize s : ch_i.n - t*out_i.n >= s
        Aub=np.array([np.append(-(ch[i]-t*A[i]),1) for i in range(k)])
        Aeq=[np.append(np.ones(k),0)]; beq=[1]
        if balanced:
            for i in range(k): Aeq.append(np.append(A[i]-A[:,i],0)); beq.append(0)
        r=linprog(np.append(np.zeros(k),-1),A_ub=Aub,b_ub=np.zeros(k),A_eq=Aeq,b_eq=beq,bounds=[(1e-4,1)]*k+[(None,1)],method='highs')
        if r.status!=0: break
        w=r.x[:k]; O=A@w
        val=min((T[i]@w).max()/max(O[i],1e-12) for i in range(k))
        if val>best+1e-9: best=val; bw=w.copy(); t=val
        else: break
    return best,bw
def rnd(k,p):
    A=np.zeros((k,k),int)
    for i in range(k):
        for j in range(i+1,k):
            if random.random()<p:
                if random.random()<.5:A[i,j]=1
                else:A[j,i]=1
    return A
def mutate(A):
    B=A.copy(); k=len(A)
    for _ in range(random.choice([1,1,2,3])):
        i,j=random.sample(range(k),2); c=random.choice([0,1,2,1,2])
        B[i,j]=int(c==1);B[j,i]=int(c==2)
    return B
def search(k,balanced,T,seed):
    random.seed(seed); rg=np.random.default_rng(seed)
    gbest=-9;t0=time.time()
    while time.time()-t0<T:
        A=rnd(k,random.choice([.8,1,1])); cur=-9; stall=0
        while stall<250 and time.time()-t0<T:
            B=mutate(A) if cur>-9 else A
            v=-9
            if (B.sum(1)>0).all():
                for _ in range(2):
                    x,w=solve(B,balanced,rg.dirichlet(np.ones(k)))
                    if x>v: v,vw=x,w
            if v>=cur-1e-12:
                stall = 0 if v>cur+1e-9 else stall+1
                A,cur=B,v
                if v>gbest+1e-9:
                    gbest=v; print(k,balanced,"t=",round(v,6),"w=",np.round(vw,4).tolist(),"A=",[''.join(map(str,r)) for r in A],flush=True)
            else: stall+=1
    print("done",k,balanced,gbest)
if __name__=="__main__":
    search(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]))
