#!/usr/bin/env python3
"""Exact finite noncentral frame, simultaneous passive tails, dual caps and positive endpoint records."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product,permutations
from collections import Counter
import json, math
ct=Counter()
def trans(A):return tuple(zip(*A))
def mm(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in trans(B)) for row in A)
def vec(A):return tuple(x for row in A for x in row)
def tr(A):return sum(A[i][i] for i in range(len(A)))
def inn(a,b):return sum(x*y for x,y in zip(a,b))
def isig(p):return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
def gauss(A):
    n=len(A)
    a=[list(map(Q,row))+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if a[k][i])
        a[i],a[k]=a[k],a[i];d=a[i][i];a[i]=[x/d for x in a[i]]
        for k in range(n):
            if k!=i:
                d=a[k][i];a[k]=[x-d*y for x,y in zip(a[k],a[i])]
    return tuple(tuple(row[n:]) for row in a)
def mv(A,v):return tuple(inn(row,v) for row in A)
def feat(O):return (1,*vec(O))  # deliberately non-orthonormal basis: Gram diag(1,1/3,...)
G=[]
for p in permutations(range(3)):
    for s in product((-1,1),repeat=3):
        if math.prod(s)*isig(p)==1:G.append(tuple(tuple(s[i] if j==p[i] else 0 for j in range(3)) for i in range(3)))
assert len(G)==24
vs=list(G)
for t in range(1,6):
    c=Q(1-t*t,1+t*t);s=Q(2*t,1+t*t);vs.append(((c,-s,0),(s,c,0),(0,0,1)))
F=list(map(feat,G))
for tilt in (0,1,2):
    weights=[Q(24+tilt*(r[0][1]+r[1][2]-r[2][0]),576) for r in G]
    assert sum(weights)==1 and min(weights)>0
    gram=tuple(tuple(sum(p*f[i]*f[j] for p,f in zip(weights,F)) for j in range(10)) for i in range(10))
    gi=gauss(gram)
    for V in vs:
        a=feat(V);b=mv(gi,a);w=[inn(f,b) for f in F]
        for j in range(10):
            assert sum(p*ww*f[j] for p,ww,f in zip(weights,w,F))==a[j];ct['exact_noncentral_full_channel_coordinates']+=1
        assert sum(p*ww**2 for p,ww in zip(weights,w))==inn(a,b)
        if not tilt:
            assert w==[1+3*inn(vec(V),vec(Y)) for Y in G] and inn(a,b)==10
        # Independently perturb in an actual moment-null direction; minimum L² is strict.
        raw=[Q(i*i%13) for i in range(24)]
        b0=mv(gi,[sum(p*h*f[j] for p,h,f in zip(weights,raw,F)) for j in range(10)])
        res=[h-inn(f,b0) for h,f in zip(raw,F)]
        assert any(res) and sum(p*y*z for p,y,z in zip(weights,res,w))==0
        assert sum(p*(y+z)**2 for p,y,z in zip(weights,res,w))==inn(a,b)+sum(p*y*y for p,y in zip(weights,res))
        ct['minimum_l2_nullspace_controls']+=1
        for B in vs[::3]:
            # Same prefix and reference V, arbitrary deterministic left exterior B.
            assert sum(p*ww*tr(mm(B,Y)) for p,ww,Y in zip(weights,w,G))==tr(mm(B,V))
            if not tilt:
                assert sum(p*inn(vec(V),vec(Y))*tr(mm(B,Y)) for p,Y in zip(weights,G))==tr(mm(B,V))/Q(3)
            ct['simultaneous_passive_tails']+=1
# Exact scalar LP value is also a full-channel optimum by octahedral conjugation.
z=[1+tr(x) for x in G]
assert Counter(z)=={0:9,1:8,2:6,4:1}
w=[4 if x>0 else -4 for x in z]
assert sum(w)==24 and sum(x*y for x,y in zip(w,z))==96
for j in range(10):assert sum(k*f[j] for k,f in zip(w,F))==24*feat(((1,0,0),(0,1,0),(0,0,1)))[j]
def ratio(s):return abs(4-s)/Q(sum(abs(t-s) for t in z),24)
assert max([Q(1)]+[ratio(s) for s in set(z)])==4
# General p, exact finite dual equations solved independently by bisection for each noninteger.
for p in (1.1,1.25,1.5,1.8,2,2.4,3,4,7):
    r=p/(p-1)
    val=lambda a,s:math.copysign(abs(a-s)**(r-1),a-s) if a!=s else 0
    def fun(s):return sum((4-a)*val(a,s) for a in z)
    l,h=0,3
    for _ in range(100):
        s=(l+h)/2
        if fun(s)>0:l=s
        else:h=s
    ww=[val(a,s) for a in z];mean=sum(ww)/24;ww=[y/mean for y in ww]
    primal=(sum(abs(y)**p for y in ww)/24)**(1/p)
    dual=abs(4-s)/(sum(abs(a-s)**r for a in z)/24)**(1/r)
    assert abs(primal-dual)<1e-8 and abs(sum(y*a for y,a in zip(ww,z))/24-4)<1e-7
    if p==2:assert abs(s-2/3)<1e-12
    ct['full_lp_primal_dual_profiles']+=1
for n in (2,3,4):
    N=41**n;h=N//41;labs=[h*u+b for u in range(41) for b in (0,1)]
    assert len(set(labs))==82 and sum(x%N==0 for x in labs)==1
    for ell in range(2,13):
        good=0
        for low in product(range(2),repeat=ell):
            x=y=0
            for b in low:x,y=(3*x+4*y)%N,(2*x+3*y+b)%N
            good+=(x%h==0 and y%h==0)
        pc=Q(good*41**(ell-2),82**ell)
        zero_cond=Q(1,82**ell)/pc
        assert zero_cond==Q(1,good*41**(ell-2))
        ct['true_closed_zero_word_probability_prices']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
