#!/usr/bin/env python3
"""Exact protected first-order block and literal Taylor tail at N=7^4.
No SymPy/mpmath/NumPy or repository import. Use native chart convention and
ordered-product projection formula as mathematical inputs; independently
check the finite kernel and commutator multiplier, not an asymptotic theorem.
"""
from collections import defaultdict,Counter
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
import argparse,json,hashlib

def check(b,label):
    if not b:raise ArithmeticError(label)

ap=argparse.ArgumentParser();ap.add_argument('--magnus',type=Path,required=True);ap.add_argument('--negative-control',action='store_true');args=ap.parse_args()
N,T,j=7**4,3*7**3,2 if args.negative_control else 99;L=3*N;q=N//7
check(L%T==0,'common conductor');d=next(x for x in range(3,N,7) if x*x%N==2);u=(3+2*d)%N
check(pow(u,T,N)==1 and pow(u,T//7,N)!=1 and pow(u,T//3,N)!=1,'exact period')
seen=set();orbits=[]
for a in range(N):
    if a in seen:continue
    o=[];x=a
    while x not in seen:o.append(x);seen.add(x);x=x*u%N
    check(x==a,'cycle closes');orbits.append(o)
units=[o for o in orbits if len(o)==T];check(len(units)==2 and len(seen)==N,'unit orbit count')
check(all(j%(T//len(o))!=0 for o in orbits if len(o)!=T),'no shorter orbit carries this phase')

def coeff(a,b):
    r=lambda k:{0:4,1:2,6:-1,7:-2,8:-1}.get(abs(k),0)
    if a==0:return 2000*(abs(b)==7)+100*r(b)-400*(b==0),5*(r(b+1)-r(b-1))
    return -3*r(b),-4*a*r(b)
G={(a,b):coeff(a,b) for a in (-1,0,1) for b in range(-9,10) if coeff(a,b)!=(0,0)}
check(len(G)==32 and all(G[-a,-b]==(x,-y) for (a,b),(x,y) in G.items()),'Hermitian symbol')

# Unnormalized numerator for each of four finite Fourier block entries.
# Common divisor 4000*T positive; only cancellation matters.
inv2=pow(2,-1,N);inv2d=pow(2*d,-1,N);inv3=pow(3,-1,N);invN=pow(N,-1,3)
indices=[{x:r for r,x in enumerate(o)} for o in units];counts=[]
for target in indices:
    for source in units:
        raw=defaultdict(lambda:[0,0]);count=0
        for r,k in enumerate(source):
            for (a0,b0),(cr,ci) in G.items():
                a=(a0+d*b0)%N;b=(d*b0-a0)*inv2d%N
                m=(k-a)%N
                s=target.get(m)
                if s is None:continue
                e=(j*(r-s)*(L//T)+b*(m+a*inv2)*(L//N))%L
                row=raw[e];row[0]+=cr;row[1]+=ci;count+=1
        reduced=defaultdict(lambda:[0,0]);support=0
        for e,(cr,ci) in raw.items():
            if cr==ci==0:continue
            support+=1
            a=e*inv3%N;b=e*invN%3
            check((3*a+N*b-e)%L==0,'CRT root representation')
            # Phi_7^4 = sum_{t=0}^6 x^(t*7^3); Phi_3 = 1+y+y^2.
            aa=[(a,1)] if a<6*q else [(a%q+t*q,-1) for t in range(6)]
            bb=[(b,1)] if b<2 else [(0,-1),(1,-1)]
            for x,s in aa:
                for y,t in bb:
                    z=reduced[x,y];z[0]+=s*t*cr;z[1]+=s*t*ci
        rem={k:v for k,v in reduced.items() if v!=[0,0]}
        counts.append({'coherent_terms':count,'raw_nonzero_coefficients':support,'reduced_nonzero_coefficients':len(rem)})
        check(not rem,('nonzero first-order compression',j,len(rem),next(iter(rem.items()),None)))
# Check exact finite-geometric identity after multiplying by 1-z and reducing z^T=1.
coeffs=[0]*T
for k in range(1,T):coeffs[-k%T]+=T-k;coeffs[k]-=T-k
multiplied=[coeffs[k]-coeffs[(k-1)%T]+T*int(k in (0,1)) for k in range(T)]
check(set(multiplied)=={2},'geometric identity modulo sum of nontrivial roots')
# Exact upper Wiener norm from Gaussian-integer coefficients, all Weyl modes unitary.
scale=10**20
wiener=F(sum((isqrt((x*x+y*y)*scale**2)+(isqrt((x*x+y*y)*scale**2)**2<(x*x+y*y)*scale**2)) for x,y in G.values()),4000*scale)
check(wiener<F(2),'Wiener norm <2')
# Fresh independently enclosed Magnus K matrix; tail uses only exact rational arithmetic.
raw=args.magnus.read_bytes()
# The caller must execute the independent Magnus producer; this digest binds
# its deterministic exact receipt, rather than accepting merely plausible JSON.
expected_receipt='0f9c21a8e71853e1a87af6b9e930547b1e47e6bedf9720d49237f2a9095d241f'
check(hashlib.sha256(raw).hexdigest()==expected_receipt,'bound receipt exact digest')
magnus=json.loads(raw);check(magnus['status']=='PASS' and (magnus['N'],magnus['T'],magnus['j'])==(N,T,j),'bound receipt identity')
Klo,Khi=map(F,magnus['gershgorin']);check(F(-277,1000)<Klo<Khi<F(-264,1000),'strict negative Hermitian block')
tau=F(1,10**80);x=2*N*T*tau
check(0<x<1 and 2*N*T<5000000,'literal Taylor variable')
# exp(x) <= 1/(1-x) for 0<=x<1, so tail after quadratic bounded by x^3/(6(1-x)).
tail=x**3/(6*(1-x));check(tail<F(5,10**221),'strict cubic tail')
scale=F(tau*tau*N*N*T,2);lo=scale*Klo-tail;hi=scale*Khi+tail
check(F(-1,10**151)<lo<hi<F(-1,10**152),'literal all-vector imaginary diagonal interval')
print(json.dumps({'status':'PASS','N':N,'T':T,'j':j,'primitive_unit_orbits':2,'projection_entries':counts,'total_coherent_terms':sum(x['coherent_terms'] for x in counts),'reduction':'exact two coprime cyclotomic relations: Phi_(7^4), Phi_3; sufficient to establish both real and imaginary zero','geometric_identity_coeffs':len(multiplied),'wiener_upper':str(wiener),'magnus_receipt_sha256':hashlib.sha256(raw).hexdigest(),'tail_upper':str(tail),'physical_imag_interval':[str(lo),str(hi)],'scope':'finite literal protected block; native Weyl chart and ordering convention retained; not full spectrum or asymptotic'},indent=2))
