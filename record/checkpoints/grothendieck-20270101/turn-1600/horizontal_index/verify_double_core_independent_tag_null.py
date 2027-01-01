"""Finite exact triangle/marker controls for the double-pair null module.
Synthetic primitive marker polynomials, no claim of finite physical c_d."""
import json, random
from fractions import Fraction as F
from collections import defaultdict

def mul(A,B):
    C=defaultdict(int)
    for (p,a,b),v in A.items():
        for (q,c,d),w in B.items(): C[p+q,a+c,b+d]+=v*w
    return {k:v for k,v in C.items() if v}
def marker(d,axis):
    return {(0,0,0):1,(0,d if axis==0 else 0,d if axis==1 else 0):-1}
def weight(m,N):
    x=1-4*abs(F(m,N)-F(3,2))
    return 16*max(F(0),x)**2
def tri(A,N):
    total=F(0); ref=0
    for (p,a,b),v in A.items():
        if a+b<=N:
            total+=v*a*b*weight(p,N)
        if a+b<N:
            m=p+N-a-b
            wr=weight(m,N)
            if wr: ref+=1
            total+=v*(N-a)*(N-b)*wr
    return total,ref
rng=random.Random(29291); cases=0; nonempty=0; exact_positive=0; ref=0
for N in range(101,301,2):
    h=round(1.48*N); s=round(.20*N)
    if h%5==0: h+=1
    if s%5==0: s+=1
    p=h+s; g=int(F(7*N,4)-p)
    assert h>N and 0<g<s and 2*s+2*g<N
    assert F(p+N-2*s-g)>F(7*N,4)
    core={(p,0,0):1}
    for d in [h,s]:
        core=mul(core,marker(d,0)); core=mul(core,marker(d,1))
    v0,re=tri(core,N)
    expect=s*s*weight(p,N)
    assert expect>0 and v0==expect and re==0
    exact_positive+=1
    for _ in range(20):
        # finite excess tag germ vanishing each marker axis; generate
        # any balanced input clock k and product of first marker factors
        # plus arbitrary common matched numerator slots.
        k=rng.randrange(1,g+1)
        a=rng.randrange(1,k+1); b=rng.randrange(1,k+1)
        tag={(k,0,0):rng.randrange(-5,6)}
        tag=mul(tag,marker(a,0)); tag=mul(tag,marker(b,1))
        # arbitrary additional factor supported in p>=max(a,b)
        q=rng.randrange(0,g+1)
        extra={(q,rng.randrange(q+1),rng.randrange(q+1)):rng.randrange(-5,6)}
        tag=mul(tag,extra)
        v,r=tri(mul(core,tag),N)
        assert v==0 and r==0
        nonempty+=1
    cases+=1
print(json.dumps(dict(status='PASS',core_cases=cases,nonempty_tag_cases=nonempty,
                      positive_synthetic_empty=exact_positive,reflected_hits=ref),sort_keys=True))
