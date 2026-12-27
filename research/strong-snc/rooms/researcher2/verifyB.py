# 검증 B: 라이브러리 없이 비트마스크 + 직접 증가경로
n=(7,3,11,3,9,3)
Qa=["010011","000111","110100","100010","001001","001100"]
cls=[i for i in range(6) for _ in range(n[i])]; N=len(cls)
for inner in (0,1):
    A=[0]*N
    for u in range(N):
        for v in range(N):
            if Qa[cls[u]][cls[v]]=="1" or (inner and cls[u]==cls[v] and u<v): A[u]|=1<<v
    bad=[]
    for x in range(N):
        S=[u for u in range(N) if A[x]>>u&1]; match={}
        def aug(u,seen):
            for w in range(N):
                if A[u]>>w&1 and not A[x]>>w&1 and w!=x and w not in seen:
                    seen.add(w)
                    if w not in match or aug(match[w],seen): match[w]=u; return True
            return False
        k=sum(aug(u,set()) for u in S)
        bad.append(len(S)-k)
    print("inner",inner,"N",N,"deficiency per class",{cls[x]:bad[x] for x in range(N)},"min deficiency",min(bad))
