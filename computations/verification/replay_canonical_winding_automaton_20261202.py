"""Finite exact replay for the two-state canonical winding language."""
from collections import Counter, defaultdict
from itertools import product

B=(5,1,4,1)
Z=(1,0,1,0)
A=(5,0,4,0)
I=(1,0,0,1)

def mul(X,Y):
    a,b,c,d=X
    e,f,g,h=Y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

def tr(X):
    return X[0]+X[3]

def interval_test(x):
    m=len(x)
    if not -2*m<=sum(x)<=2*m-1:
        return False
    for i in range(m):
        total=0
        for ell in range(1,m):
            total+=x[(i+ell-1)%m]
            if not -2*ell-1<=total<=2*ell:
                return False
    return True

def language_test(x):
    positive=[i for i,a in enumerate(x) if a>=-1]
    if not positive:
        return all(a==-2 for a in x)
    spent=False
    begin=positive[0]
    for k in range(1,len(x)+1):
        a=x[(begin+k)%len(x)]
        if a==-3:
            if spent:
                return False
            spent=True
        elif a>=-1:
            spent=False
    return not all(a==2 for a in x)

def require(condition,*context):
    if not condition:
        raise SystemExit(context)

for m in range(3,8):
    powers=[I]
    for _ in range(m):
        powers.append(mul(powers[-1],B))
    S=(3,4,2,3)
    sp=[I]
    for _ in range(m):
        sp.append(mul(sp[-1],S))
    a,b,c,d=sp[m]; a-=1; d-=1
    modulus=abs(a*d-b*c)
    fibers=defaultdict(list)
    count=0
    one=Counter()
    pair=Counter()
    for x in product(range(-3,3),repeat=m):
        accepted=interval_test(x)
        require(accepted==language_test(x),m,x)
        if not accepted:
            continue
        count+=1
        e,f=sum(t*p[1] for t,p in zip(x,sp)),sum(t*p[3] for t,p in zip(x,sp))
        fibers[((d*e-b*f)%modulus,(a*f-c*e)%modulus)].append(x)
        for ell in range(1,(m-1)//2+1):
            starts=[i for i in range(m) if x[(i-1)%m]!=0 and all(x[(i+j)%m]==0 for j in range(ell))]
            one[ell]+=0 in starts
            if 0 in starts:
                for k in starts:
                    if k:
                        pair[ell,k]+=1
    require(count==tr(powers[m])-2,m,count)
    for ell in range(1,(m-1)//2+1):
        require(one[ell]==tr(mul(A,powers[m-ell-1])),m,ell,one)
        for k in range(1,m):
            u,v=k-ell-1,m-k-ell-1
            expected=0 if min(u,v)<0 else tr(mul(mul(A,powers[u]),mul(A,powers[v])))
            require(pair[ell,k]==expected,m,ell,k,pair,expected)
    checks=0
    for words in fibers.values():
        require(len(words)==(2 if m%2 else 4),m,words)
        for i,x in enumerate(words):
            for y in words[:i]:
                agrees=[a==b for a,b in zip(x,y)]
                require(not any(agrees) if m%2 else not any(agrees[j] and agrees[(j+1)%m] for j in range(m)),m,x,y)
                checks+=1
    print(f"PASS m={m}: all {6**m} words; {count} canonical; exact run counts and {checks} sibling pairs")
