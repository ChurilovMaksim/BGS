from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial
def require(x,msg):
    if not x: raise RuntimeError(msg)
def moments(A):
    N=len(A); S=list(range(N))
    B=[F(a)-F(N-1,2) for a in A]; C=[F(a)-F(N-1,2) for a in S]
    P=lambda L,k: sum(a**k for a in L)
    d2=P(B,2)-P(C,2); d4=P(B,4)-P(C,4)
    q2=N*(N+1);q4=q2*(N+2)*(N+3)
    v=d2/q2
    m4=(3*d2*d2+6*d4)/q4+6*P(C,2)*d2*(F(1,q4)-F(1,q2*q2))
    return v,m4
def exact_weights(A):
    N=len(A); lo=min(A); hi=max(A)-(N-1)
    out={}
    for w in range(lo,hi+1):
        for a in A:
            d=w-a
            if d<0: continue
            prod=1
            for b in A:
                if b!=a: prod*=a-b
            out[w]=out.get(w,F(0))+F((-1)**(N-1)*factorial(N-1)*comb(d+N-2,N-2),prod)
    require(sum(out.values())==1,'mass')
    require(all(v>=0 for v in out.values()),'positive')
    require(sum(w*v for w,v in out.items())==0,'neutral')
    return out
checked=0;wrong_sign=0;min_ratio=F(1)
for N in range(2,8):
    S=set(range(N))
    for A in combinations(range(-5,N+5),N):
        if sum(A)!=N*(N-1)//2: continue
        p=len(set(A)-S)
        if p==0: continue
        R=max(F(abs(2*a-(N-1)),2*N) for a in A)
        R=max(F(1),R)
        W=exact_weights(A)
        v,m4=moments(A)
        e=sum(abs(w)*p for w,p in W.items())
        require(v==sum(w*w*p for w,p in W.items()),'v')
        require(m4==sum(w**4*p for w,p in W.items()),'m4')
        require(m4<=(3*p+12)*R*R*v,'fourth bound')
        require(e<=v and e*e*(3*p+12)*R*R>=v*v,'rate bounds')
        require(m4<=9*v*v+3*v and e*e*(3+9*v)>=v*v and e*e<=v,'global bounds')
        min_ratio=min(min_ratio,e/v)
        checked+=1
print('exact rational neutral multihole moment/rate PASS',checked,'minimum rate/variance',min_ratio)
