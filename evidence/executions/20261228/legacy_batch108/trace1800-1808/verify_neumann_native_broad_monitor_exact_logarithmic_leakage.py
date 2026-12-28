#!/usr/bin/env python3
"""Exact finite arithmetic of bare exits, isolated space-time sources and Lie label generation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import deque
from itertools import product
from math import gcd,isqrt

def ck(p,msg):
    if not p:raise AssertionError(msg)

p=41
A0=(9,0)
C=((3,2),(4,3))
Ci=((3,-2),(-4,3))
def mv(A,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def center(z,N):
    return tuple((a+N//2)%N-N//2 for a in z)
def step(A,k,N):
    return center(mv(A,k),N)
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def inG(k,R):
    a,b=map(abs,k)
    q=R.numerator-a*R.denominator
    return q>=0 and b*b*R.denominator**2<=2*q*q
def Hbound(R):
    # conservative integer H satisfying 5^H>2R^2, hence lambda^H>2R^2
    H=1
    while 5**H<=2*R*R:H+=1
    return H
def exit_first(k,A,N,R,H):
    if not inG(k,R):return 0
    for j in range(1,H+1):
        nextk=step(A,k,N)
        if not inG(nextk,R):return j
        ck(mv(A,k)==nextk,"no wrap while both retained")
        k=nextk
    raise AssertionError("nonzero k did not exit")
def orbit_segment(a,N,b,f):
    left=[];k=a
    for j in range(b):
        k=step(Ci,k,N);left.append(k)
    right=[];k=a
    for j in range(f):
        k=step(C,k,N);right.append(k)
    return list(reversed(left))+[a]+right

r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),
   6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
def r_at(a):return r.get(a,F(0))
S=set()
for a in range(-9,10):
    re=F(abs(a)==7,2)+r_at(a)/10-F(a==0,10)
    im=-(r_at(a-1)-r_at(a+1))/200
    if re or im:S.add((a,0))
    if r_at(a):S|={(a,1),(a,-1)}
ck(len(S)==32,"literal support")
ck({v for v in S if (2*v[0]**2-v[1]**2)%41==39}=={(9,0),(-9,0)},"isolated norm")

# Representative smaller broad no-wrap masks (not physical-size claims at these finite N)
# plus genuine tiny-physical masks at large tower levels. Exact membership tests, no sqrt floats.
nexit=0;nsource=0
cases=[(2,F(16)),(3,F(40)),(3,F(100))]
for n in (50,51,55,60,70):
    for degree in (1,2,7):
        cases.append((n,F(1024*degree*p**n,10**80)))
for n,R in cases:
    N=p**n; T=5*p**(n-1);H=Hbound(R);q=2*H+1
    ck(R>=9 and 128*R*R<N*N and q<T,"no-wrap/shortness")
    width=R.numerator//R.denominator
    if width<=100:
        Ks=[k for k in product(range(-2*width,2*width+1),repeat=2)
            if k!=(0,0) and inG(k,R)]
    else:
        vals={0,1,-1,9,-9,width,-width,width//2,-width//2}
        # deterministic fractional-grid samples, not claiming exhaustive large physical boxes
        vals.update((j*width)//31 for j in range(-31,32))
        Ks=[k for k in product(sorted(vals),repeat=2) if k!=(0,0) and inG(k,R)]
    for k in Ks:
        b=exit_first(k,Ci,N,R,H);f=exit_first(k,C,N,R,H)
        ck(1<=b<=H and 1<=f<=H,"forward/backward exact bare exit")
        nexit+=2
    for a0 in (A0,(-9,0)):
        b=exit_first(a0,Ci,N,R,H);f=exit_first(a0,C,N,R,H)
        seq=orbit_segment(a0,N,b,f)
        ck(not inG(seq[0],R) and not inG(seq[-1],R),"exterior endpoints")
        ck([a for a in seq if a in S]==[a0],"sole source along exact orbit segment")
        ck(len(seq)==len(set(seq)),"no repeated carrier")
        for date in (H,H+1):
            ck(0<=date-b<date<date+f<=q,"two consecutive central dates")
            # abstract scalar response over this characteristic with no initial term.
            # A nonzero source at the unique date cannot give zero at the last endpoint.
            for src in (1,-1,3):
                response=0
                for a in seq[1:]:
                    response+=src if a==a0 else 0
                ck(response==src!=0,"single-source recurrence boundary contradiction")
            nsource+=1
# Exact cyclic Lie-generation graph over odd prime and composite moduli.
ngraph=0
for N in (3,5,7,9,15,21,41):
    seen={(1,0),(N-1,0),(0,1),(0,N-1)}
    todo=deque(seen)
    while todo:
        a,b=todo.popleft()
        nexts=[]
        if b:nexts += [((a+1)%N,b),((a-1)%N,b)]
        if a:nexts += [(a,(b+1)%N),(a,(b-1)%N)]
        for v in nexts:
            ck(v!=(0,0),"Lie edge stays nonzero")
            if v not in seen:seen.add(v);todo.append(v)
    ck(len(seen)==N*N-1,"unit-pair Lie connectivity")
    ngraph+=len(seen)
# Offset arithmetic: in exact finite group, k=t+d follows bare C; a generator total shift v at fixed output d shifts k by v precisely.
noffset=0
for N in (41,1681,41**50):
    for d,t,v in product(((0,0),(1,3),(-7,8),(N//2,-N//3)),repeat=3):
        d2=step(C,d,N);t2=step(C,t,N)
        t3=center((t2[0]+v[0],t2[1]+v[1]),N)
        k=center((t[0]+d[0],t[1]+d[1]),N)
        Ck=step(C,k,N)
        ck(center((t3[0]+d2[0],t3[1]+d2[1]),N)==center((Ck[0]+v[0],Ck[1]+v[1]),N),"offset/source exact")
        noffset+=1
print(f"PASS {nexit} exact forward/backward bare exits, {nsource} central signed source/date paths")
print(f"PASS {ngraph} nonzero modular Lie label vertices, {noffset} exact offset/source identities")
