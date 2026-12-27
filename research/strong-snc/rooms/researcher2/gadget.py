# Q blow-up + 원천(source) 점 v -> T (부류 j 에서 t_j 개). S = I 부류들의 T 부분. |T| 최소화 MILP
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
Q={0:[1,4,5],1:[3,4,5],2:[0,1,3],3:[0,4],4:[2,5],5:[2,3]}
wit=[]
for i in Q:  # 각 점의 가능한 증거
    o=Q[i]; L=[]
    for m in range(1,8 if len(o)==3 else 4):
        I=[o[b] for b in range(len(o)) if m>>b&1]; U=set().union(*[Q[j] for j in I])-set(o)
        L.append((I,U))
    wit.append(L)
best=(999,)
for m in range(1,64):
    I=[j for j in range(6) if m>>j&1]; NI=set().union(*[Q[j] for j in I])
    # 변수: n(6), t(6), y(증거 선택)
    ny=sum(len(L) for L in wit); N=12+ny; cons=[]
    k=12
    for i,L in enumerate(wit):
        row=np.zeros(N)
        for (J,U) in L:
            r=np.zeros(N)
            for j in J: r[j]+=1
            for j in U: r[j]-=1
            r[k]=-1000; cons.append(LinearConstraint(r,-999,np.inf)); row[k]=1; k+=1
        cons.append(LinearConstraint(row,1,np.inf))
    for j in range(6):
        r=np.zeros(N); r[j]=1; r[6+j]=-1; cons.append(LinearConstraint(r,0,np.inf))
    r=np.zeros(N)
    for j in I: r[6+j]+=1
    for j in NI: r[j]-=1; r[6+j]+=1
    cons.append(LinearConstraint(r,1,np.inf))
    c=np.zeros(N); c[6:12]=1
    res=milp(c,constraints=cons,integrality=np.ones(N),bounds=Bounds(0,[200]*12+[1]*ny),options={'time_limit':8})
    if res.x is not None and res.fun<best[0]-0.5:
        best=(res.fun,I,np.round(res.x[:6]).tolist(),np.round(res.x[6:12]).tolist()); print(best,flush=True)
print("최소 |T|:",best)
