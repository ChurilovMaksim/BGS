if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import json
import random

def w(t):
    return 16*max(F(0),1-4*abs(t-F(3,2)))**2

def check(N):
    P,H=2*N,N-2
    values={i:w(F(i,N)) for i in range(1,3*N+1)}
    a=lambda p,l: values[p]-values[p+N-1-l] if 1<=p<=P and 0<=l<=H else F(0)
    d=lambda p,l:a(p,l)-a(p+1,l)-a(p,l+1)+a(p+1,l+1)
    rng=random.Random(N); c={(p,l):rng.randint(-30,30) for p in range(1,P+1) for l in range(H+1)}
    B={}
    for p,l in c:
        B[p,l]=c[p,l]+B.get((p-1,l),0)+B.get((p,l-1),0)-B.get((p-1,l-1),0)
    lhs=sum(a(*idx)*v for idx,v in c.items())
    rhs=sum(d(*idx)*v for idx,v in B.items())
    variation=sum(abs(d(*idx)) for idx in B)
    assert lhs==rhs
    assert variation<=1024 and abs(lhs)<=1024*max(map(abs,B.values()))
    return variation

def blocks(m):
    return [(j,j+(1<<k)) for k in range(m.bit_length()) for j in range(0,m,1<<k)]

def prefix(i):
    out=[]
    while i:
        b=i&-i
        out.append((i-b,i)); i-=b
    return out

cases=0
for M in [1,2,4,8,16,32,64]:
    bs=blocks(M)
    for i in range(M+1):
        ps=prefix(i)
        assert set(ps)<=set(bs) and len(ps)<=M.bit_length()
        assert sorted(j for a,b in ps for j in range(a,b))==list(range(i))
        cases+=1
    for i in range(M):
        assert sum(a<=i<b for a,b in bs)==M.bit_length()
        cases+=1
Ns=list(range(2,81))+[97,101,127,164]
v=max(map(check,Ns))
print(json.dumps({'status':'PASS','exact_rectangles':len(Ns),'dyadic_intervals':cases,'max_variation':str(v)},sort_keys=True))
