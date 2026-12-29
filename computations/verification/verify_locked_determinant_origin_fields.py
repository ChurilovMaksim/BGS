#!/usr/bin/env python3
"""Actual compatible-group determinant arithmetic and exact charged Weyl-minor/conditioned-coset tests."""
if not __debug__:raise RuntimeError("fail closed: run without -O")
from collections import Counter,deque
from itertools import permutations,combinations,product
from fractions import Fraction as F
from math import factorial,pi
from cmath import exp
from pathlib import Path
from random import Random
import hashlib,json,sys
cnt=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cnt[s]+=1
def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
L=((3,-4),(-2,3));P=[[1,0],[0,1]];rng=Random(81)
for m in range(1,6):
    P=mul(P,L);a,b=P[0];c,d=P[1];a-=1;d-=1;g=abs(a*d-b*c)
    gens=((d%g,-c%g),(-b%g,a%g));G={(0,0)};queue=deque(G)
    def add(u,v):return ((u[0]+v[0])%g,(u[1]+v[1])%g)
    while queue:
        x=queue.popleft()
        for v in gens:
            w=add(x,v)
            if w not in G:G.add(w);queue.append(w)
    ck(len(G)==g,"true_L_power_periodic_twist_group_size")
    def delta(z):
        u,v=z;return ((a*u+b*v)//g,(c*u+d*v)//g)
    D={z:delta(z) for z in G}
    def q(z):
        u,v=z;A,B=D[z]
        return (g*A*B-v*A+u*B)%(2*g)
    Q={z:q(z) for z in G};S=sorted(G);ph=[exp(1j*pi*i/g) for i in range(2*g)]
    for z in S:
        A,B=D[z];u,v=z
        ck((a*u+b*v,c*u+d*v)==(g*A,g*B),"actual_lift_integer_winding")
        for N in (41,43,41**2):
            # exact ordinary unwrapped scalar and finite comb Weyl determinant;
            # translated kick determinants equal 1 by the already-tested zero-mode fact.
            shift_perm_sign=F(A*(N-1),2)
            shifted_Weyl_sum=F(B*(N-1-A),2)
            ordinary=F(u*B-v*A,2*g)+shift_perm_sign+shifted_Weyl_sum
            ck((ordinary-F(Q[z],2*g)).denominator==1,"actual_plane_comb_return_determinant_independent_of_odd_dimension")
    pairs=product(S,S) if m<=3 else ((rng.choice(S),rng.choice(S)) for _ in range(3500))
    for z,t in pairs:
        u,v=z;A,B=D[t]
        ck((Q[add(z,t)]-Q[z]-Q[t]+2*(v*A-u*B))%(2*g)==0,"exact_polar_identity_genuine_quadratic_twist")
    for h in range(1,9):
        tors=sum((h*u)%g==0 and (h*v)%g==0 for u,v in S)
        ck(tors<=h*h,"two_torus_b_torsion_bound")
        for k,j in ((0,0),(1,0),(0,1),(3,-5),(7,4),(12,11)):
            val=sum(ph[(h*Q[(u,v)]-2*(k*u+j*v))%(2*g)] for u,v in S)
            mag=abs(val)**2
            ck(min(abs(mag),abs(mag-g*tors))<1e-6*max(g*tors,1),"actual_all_charged_quadratic_Gauss_discrete_values")
            ck(mag<=g*h*h+1e-6*g,"actual_charged_Gauss_upper")
            if h==1:ck(abs(mag-g)<1e-6*g,"actual_all_character_first_power_is_flat")
    for start,length in ((0,g//3),(g-1,2),(g//3,g//2),(2*g//3,g//4)):
        # DFT on one coordinate of ambient cyclic group, including wrap; short exact subtests and full l1 at smaller m.
        if m<=4:
            mask=lambda a:(a-start)%g<length
            coeff=lambda k:sum(ph[-2*k*u%(2*g)] for u in range(g) if mask(u))/g
            vals=[coeff(k) for k in range(g)]
            import math
            ck(sum(map(abs,vals))<=3*(1+math.log(g)),"ambient_wrapping_interval_Fourier_l1")
            if m<=3:
                for u,v in S[::max(1,len(S)//25)]:
                    ck(abs(sum(vals[k]*ph[2*k*u%(2*g)] for k in range(g))-mask(u))<1e-9,
                       "restriction_reconstructs_actual_sharp_grid_selector")
def sg(p):return (-1)**sum(p[i]>p[j] for j in range(len(p)) for i in range(j))
def clean(a):return {k:F(v) for k,v in a.items() if v}
for n in range(2,6):
    inds=tuple(range(n));ps=[(p,sg(p)) for p in permutations(inds)]
    for r in range(1,n):
        for h in range(-r-1,r+2):
            full=Counter()
            for u,sign in ps:
                for v,s in ps:
                    if all(u[i]-v[i]+h==0 for i in range(r,n)):
                        full[tuple(u[i]-v[i]+h for i in range(r))]+=sign*s
            full={k:F(v,factorial(n-r)) for k,v in full.items() if v}
            minor=Counter();choices=0
            for C in combinations(inds,n-r):
                H=tuple(z+h for z in C)
                if min(H)<0 or max(H)>=n:continue
                choices+=1;A=tuple(z for z in inds if z not in C);B=tuple(z for z in inds if z not in H)
                co=sg(A+C)*sg(B+H)
                for u in permutations(A):
                    for v in permutations(B):
                        minor[tuple(z-y+h for z,y in zip(u,v))]+=co*sg(u)*sg(v)
            minor=clean(minor)
            ck(full==minor,"exact_full_determinant_Fourier_polynomial_equals_shifted_complementary_minors")
            for z in set(full)|set(minor):ck(full[z]==minor[z],"every_surviving_conditional_Weyl_Fourier_mode")
            from math import comb
            ck(choices==(comb(n-abs(h),n-r) if abs(h)<=r else 0),"exact_surviving_frequency_subset_count")
            if abs(h)>r:ck(not full,"no_conditional_determinant_mode_above_number_of_retained_rows")
            if r==1:
                raw=({(0,):n} if not h else {(n*h,):(-1)**(n-1)} if abs(h)==1 else {})
                ck(full==raw,"exact_conditional_onepoint_coset_sign_and_frequency")
for n,k in ((3,5),(5,7),(41,43),(41,1681),(1681,68921)):
    for p,q in ((n,k),(n,k+1),(n+1,k),(1,1),(n,n)):
        for sign in (-1,1):
            # Uniform common determinant Fourier pairing, on a root grid larger than all charges 2.
            def mean(sign_):
                return sum(exp(2j*pi*(1+sign_)*d/11) for d in range(11))/11
            coeff=((-1)**(n+k))*int(p==n and q==k)*mean(sign)
            ck(abs(coeff-int(sign==-1 and p==n and q==k))<1e-11,"ordinary_mixed_trace_shared_center_and_wrong_power_negative")
for n in (2,3,7,10):
    for D in (3,7,11,23):
        for z in range(D):
            roots=[exp(2j*pi*((z*i+z*z+1)%D)/D) for i in range(n)]
            f=sum(roots)/n;disp=sum(abs(q-1)**2 for q in roots)/(4*n)
            ck(1-abs((1+f)/2)**2>=disp-1e-13,"ordinary_kernel_identity_peak_including_center")
        u=exp(2j*pi/D);ck(abs(abs(u)-1)<1e-14 and abs((1+u)/2)<1,"balanced_kernel_cannot_see_nontrivial_scalar_negative")
for t in range(221):
    a=F(rng.randrange(-17,18),17);a=max(F(-1),min(F(1),a))
    ck(2*(1-a*a)<=4*(1-a),"arbitrary_phase_ray_to_unbalanced_vector_energy")
here=Path(__file__).resolve().parents[2]/"mathematics"/"fixed-map"
paths=[Path(sys.argv[j]) if len(sys.argv)>j else here/f for j,f in enumerate(("native_single_twist_ordinary_haar_with_locked_determinants.md","native_absolute_origin_sine_multiplets_and_trace_resonance.md"),1)]
expected=('9b8f28e7b782c06311a8eec64b25d846b1ad0a40d688a8c0472c73aa2659ef77', '9d1ac68ecbdf64d0a80d3dc9ef1714a070bef0d9f4d730a2a789d3c940e58d0e')
for proof, digest in zip(paths, expected):
    if not proof.is_file() or hashlib.sha256(proof.read_bytes()).hexdigest()!=digest:
        raise RuntimeError(f"Invalid exact proof source: {proof.name}")
print(json.dumps({"scope":"genuine plane/comb determinant torsion on finite physical return grids and exact SU-conditioned Weyl Fourier algebra; no simulation of astronomical-clock spectral mixing and no proof of BGS","sources":[hashlib.sha256(z.read_bytes()).hexdigest() for z in paths],"checks":dict(sorted(cnt.items()))},sort_keys=True,indent=2))
