from collections import defaultdict, Counter
from fractions import Fraction

def sign_order(xs):
    if len(set(xs)) != len(xs): return 0
    return (-1)**sum(xs[i]>xs[j] for i in range(len(xs)) for j in range(i+1,len(xs)))

def coeffs(N,m):
    ground=tuple(range(N)); out=Counter()
    for i in range(N):
        a=list(ground); a[i]+=m
        if len(set(a))!=N: continue
        for k in range(N):
            b=a.copy(); b[k]-=m
            s=sign_order(b)
            if s: out[tuple(sorted(b))]+=s
    return {k:v for k,v in out.items() if v}

checks=0
for N in range(2,20):
    ground=tuple(range(N)); Mmax=6*N
    edges=defaultdict(list); edgeclocks=set()
    for m in range(1,Mmax+1):
        a=coeffs(N,m)
        if a.pop(ground)!=min(N,m): raise ValueError((N,m,'ground'))
        for q,s in a.items():
            holes=sorted(set(ground)-set(q)); ex=sorted(set(q)-set(ground))
            if len(holes)!=2 or len(ex)!=2 or not (ex[0]<0<=N<=ex[1]): raise ValueError((N,m,q))
            n=ex[1]-holes[1]; M=ex[1]-holes[0]
            if m not in (n,M) or not (ex[0]==holes[0]-n==holes[1]-M): raise ValueError((N,m,q,n,M))
            casimir=sum(x*x for x in q)-sum(x*x for x in ground)
            if casimir!=2*n*M: raise ValueError(('casimir',N,m,q))
            edges[q].append((m,s,casimir));edgeclocks.add((n,M));checks+=1
    for q,es in edges.items():
        holes=sorted(set(ground)-set(q)); M=max(q)-holes[0]; n=max(q)-holes[1]
        if M<=Mmax:
            if len(es)!=2 or es[0][0]!=n or es[1][0]!=M or es[0][1]+es[1][1]!=0: raise ValueError(('edge',N,q,es))
            # arbitrary T (rational time scale) and any A; exponent as rational symbols T,A
            A=Fraction(7,11); T=Fraction(5,13)
            e=[A*m/N+Fraction(c,2*N)*(T+A/m) for m,_,c in es]
            if e[0]!=e[1]: raise ValueError(('on-shell',N,q,e))
            checks+=1
    for n in range(1,Mmax-N+2):
        for M in range(n+1,n+N):
            found=(n,M) in edgeclocks
            if found!=(M+n>=N+1): raise ValueError(('graph support',N,n,M,found))
            checks+=1
print('independent exact alternant coefficient, Casimir, on-shell and edge support checks:',checks)
