from ratio import *
A=np.zeros((6,6),int)
for i,o in {0:[1,4,5],1:[3,4,5],2:[0,1,3],3:[0,4],4:[2,5],5:[2,3]}.items():
    for j in o:A[i,j]=1
rg=np.random.default_rng(0); best=max((solve(A,0,rg.dirichlet(np.ones(6))) for _ in range(300)),key=lambda z:z[0]); print(best, best[1]/best[1].min())
