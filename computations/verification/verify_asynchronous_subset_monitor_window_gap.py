#!/usr/bin/env python3
"""Exact rational complex soft-window telescope and witness tests;
finite schedule and variable Schatten budget checks. No native gap computation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import random, json
rng=random.Random(741)
ZERO=(F(0),F(0))

def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def scl(s,a): return s*a[0],s*a[1]
def cmul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def abs2(a): return a[0]**2+a[1]**2
def n2(x): return sum(abs2(a) for a in x)
def diff(x,y): return tuple(sub(a,b) for a,b in zip(x,y))
def proj(mask,x): return tuple(a if i in mask else ZERO for i,a in enumerate(x))
def off(mask,x): return tuple(a if i not in mask else ZERO for i,a in enumerate(x))
def mv(U,x): return tuple((sum(U[i][j]*x[j][0] for j in range(len(x))),sum(U[i][j]*x[j][1] for j in range(len(x)))) for i in range(len(x)))

def house(n, invariant=False):
    v=[rng.randrange(1,7) for _ in range(n)];
    if invariant: v[0]=0
    den=sum(a*a for a in v)
    U=tuple(tuple(F(int(i==j))-F(2*v[i]*v[j],den) for j in range(n)) for i in range(n))
    assert all(sum(U[i][k]*U[j][k] for k in range(n))==int(i==j) for i in range(n) for j in range(n))
    return U

def soft(U,x,E,Filt,z):
    y=mv(U,x); B=E&Filt
    nxt=tuple(a if i in B else cmul(z,a) if i in Filt else ZERO for i,a in enumerate(y))
    ell=n2(off(B,y))
    assert (1-abs2(z))*ell<=n2(x)-n2(nxt)<=ell
    assert n2(diff(nxt,y))<=4*ell
    return nxt,ell


def compare(U,x,ell,j,R):
    # x[j+1] is state immediately after first soft factor in the triple.
    y0=proj(R[0],x[j+1])
    assert n2(diff(y0,x[j+1]))<=ell[j]
    y1=proj(R[1],mv(U,y0)); y2=proj(R[2],mv(U,y1))
    assert n2(diff(y1,x[j+2]))<=5*(ell[j]+ell[j+1]) # (l_j+2*l_{j+1})^2
    b1=n2(off(R[1],mv(U,y0))); b2=n2(off(R[2],mv(U,y1)))
    assert b1<=2*(ell[j]+ell[j+1])
    assert b2<=6*(ell[j]+ell[j+1]+ell[j+2])
    assert n2(y0)-n2(y2)==b1+b2<=8*sum(ell[j:j+3])
    assert n2(y0)>=1-2*sum(ell)
    return y0,y2,b1+b2

window_cases=steps=witness_cases=rank_one_cases=zero_witness_cases=0
for n in (3,5,7):
 for L in (3,4,8,13,23):
  for rep in range(13):
   U=house(n, invariant=rep%2==0)
   z=[ZERO,(F(1,5),F(2,5)),(F(-1,3),F(1,3)),(F(3,5),F(4,5)),(F(-1),F(0))][rep%5]
   # Several witnesses can overlap or be disjoint; choose rank-one rows,
   # or zero rows with a fixed invariant coordinate plus rank-one complement.
   E=[set(range(n)) for _ in range(L)]
   W=[]
   for _ in range(4):
    j=rng.randrange(L-2)
    zero=rep%2==0 and rng.randrange(2)==0
    inds=[rng.randrange(1,n) if zero else rng.randrange(n) for _ in range(3)]
    R=[({0,i} if zero else {i}) for i in inds]
    for t in range(3): E[j+t]&=R[t]
    W.append((j,R,inds,zero))
   Filt=[{i for i in range(n) if rng.randrange(4)} for _ in range(L)]
   # Unmonitored dates may also be left literally free.
   for j in range(L):
    if E[j]==set(range(n)) and rep%3==0: Filt[j]=set(range(n))
   x0=tuple((F(int(i==rep%n)),F(0)) for i in range(n)); x=[x0]; ell=[]; bare=x0
   for j in range(L):
    nxt,l=soft(U,x[-1],E[j],Filt[j],z); x.append(nxt);ell.append(l)
    bare=mv(U,bare)
    assert n2(diff(x[-1],bare))<=4*L*sum(ell)
    assert n2(x[-1])>=1-sum(ell)
   total=sum(ell)
   assert (1-abs2(z))*total<=1-n2(x[-1])<=total
   for j,R,inds,zero in W:
    y0,y2,loss=compare(U,x,ell,j,R)
    delta=1-(U[inds[2]][inds[1]]*U[inds[1]][inds[0]])**2
    assert 0<=delta<=1
    if zero:
     # e0 exactly invariant and only one other coordinate in each row.
     comp=off({0},y0); assert loss==delta*n2(comp)
     if delta>0:
      # Integer-friendly squared form of (10), avoiding sqrt rounding.
      assert n2(off({0},x0))<=3*(4*L+1+8/delta)*total
     zero_witness_cases+=1
    else:
     assert loss==delta*n2(y0)
     assert delta*(1-2*total)<=8*total
     rank_one_cases+=1
    witness_cases+=1
   window_cases+=1; steps+=L

# Exact rational Schatten-exponent arithmetic for unequal-length windows.
exponent_cases=0
for _ in range(1000):
    logsq=rng.randrange(1,1000); L=[rng.randrange(3,200) for _ in range(rng.randrange(1,20))]
    g=[F(1,l+logsq) for l in L]; total=sum(g)
    p=[total/x for x in g]
    assert all(x>=1 for x in p)
    assert sum(1/x for x in p)==1
    assert all(x*y==total for x,y in zip(p,g))
    exponent_cases+=1

# Staggered exact availability and invariant exponent; no active shared date.
schedule_cases=staggered_cases=active_dates=0
for r in range(2,7):
    full=(1<<r)-1
    for rep in range(60):
        fam=list(sorted(set([full]+[rng.randrange(1,full+1) for _ in range(r)])))
        L=3*len(fam)+rng.randrange(8); schedule=[set() for _ in range(L)]
        order=list(fam); rng.shuffle(order)
        for k,S in enumerate(order):
            for t in range(3*k,3*k+3): schedule[t].add(S)
        # Add arbitrary extra active rows only in some runs; original witnesses stay valid.
        if rep%2:
            for t in range(L):
                if rng.randrange(3)==0: schedule[t].add(rng.choice(fam))
        assert all(any(all(S in schedule[j+k] for k in range(3)) for j in range(L-2)) for S in fam)
        if len(fam)>1 and not rep%2:
            assert all(len(s)<=1 for s in schedule)
            staggered_cases+=1
        targets=[{S:rng.randrange(5) for S in s} for s in schedule]
        exponent=sum(any(a!=0 for a in day.values()) for day in targets)
        # Invariant action on each date is 1 iff all active targets are zero, otherwise z.
        exps=[int(any(a!=0 for a in day.values())) for day in targets]
        assert exponent==sum(exps)
        assert sum(bool(s) for s in schedule)>=3
        active_dates+=sum(bool(s) for s in schedule)
        schedule_cases+=1
print(json.dumps(dict(exact_soft_windows=window_cases,exact_soft_steps=steps,exact_witness_triples=witness_cases,exact_rank_one_nonzero_witness_tests=rank_one_cases,exact_invariant_zero_witness_tests=zero_witness_cases,variable_schatten_exponent_cases=exponent_cases,staggered_schedule_cases=schedule_cases,no_simultaneous_shared_date_cases=staggered_cases,actual_active_dates=active_dates),sort_keys=True))
