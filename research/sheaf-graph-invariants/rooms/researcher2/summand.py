# d=1 층(나무): 0 아닌 사상 집합 B(반변 부분집합) -> 세분그래프의 성분 = 비분해 직합인자.
# 통계: (|B|, 각 성분의 (정점줄기 합, 변줄기 합)의 중복집합) 의 분포
from collections import Counter
def parse(s): return [tuple(int(x) for x in (w.split('-') if '-' in w else w)) for w in s.split()]
T1=parse("07 01 12 15 16 23 24 78 7-10 89"); T2=parse("05 0-10 01 12 23 24 56 58 59 67")
def stat(E,n=11):
    m=len(E); inc=[(u,n+i) for i,(a,b) in enumerate(E) for u in (a,b)]
    C=Counter(); C2=Counter()
    for B in range(1<<len(inc)):
        p=list(range(n+m))
        def f(x):
            while p[x]!=x: p[x]=p[p[x]]; x=p[x]
            return x
        for i,(u,w) in enumerate(inc):
            if B>>i&1: p[f(u)]=f(w)
        comp={}
        for x in range(n+m):
            c=comp.setdefault(f(x),[0,0]); c[x>=n]+=1
        sig=tuple(sorted(map(tuple,comp.values())))
        b=bin(B).count('1'); C[(b,sig)]+=1; C2[(b,max(a+c for a,c in sig))]+=1
    return C,C2
a,a2=stat(T1); b,b2=stat(T2)
print("full summand-dim statistic equal:",a==b," max-summand equal:",a2==b2)
d=sorted(k for k in set(a2)|set(b2) if a2[k]!=b2[k]); print(len(d), [(k,a2[k],b2[k]) for k in d[:4]])
