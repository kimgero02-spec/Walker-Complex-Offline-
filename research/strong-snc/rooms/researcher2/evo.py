# 실현가능(가중 blow-up 반례) 바탕들을 씨앗으로 한 점 추가/호 변경 진화탐색. 값 = min_v MILP(min out_v)
import numpy as np, random, sys, time
exec(open('exact.py').read().split("k=int(sys.argv[1])")[0])
def val(out):
    k=len(out)
    if not all(out): return None
    R=rows(out,k)
    if R is None: return None
    r=solve(k,R,None,out)
    if r.status!=0: return None
    # 가장 작아 보이는 v 3개만
    order=sorted(range(k),key=lambda v:sum(r.x[j] for j in range(k) if out[v]>>j&1))[:3]
    best=(1e9,None,None)
    for v in order:
        s=solve(k,R,v,out)
        if s.status==0 and s.fun<best[0]: best=(s.fun,v,np.round(s.x[:k],3).tolist())
    return best
def arcs(o):
    k=len(o); return [[(o[i]>>j)&1 for j in range(k)] for i in range(k)]
def toint(A): return [sum(1<<j for j,a in enumerate(r) if a) for r in A]
def setarc(A,i,j,c): A[i][j]=int(c==1);A[j][i]=int(c==2)
def mutate(o,n):
    A=arcs(o);k=len(A);op=random.random()
    if op<.45 and k<11:
        for r in A:r.append(0)
        A.append([0]*(k+1))
        if random.random()<.5:  # 점 복제 후 변형
            a=random.randrange(k)
            for j in range(k):A[k][j]=A[a][j];A[j][k]=A[j][a]
            for _ in range(random.randint(1,4)):
                j=random.choice([t for t in range(k)]);setarc(A,k,j,random.randrange(3))
        else:
            for j in range(k):setarc(A,k,j,random.randrange(3))
    elif op<.6 and k>6:
        z=[i for i in range(k) if n[i]<1e-6] or list(range(k)); a=random.choice(z)
        A=[[A[i][j] for j in range(k) if j!=a] for i in range(k) if i!=a]
    else:
        for _ in range(random.choice([1,1,2,3])):
            i,j=random.sample(range(k),2);setarc(A,i,j,random.randrange(3))
    return toint(A)
seed=int(sys.argv[1]);random.seed(seed);T=float(sys.argv[2]);t0=time.time()
pool=[]
for o in ([50,56,11,17,36,12],[14,20,56,50,33,3],[22,24,42,33,12,3]):
    v=val(o)
    if v: pool.append((v[0],o,v[2]))
seen=set();best=13;ev=0;feas=0;mk=6
while time.time()-t0<T:
    par=random.choice(pool); o=par[1]
    c=mutate(o,par[2])
    if random.random()<.4 and len(c)<11: c=mutate(c,[1]*len(c))
    if tuple(c) in seen: continue
    seen.add(tuple(c));ev+=1
    v=val(c)
    if v is None or v[1] is None: continue
    feas+=1;mk=max(mk,len(c))
    if v[0]<best-1e-6: best=v[0];print("BEST",v,c,flush=True)
    pool.append((v[0],c,v[2]))
    if len(pool)>300:
        pool.sort(key=lambda z:(z[0]+random.random()*6)); pool=pool[:200]
    if feas%200==0: print("ev",ev,"feas",feas,"best",best,"maxk",mk,flush=True)
print("done ev",ev,"feas",feas,"best",best,"maxk",mk)
