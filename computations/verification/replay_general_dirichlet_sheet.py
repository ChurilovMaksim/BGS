#!/usr/bin/env python3
"""Exact modular cat covariance, rational Dirichlet lifts and arbitrary sheet twists."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random
import json

CATS = [(2,1,1,1),(3,2,4,3),(3,-2,-4,3),(3,-4,-2,3),
        (1,1,3,4),(3,1,5,2),(4,7,1,2),(4,-7,-1,2),
        (7,4,5,3),(3,8,1,3),(3,2,7,5)]

def check(ok, text):
    if not ok: raise ArithmeticError(text)

def recurrence(trace, l):
    u=[0,1]
    while len(u)<=l:
        u.append(trace*u[-1]-u[-2])
    return u

def phase(n,t,x,y):
    a,b,c,d=t
    return pow(2*c,-1,n)*(-a*x*x+2*x*y-d*y*y)

def covariance():
    rows=[]
    for t in CATS:
        a,b,c,d=t
        check(a*d-b*c==1 and a+d>2,'cat determinant/trace')
        for n in (3,5,7,9,11,15):
            if gcd(c,n)!=1: continue
            h=pow(2,-1,n);cts=0
            for k,z,x,y in product(range(n),repeat=4):
                K,Z=a*k+b*z,c*k+d*z
                left=phase(n,t,x,y-z)+k*(y-h*z)
                right=phase(n,t,x+Z,y)+K*(x+h*Z)
                check((left-right)%n==0,'exact modular Egorov chirp')
                cts+=1
            rows.append((t,n,cts))
    return rows

def from_dirichlet(T, A, B, H):
    tr=T[0]+T[-1];l=len(H)-1
    u=recurrence(tr,l)
    x1=Q(u[l-1]*A+B+sum(u[l-i]*H[i] for i in range(1,l)),u[l])
    dif=[Q(A),x1]
    for i in range(1,l):
        dif.append(tr*dif[-1]-dif[-2]-H[i])
    check(dif[-1]==B,'general Dirichlet endpoint shooting')
    return dif

def test_forced_register():
    rng=Random(519138343)
    counts=dict(integer_sector=0,fractional_sectors=0,local_ward=0,
                exact_twist_equalities=0,principal_character_equalities=0,
                endpoint_rectangles=0)
    for T in CATS:
        a,b,c,d=T; tr=a+d; q0=abs(c)
        for N in (3,7,9,13,31):
            if gcd(c,N)!=1: continue
            ci=pow(c,-1,N)
            for _ in range(110):
                l=rng.randint(2,38)
                p,v=[0],[0]
                K=[Q(rng.randint(-N,N),c)];C=[rng.randint(1-N,N-1)]
                for j in range(1,l+1):
                    p.append(rng.randint(-4,4));v.append(rng.randint(-6,6))
                    y=a*K[-1]+b*C[-1]+p[j]
                    z=c*K[-1]+d*C[-1]+v[j]
                    check(z.denominator==1 and (c*y).denominator==1,'sheet lattice')
                    K.append(y);C.append(int(z))
                # Both endpoints may be any integers in the algebraic identity.
                # Large artificial values exercise exact lifts beyond a centered box.
                D=list(map(lambda x:-x,C));A,B=D[0],D[-1]
                H=[0]+[c*p[i]-a*v[i]+v[i+1] for i in range(1,l)]+[0]
                F=from_dirichlet(T,A,B,H)
                check(F==D,'recover exact principal lift from Ward forces')
                u=recurrence(tr,l)
                beta=[Q(0)]+[Q(u[l-i],u[l]) for i in range(1,l)]+[Q(0)]
                kk0=int(c*K[0]);register=kk0%q0
                counts['integer_sector' if register==0 else 'fractional_sectors']+=1
                counts['endpoint_rectangles']+=1
                for j in range(1,l+1):
                    kk=int(c*K[j]);pk=int(c*K[j-1])
                    check((kk-a*pk)%q0==0,'integer register dynamics')
                    k_now=kk*ci%N;k_before=pk*ci%N
                    check((k_now-a*k_before-b*C[j-1]-p[j])%N==0,'modular first component')
                    check((C[j]-c*k_before-d*C[j-1]-v[j])%N==0,'modular second component')
                    if j<l: check(tr*D[j]-D[j-1]-D[j+1]==H[j],'exact local Ward force')
                    counts['local_ward']+=1
                Kalpha=(d-beta[1])*A-Q(B,u[l])-sum(beta[i]*H[i] for i in range(1,l))-v[1]
                check(Kalpha==kk0,'entrance register formula')
                kick_twist=sum(-c*beta[j]*p[j]+(a*beta[j]-beta[j-1]-(j==1))*v[j] for j in range(1,l+1))
                for s in range(q0):
                    turns=Q(s,q0)*((d-beta[1])*A-Q(B,u[l])+kick_twist)
                    check((turns-Q(s*register,q0)).denominator==1,'exact shifted-symbol register multiplier')
                    counts['exact_twist_equalities']+=1
                for q in (0,1,-1,106719):
                    t=[q*x for x in beta]
                    turns=(q*(D[1]%N)-t[1]*A-t[l-1]*B-sum(t[i]*H[i] for i in range(1,l)))/N
                    check(turns.denominator==1,'principal cyclic character')
                    counts['principal_character_equalities']+=1
    return counts

if __name__=='__main__':
    rows=covariance()
    print(json.dumps(dict(scope='exact finite covariance, forced Dirichlet lifts, mod-c sheet dynamics and separable character formulas only',
                          cat_variants=len(CATS),covariance_cases=len(rows),
                          modular_matrix_entries=sum(x[2] for x in rows),register=test_forced_register()),indent=2))
