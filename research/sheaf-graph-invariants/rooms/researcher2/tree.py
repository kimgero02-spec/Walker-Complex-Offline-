import networkx as nx, random, itertools, sys
P=(1<<61)-1
def gbin(n,k,q):
    if k<0 or k>n: return 0
    a=b=1
    for i in range(k):
        a*=q**(n-i)-1; b*=q**(i+1)-1
    return a//b
def kernel(d,q,y,t):
    # K[a][b]= sum over W of dim b of y^{dim(U+W)} * w_t(b), dim U=a
    w=[1]
    for i in range(d): w.append(w[-1]*(t-q**i)%P)
    K=[[0]*(d+1) for _ in range(d+1)]
    for a in range(d+1):
        for b in range(d+1):
            s=0
            for j in range(max(0,a+b-d),min(a,b)+1):
                cnt=gbin(a,j,q)*gbin(d-a,b-j,q)*q**((a-j)*(b-j))
                s+=cnt*pow(y,a+b-j,P)
            K[a][b]=s*w[b]%P
    root=[gbin(d,a,q)*w[a]%P for a in range(d+1)]
    return K,root
def pinned(T,r,K,par=None):
    d=len(K); v=[1]*d
    for c in T[r]:
        if c==par: continue
        m=pinned(T,c,K,r)
        msg=[sum(K[a][b]*m[b] for b in range(d))%P for a in range(d)]
        v=[v[a]*msg[a]%P for a in range(d)]
    return v
def Z(T,K,root):
    v=pinned(T,0,K)
    return sum(r*x for r,x in zip(root,v))%P
random.seed(1)
def params(d): 
    q=random.randrange(2,1000); return kernel(d,q,random.randrange(2,P),random.randrange(2,P))
