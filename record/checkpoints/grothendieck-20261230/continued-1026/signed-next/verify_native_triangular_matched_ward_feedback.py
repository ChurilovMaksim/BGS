#!/usr/bin/env python3
"""Exact finite triangular Ward shifted-reference, combined derivative, and
two-single seam checks. No evaluation of the actual unmatched physical sum."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from random import Random
import json

def phi(N,m,r,s):
    return Q(r*s)*(N+m-Q(r+s,2))

def add_clock(table,N,p,r,s,co):
    if r+s<=N:
        table[p]=table.get(p,Q(0))+co*phi(N,p,r,s)
    if r+s<N:
        m=p+N-r-s
        table[m]=table.get(m,Q(0))+co*phi(N,m,N-s,N-r)

def direct_table(N,p,r,s,limit):
    table={}
    add_clock(table,N,p,r,s,1)
    for m0 in range(1,max(0,limit-p)+1):
        for n in range(m0):
            for a in range(2):
                for b in range(2):
                    add_clock(table,N,p+m0,r+n+a,s+n+b,(-1)**(a+b))
    return table

def exact(N,m,p,r,s):
    D=N-r-s
    if D<0:
        return Q(0)
    if D==0:
        return phi(N,m,r,s)*(m>=p)
    q=min(max(0,m-p),D)
    return phi(N,m,r,s)*(m==p)+q*(N+m-r-s-q)

# Independently enumerate direct and reflected monomials from R, retaining
# all p,r,s, even and odd N, seam and no-seam, clock at/below/above completion.
rng=Random(5500343)
tables=clocks=0; seam_exact=0; odd_even_rows=0
for N in range(1,13):
    pmax=N+2
    shifts=[(p,r,s) for p in range(pmax+1) for r in range(p+1) for s in range(p+1)]
    if len(shifts)>120:
        shifts=rng.sample(shifts,120)+[(0,0,0),(N,N,0),(N,0,N),(N,1,max(0,N-1)),(N+1,N,1)]
    M=2*N+3
    for p,r,s in shifts:
        a=direct_table(N,p,r,s,M)
        for m in range(1,M+1):
            assert a.get(m,0)==exact(N,m,p,r,s)
            clocks+=1
        tables+=1
        if r+s==N:
            for m in range(max(1,p),M+1):
                assert exact(N,m,p,r,s)==(Q(m)+Q(N,2))*r*s
                seam_exact+=1
        if r+s<N:
            D=N-r-s
            if p+D<=M:
                assert a.get(p+D,0)==exact(N,p+D,p,r,s)
                odd_even_rows+=1
    assert all(exact(N,m,0,0,0)==N*m for m in range(1,M+1))

# Exact cubic ratio derivative checked on rational formal trace sequences.
# F'=−p, F''=G−(m−1)p via finite Newton recurrence, not a spectral assumption.
derivative_cases=0
for _ in range(80):
    M=13
    p=[0]+[Q(rng.randrange(-4,5),rng.randrange(1,5)) for _ in range(M)]
    c=[Q(1)]
    for m in range(1,M+1):
        c.append(-sum(p[k]*c[m-k] for k in range(1,m+1))/m)
    inv=[Q(1)]
    for m in range(1,M+1):
        inv.append(-sum(c[k]*inv[m-k] for k in range(1,m+1)))
    for m in range(1,M+1):
        der1=sum(k*c[k]*inv[m-k] for k in range(1,m+1))
        der2=sum(k*(k-1)*c[k]*inv[m-k] for k in range(2,m+1))
        G=sum(p[k]*p[m-k] for k in range(1,m))
        assert der1==-p[m] and der2==G-(m-1)*p[m]
        N=23
        assert (N+m-1)*p[m]**2+der2*p[m]==N*p[m]**2+p[m]*G
        derivative_cases+=1

# Pure ordinary feedback identities for every early/mid/high d, m>N,
# including d=m, N/2, N, and proportional sign reversal.
feedback_checks=0; opposite_sign=0
for N in range(1,120):
    for m in range(N+1,2*N+1):
        for d in range(1,2*N+1):
            u=max(0,m-d)
            q=[min(u,max(0,N-l*d)) for l in range(3)]
            F=q[0]-2*q[1]+q[2]
            FW=sum(s*v*(N+m-l*d-v) for l,(v,s) in enumerate(zip(q,(1,-2,1))))
            assert FW==m*F+q[0]*(N-q[0])
            if 2*d<=N:
                assert F==-max(0,d+N-m) and FW==d*F
            if d>N:
                assert F==q[0] and FW>=0
            if F<0<FW:
                opposite_sign+=1
            feedback_checks+=1
assert opposite_sign>0
assert (Q(5,4)*(Q(5,4)-Q(3,5)-2*(1-Q(3,5)))+
        (Q(5,4)-Q(3,5))*(1-Q(5,4)+Q(3,5)))==Q(1,25)
# Exact pair seam cancellation for arbitrary light coefficient r,s.
seam_cases=0
for N in range(1,90):
    for r in range(N+1):
        s=N-r
        for m in (1,N,2*N,7*N):
            assert phi(N,m,r,s)-(m+Q(N,2))*r*s==0
            seam_cases+=1

print(json.dumps({
 'full_reflected_shift_tables':tables,
 'clock_coefficients_exact':clocks,
 'odd_even_completion_checks':odd_even_rows,
 'exceptional_shift_seams_exact':seam_exact,
 'formal_Newton_derivative_cases':derivative_cases,
 'two_single_ordinary_feedback_cases':feedback_checks,
 'actual_kernel_sign_reversal_integer_cases':opposite_sign,
 'exact_numerator_equality_seam_cancellations':seam_cases,
 'scope':'finite exact algebra only; no native unmarked Ward or BGS evaluation'
},sort_keys=True,indent=2))
