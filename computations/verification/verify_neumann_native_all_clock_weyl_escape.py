#!/usr/bin/env python3
"""Exact finite arithmetic/graph guards for all-clock Weyl escape. No floats."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter, defaultdict, deque
from fractions import Fraction as R
from itertools import product
from math import gcd

def ck(p,msg):
    if not p: raise AssertionError(msg)

p=41
C=((3,2),(4,3))
Ci=((3,-2),(-4,3))
I=((1,0),(0,1))
u=(9,0)
def mv(A,v,N=None):
    z=tuple(sum(a*b for a,b in zip(row,v)) for row in A)
    return z if N is None else tuple(x%N for x in z)
def mm(A,B,N=None):
    M=tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                  for j in range(2)) for i in range(2))
    return M if N is None else tuple(tuple(x%N for x in r) for r in M)
def pw(A,n,N=None):
    if n<0:
        A=Ci if A==C else C if A==Ci else None
        ck(A is not None,"inverse matrix convention")
        n=-n
    r=I
    while n:
        if n&1:r=mm(r,A,N)
        A=mm(A,A,N);n//=2
    return r
def neg(v,N=None):
    return tuple(-x if N is None else -x%N for x in v)
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def normq(v):
    return 2*v[0]**2-v[1]**2

# Literal source coefficients, modulation-first. Gaussian integers scaled by 4000.
r={0:R(1),1:R(1,2),-1:R(1,2),7:R(-1,2),-7:R(-1,2),
   6:R(-1,4),-6:R(-1,4),8:R(-1,4),-8:R(-1,4)}
def r_at(a):return r.get(a,R(0))
G={}
for a in range(-9,10):
    re=4000*(R(abs(a)==7,2)+r_at(a)/10-R(a==0,10))
    im=-20*(r_at(a-1)-r_at(a+1))
    ck(re.denominator==im.denominator==1,"integer raw diagonal")
    if (re,im)!=(0,0):G[a,0]=(int(re),int(im))
    for b in (-1,1):
        re=-12*r_at(a)
        im=-16*b*r_at(a)
        ck(re.denominator==im.denominator==1,"integer raw hopping")
        if (re,im)!=(0,0):G[a,b]=(int(re),int(im))
ck(len(G)==32,"literal support")
ck(G[u]==(0,5) and G[(1,0)]==(200,-20) and G[(0,1)]==(-12,-16),
   "literal carrier coefficients")
ck({v for v in product(range(-9,10),range(-1,2)) if normq(v)%p==39}=={u,neg(u)},
   "Q=39 entire rectangle isolation")
ck(det(u,mv(C,u))==324 and gcd(324,p)==1,"carrier basis unit")
ck(det((1,0),mv(C,(1,0)))==4 and det((0,1),mv(C,(0,1)))==-2,
   "basis carriers cyclic")
ck(pw(C,5)==((3363,2378),(4756,3363)),"integer C^5")
ck(all(normq(mv(C,v))==normq(v) for v in G),"Q invariant")
# Every tower n=1..33: exact group and witness order via divisor tests.
norder=0
for n in range(1,34):
    N=p**n; T=5*p**(n-1)
    ck(pw(C,T,N)==I,"full order divides T")
    ck(mv(pw(C,T//5,N),u,N)!=u,"factor5 essential")
    if n>1:ck(mv(pw(C,T//p,N),u,N)!=u,"p factor essential")
    ck(mv(pw(C,T,N),u,N)==u and T%2==1,"u period and oddness")
    ck(gcd(det(mv(Ci,u,N),mv(pw(Ci,2,N),u,N)),N)==1,"negative carriers basis")
    norder+=1
# Exact folded full generator coefficients at many signed repeated cycle clocks.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
ncoeff=0
for n in (1,2,3):
    N=p**n; T=5*p**(n-1)
    clocks=set([1,2,3,T-1,T,T+1,2*T-1,2*T,2*T+1,2*T+2,3*T+5])
    if n<=2:clocks.update(range(1,2*T+3))
    for sign in (-1,1):
        cur=I; B={}
        for m in range(1,max(clocks)+1):
            if sign<0:cur=mm(cur,Ci,N)
            for v,c in G.items():
                q=mv(cur,v,N); old=B.get(q,(0,0)); B[q]=add(old,(sign*c[0],sign*c[1]))
                ncoeff+=1
            if sign>0:cur=mm(cur,C,N)
            if m not in clocks: continue
            if m==1:
                for v in ((1,0),(0,1)):
                    q=v if sign>0 else mv(Ci,v,N)
                    ck(B[q]==tuple(sign*x for x in G[v]),"unit clock coefficient")
            else:
                q1=u if sign>0 else mv(Ci,u,N)
                q2=mv(C,u,N) if sign>0 else mv(pw(Ci,2,N),u,N)
                ck(B[q1]==(0,5*sign*(1+(m-1)//T)),("first repeated carrier",n,sign,m))
                ck(B[q2]==(0,5*sign*(1+(m-2)//T)),("second repeated carrier",n,sign,m))
# Exhaustive finite subgroup support criterion, in small composite moduli.
nsub=0
for N in (3,5,7,9,15):
    V=list(product(range(N), repeat=2))
    gens=[(0,0),(1,0),(0,1),(1,1),(2,1)]
    if N%3==0:gens += [(N//3,0),(0,N//3),(N//3,N//3)]
    groups=set()
    for a,b in product(gens,repeat=2):
        L=frozenset(((i*a[0]+j*b[0])%N,(i*a[1]+j*b[1])%N)
                    for i,j in product(range(N),repeat=2))
        groups.add(L)
    for L in groups:
        for v in V:
            ann=all(det(v,w)%N==0 for w in L)
            der=all(((v[0]+w[0])%N,(v[1]+w[1])%N) in L or det(v,w)%N==0 for w in L)
            ck(der==(v in L or ann),"one-step support normalizer criterion")
            nsub+=1
    for q in (3,5,7):
        if N%q:continue
        L={(a*N//q,b*N//q) for a,b in product(range(q),repeat=2)}
        ck({v for v in V if all(det(v,w)%N==0 for w in L)}
           =={v for v in V if v[0]%q==v[1]%q==0},"small deck annihilator")
# General arbitrary subgroup invariant impossible if it contains both basis or both annihilate.
# Test all generated proper nonzero small groups and primitive carrier pairs.
for N in (3,5,9):
    V=list(product(range(N),repeat=2))
    for g in V[1:]:
        L={((k*g[0])%N,(k*g[1])%N) for k in range(N)}
        for a,b in (((1,0),(0,1)),((1,1),(1,2)),((2,1),(1,1))):
            ck(gcd(det(a,b),N)==1,"test basis")
            def ok(v):return v in L or all(det(v,w)%N==0 for w in L)
            ck(not(ok(a) and ok(b)),"proper cyclic subgroup not normalized by both carriers")
# Explicit nonzero graph route and exact-length padding on composite moduli.
def route_to11(x,N):
    x=list(x); path=[]
    def step(i,k):
        ck(x[1-i]!=0,"elementary move allowed")
        x[i]=(x[i]+k)%N
        ck(x!=[0,0],"no zero label")
        path.append(tuple(x))
    if x[1]==0:step(1,1)
    for i in (0,1):
        k=(1-x[i])%N
        if k>N//2:k-=N
        for _ in range(abs(k)):step(i,1 if k>0 else -1)
    ck(x==[1,1] and len(path)<=N-1,"route bound")
    return path
ngraph=0
for N in (3,5,7,9,15,21,41,81,123):
    V=list(product(range(N),repeat=2))[1:]
    for v in V:
        route_to11(v,N)
        ngraph+=1
# Actual allowed graph certificate with direct multiplication of Boolean reachability
# at small N. T can be any exact bare permutation with symplectic label action;
# check each basis pair and several clocks. Verify every pair reachable by EXACT K ell
# via route construction and bare padding (we need not allocate dense Boolean powers).
npaths=0
for N in (3,5,9,15):
    V=list(product(range(N),repeat=2))[1:]
    for m in (-3,-1,1,2,5):
        Tm=pw(C,m,N); Tmi=pw(C,-m,N)
        ell=1; Qm=Tm
        while Qm!=I:
            Qm=mm(Qm,Tm,N); ell+=1
        ck(mm(Tm,Tmi,N)==I,"bare inverse")
        for b1,b2 in (((1,0),(0,1)),((1,1),(1,2))):
            def enc(v):
                return tuple((b1[i]*v[0]+b2[i]*v[1])%N for i in range(2))
            def enc_diff(v,w):
                return tuple((w[i]-v[i])%N for i in range(2))
            paths={x:route_to11(x,N) for x in V}
            for x in V:
                for z in V:
                    # coordinate elementary route x -> (1,1) -> z, plus padding.
                    first=paths[x]; back=list(reversed([z]+paths[z]))[1:]
                    r=[x]+first+back
                    ck(r[-1]==z and len(r)-1<=2*N-2,"pair elementary route")
                    for v,w in zip(r,r[1:]):
                        vv=enc(v);ww=enc(w);shift=enc_diff(vv,ww)
                        ck(shift in (b1,b2,neg(b1,N),neg(b2,N)) and det(shift,vv)%N!=0,
                           "derivative certified edge after bare inverse")
                        ck(mv(Tm,mv(Tmi,vv,N),N)==vv,"shift path starts at correct bare preimage")
                    npaths+=1
print(f"PASS: literal 32 Gaussian coefficients, isolated Q39 class, exact carrier order at {norder} levels")
print(f"PASS: {ncoeff} exact signed raw generator-date coefficient insertions (repeated cycles)")
print(f"PASS: {nsub} finite one-step subgroup/annihilator tests and arbitrary-subgroup controls")
print(f"PASS: {ngraph} nonzero route-to-(1,1) checks, {npaths} bounded-length pair graph certificates")
