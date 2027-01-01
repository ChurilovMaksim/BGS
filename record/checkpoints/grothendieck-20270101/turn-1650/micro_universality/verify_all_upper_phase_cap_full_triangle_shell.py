#!/usr/bin/env python3
"""Exact finite controls: algebra only. No analytic or physical hypotheses proved."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
import json

if not __debug__:
    # Explicit checks below do not use assert; optimizer must not alter replay.
    pass

def eq(a,b,label):
    if a!=b: raise ArithmeticError((label,a,b))

def require(cond,label):
    if not cond: raise ArithmeticError(label)

def brute(N,p,A,B,M,y):
    # Raw monomial times universal R; enumerate original raw x-clock s and marker rows.
    den=y.denominator**(2*N)
    powers=[y.numerator**j * y.denominator**(2*N-j) for j in range(2*N+1)]
    val=[0]*(M+1)
    der=[0]*(M+1)
    def place(s,r,t,sign):
        if r+t<=N and s<=M:
            val[s]+=sign*powers[r+t]; der[s]+=sign*r*t
        if r+t<N:
            s2=s+N-r-t
            if s2<=M:
                val[s2]+=sign*powers[2*N-r-t]
                der[s2]+=sign*(N-r)*(N-t)
    place(p,A,B,1)
    for s in range(1,max(0,M-p)+1):
        for n in range(s):
            for a,b in product(range(2),repeat=2):
                place(p+s,A+n+a,B+n+b,(-1)**(a+b))
    return [F(z,den) for z in val],der

def closed(N,p,A,B,M,y):
    g=N-A-B; L=A+B
    val=[]; der=[]
    for m in range(M+1):
        if g<0: v=F(0); d=0
        elif g==0: v=y**N*int(m>=p); d=A*B*int(m>=p)
        else:
            v=y**L*int(m==p)+(1-y)**2*sum((y**(L+2*n) for n in range(max(0,min(m-p,g)))),F(0))
            d=A*B*int(m==p)+min(max(m-p,0),g)
        val.append(v); der.append(d)
    return val,der

rng=Random(20270101)
cases=checks=seam=zero=negative=0
for N in range(2,10):
    M=2*N+2
    for p in range(min(M,N+3)+1):
        for A,B in product(range(p+1),repeat=2):
            for y in (F(1), F(N+1,N), F(N+2,N)):
                x=brute(N,p,A,B,M,y)
                z=closed(N,p,A,B,M,y)
                eq(x,z,("triangle",N,p,A,B,y))
                cases+=1; checks+=2*(M+1)
                if A+B==N: seam+=1
                elif A+B>N: negative+=1
                if A+B==N+(-1): zero+=1
# Exact shell hyperplane count for all tested positive-duration configurations.
def compositions_le(total,k):
    if k==0:
        yield ()
    elif total>=k:
        for j in range(1,total-k+2):
            for tail in compositions_le(total-j,k-1):
                yield (j,)+tail

shell_cases=shell_points=0
strict_cases=0
for M in range(3,11):
    for k in range(2,min(5,M)+1):
        dur=list(compositions_le(M,k))
        eq(len(dur),comb(M,k),("composition",M,k))
        for c in product(range(3),repeat=k):
            if not any(c): continue
            counts={}
            coord=next(i for i,ci in enumerate(c) if ci)
            for d in dur:
                h=sum(ci*di for ci,di in zip(c,d))
                counts[h]=counts.get(h,0)+1
            rest=list(compositions_le(M,k-1))
            for h in range(2*M+1):
                n=0
                for d in rest:
                    rem=h-sum(ci*di for ci,di in zip(c[:coord]+c[coord+1:],d))
                    if rem%c[coord]:continue
                    a=rem//c[coord]
                    if a>=1 and a+sum(d)<=M:n+=1
                eq(n,counts.get(h,0),("shell",M,k,c,h))
                require(n<=comb(M,k-1),("bound",M,k,c,h))
                shell_cases+=1; shell_points+=n
                if n>0 and n<comb(M,k): strict_cases+=1
# Exact normalized product-measure Jacobians and separated re-anchoring phase.
def Q(u,s):
    return u*s + u*u*s/2 + u*s*s/2 + u*u*s*s/4
jac_cases=phase_cases=0
for q in range(2,32):
    for _ in range(30):
        # q includes free physical anchor. Squared connector product avoids radicals.
        a=[F(rng.randrange(1,20),rng.randrange(1,20)) for j in range(q)]
        b=[F(rng.randrange(1,20),rng.randrange(1,20)) for j in range(q)]
        density=[[F(rng.randrange(1,20),rng.randrange(1,20)) for j in range(q)] for i in range(q)]
        left=F(1);right=F(1)
        for i in range(q):
            h=(i-1)%q
            left*=density[i][i]*density[h][i]*(a[i]*b[i])**2
            right*=density[i][i]*a[i]*b[i]*density[h][i]*a[h]*b[i]
        eq(left,right,("jacobian",q))
        jac_cases+=1
        u=[F(rng.randrange(-20,21),17) for j in range(q)]
        s=[F(rng.randrange(-20,21),19) for j in range(q)]
        anchor_u=u[0]; anchor_s=s[0]
        def reQ(a,b):
            return Q(a,b)-Q(anchor_u,b)-Q(a,anchor_s)+Q(anchor_u,anchor_s)
        old=sum((Q(u[i],s[i])-Q(u[(i-1)%q],s[i]) for i in range(q)),F(0))
        new=sum((reQ(u[i],s[i])-reQ(u[(i-1)%q],s[i]) for i in range(q)),F(0))
        eq(old,new,("corner reanchor",q))
        eq(reQ(u[0],s[0])-reQ(u[-1],s[0]), F(0),("anchor zero",q))
        phase_cases+=1
# Exact exponents: large-row, tiny-row, q0, transposition constraints.
U=F(47,100); S=F(49,100); theta=F(1,100)
mixed=min(U/2+S-theta,U+(S-theta)/2,U+S-theta)
eq(mixed,F(71,100),"row_mixed")
eq(U+S-theta+mixed,F(166,100),"row_large")
eq(F(1)+theta,F(101,100),"row_tiny")
for q in range(3,401):
    require(2*F(166,100)+(q-3)*F(101,100)>q,("bounded two large",q))
for q in range(402,10001):
    require(1-F(1,200)*(q-1)<=-F(1,400)*q,("long cycle",q))
# q >= 402 exact; choose fixed Q0=403. Selected epsilon bound.
for k in range(1,501):
    beta=F(k,500)
    eps=min(F(1,101), beta/(8*(2+beta)))/2
    require(2-(F(1,2)-eps)*5<0,("q2 flux exponent",beta))
    require(1-(F(1,2)-eps)*(2+beta)<0,("q2 feedback exponent",beta))
out={
    "full_triangle_cases":cases, "exact_output_value_and_derivative_checks":checks,
    "equality_cases":seam,"first_strict_gap_cases":zero,"outside_cases":negative,
    "duration_shell_checks":shell_cases,"duration_shell_points":shell_points,
    "nonzero_strict_shell_cases":strict_cases,
    "separated_jacobian_checks":jac_cases,"area_reanchoring_checks":phase_cases,
    "row_and_q2_exponent_checks":3+398+(10000-402+1)+1000,
    "scope":"Exact finite rational and integer controls only; no physical track geometry, signed cancellation, endpoint mixing, or original universality proved by this script.",
    "status":"PASS"
}
print(json.dumps(out,sort_keys=True,indent=2))
