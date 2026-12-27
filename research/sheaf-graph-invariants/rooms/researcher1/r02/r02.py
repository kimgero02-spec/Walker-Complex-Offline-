import itertools, random, sympy as sp
a,b,c,z=sp.symbols('a b c z')
A=[(0,7),(0,1),(1,2),(1,5),(1,6),(2,3),(2,4),(7,8),(7,10),(8,9)]
B=[(0,5),(0,10),(0,1),(1,2),(2,3),(2,4),(5,6),(5,8),(5,9),(6,7)]
# 1) generic 2-state vertex-field model
def Z2(E):
    W=[[a,b],[b,c]]; C={}
    for s in itertools.product((0,1),repeat=11):
        k=[0,0,0,0]
        for u,v in E: k[s[u]+s[v]]+=1
        key=(sum(s),k[0],k[1],k[2]); C[key]=C.get(key,0)+1
    return C
print('2-state identical:',Z2(A)==Z2(B))
# 2) d=k=2, e=2, q=2 : 3-state
def rk(vecs):
    S={0}
    for v in vecs: S|={s^v for s in S}
    return len(S).bit_length()-1
X=[(i,j) for i in range(4) for j in range(4)]
def M(d_e):
    d,e=d_e; R=[]
    for i in range(3):
        x=next(x for x in X if rk(x)==i)
        R.append([sum(2**(e*(2*d-rk(x+y))) for y in X if rk(y)==j) for j in range(3)])
    return sp.Matrix(R)
T=M((2,2)); n=[sum(rk(x)==i for x in X) for i in range(3)]
print('states',n,'T',T)
had=lambda *v: sp.Matrix([sp.prod([w[i] for w in v]) for i in range(3)])
one=sp.Matrix([1,1,1]); l=T*one; v=T*l; u=T*had(l,l)
ip=lambda f,g: sum(n[i]*f[i]*g[i] for i in range(3))
ZA=ip(had(l,v),T*T*had(l,l,u)); ZB=ip(had(l,l,v),T*had(l,T*u))
def Zfull(E):  # independent: leaf elimination on whole tree
    adj={i:[] for i in range(11)}
    for x,y in E: adj[x].append(y); adj[y].append(x)
    def m(x,p):
        r=one
        for y in adj[x]:
            if y!=p: r=had(r,T*m(y,x))
        return r
    return sum(n[i]*m(0,None)[i] for i in range(3))
print(ZA,ZB,ZA==Zfull(A),ZB==Zfull(B),ZA-ZB)
