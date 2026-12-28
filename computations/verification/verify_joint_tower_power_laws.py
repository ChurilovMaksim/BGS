#!/usr/bin/env python3
"""Exact finite simultaneous Lie-coordinate and power-map tests for true-grid and Haar-reference interfaces."""
if not __debug__:raise RuntimeError("fail closed: run without -O")
from itertools import product, permutations
from collections import Counter
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json, hashlib, sys
ct=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    ct[s]+=1
def mul(A,B):
    n=len(A)
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)) for i in range(n))
def add(A,B,c=1):return tuple(tuple(a+c*b for a,b in zip(u,v)) for u,v in zip(A,B))
def idn(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def zero(n):return tuple((0,)*n for _ in range(n))
def powm(A,p):
    X=idn(len(A))
    for j in range(p):X=mul(X,A)
    return X
def bracket(A,B):return add(mul(A,B),mul(B,A),-1)
def flat(As):return [F(z) for A in As for row in A for z in row]
def gens(ns):
    x=tuple(tuple(tuple(int(j==i+1) for j in range(n)) for i in range(n)) for n in ns)
    y=tuple(tuple(tuple((2**(j+2)+j+1) if i==j+1 else 0 for j in range(n)) for i in range(n)) for n in ns)
    return x,y
def closedim(ns):
    B={};words=[];X,Y=gens(ns)
    def accept(a):
        row=flat(a)
        for k,r in sorted(B.items()):
            v=row[k]
            if v:row=[z-v*u for z,u in zip(row,r)]
        k=next((k for k,u in enumerate(row) if u),None)
        if k is None:return
        z=row[k];B[k]=[v/z for v in row];words.append(a)
    accept(X);accept(Y);j=0
    while j<len(words):
        a=words[j];j+=1
        for g in (X,Y):accept(tuple(bracket(u,v) for u,v in zip(a,g)))
    return len(B)
for ns in ((2,),(3,),(4,),(2,3),(3,4),(2,3,4),(2,4,3)):
    ck(closedim(ns)==sum(n*n-1 for n in ns),"common_two_generators_full_subdirect_distinct_simple_Lie_types")
for ns in ((2,2),(3,3),(2,3,2)):
    ck(closedim(ns)==sum(n*n-1 for n in set(ns))<sum(n*n-1 for n in ns),"identical_factor_diagonal_joining_negative")
# Structural budget of actual arithmetic levels and tiling floor effect.
for h in range(1,21):
    levels=[41**j for j in range(1,h+1)]
    for J in (levels,levels[::2],levels[max(0,h-4):]):
        if not J:continue
        M=max(J)
        ck(1680*sum(n*n for n in J)<=1681*M*M,"actual_joint_tower_squared_dimension_geometric_budget")
for R in range(1,65):
    for r in range(1,R+1):
        m,n=2*R+1,2*r+1;b=m//n
        ck((b*n)**2*4>=m*m,"same_winding_box_smaller_tile_fraction")
def sg(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def cdict(n):
    if n==0:return {():F(1)}
    ps=[(p,sg(p)) for p in permutations(range(n))];c=Counter()
    for p,a in ps:
        for q,b in ps:c[tuple(x-y for x,y in zip(p,q))]+=a*b
    return {a:F(v,factorial(n)) for a,v in c.items() if v}
cd=[cdict(n) for n in range(0,6)]
# Compare the entire normalized CUE Vandermonde Laurent polynomial at p-divisible modes
# against independent smaller block densities, after randomizing their output labels.
for n in range(2,6):
    ps=list(permutations(range(n)))
    for p in range(1,n+4):
        blocks=[len(range(i,n,p)) for i in range(min(n,p))]
        ck(sum(blocks)==n and max(blocks)-min(blocks)<=1,"Rains_residue_block_exact_sizes")
        if p>=n:ck(blocks==[1]*n,"iid_phase_threshold_nonempty_blocks")
        rad=(n-1)//p
        modes=product(range(-rad,rad+1),repeat=n) if p!=1 else cd[n].keys()
        for a in modes:
            if sum(a):continue
            true=cd[n].get(tuple(p*v for v in a),0)
            if p==1:ref=cd[n].get(a,0)
            else:
                ref=F(0)
                for perm in ps:
                    i=0;z=F(1)
                    for d in blocks:
                        z*=cd[d].get(tuple(a[k] for k in perm[i:i+d]),0);i+=d
                        if not z:break
                    ref+=z
                ref/=len(ps)
            ck(ref==true,"full_labeled_powered_Vandermonde_equals_independent_block_law")
        for j in range(1,2*n+1):
            v=cd[n].get((j*p,-j*p)+(0,)*(n-2),0)
            ck(n+n*(n-1)*v==min(n,j*p),"exact_CUE_powered_form_factor")
        for j in range(2,6):
            w=[F(d,n) for d in blocks]
            dist=sum(__import__('math').prod(w[i] for i in a) for a in permutations(range(len(w)),j))
            ck(dist>=1-j*(j-1)*max(w)/2 and dist<=1,"reference_distinct_block_factorial_lower")
# B is the actual bare twist operator; test geometric identity even with nonprimitive inherited roots.
B=((3,2),(4,3));I=idn(2)
for m in range(1,9):
    T=powm(B,m);cm=add(T,I,-1)
    for p in range(1,9):
        S=zero(2);u=I
        for _ in range(p):S=add(S,u);u=mul(u,T)
        cpm=add(powm(B,p*m),I,-1)
        ck(mul(S,cm)==cpm,"literal_B_inherited_grid_exact_integer_relation")
        dm=abs(cm[0][0]*cm[1][1]-cm[0][1]*cm[1][0]);dt=abs(cpm[0][0]*cpm[1][1]-cpm[0][1]*cpm[1][0])
        ck(dt%dm==0 and (p==1 or dt>dm),"true_periodic_grid_inclusion_not_same_fresh_grid")
root=Path(__file__).resolve().parents[2]
paths=[Path(sys.argv[j]) if len(sys.argv)>j else root/s for j,s in enumerate(('mathematics/fixed-map/native_single_twist_all_level_independent_whole_cue_spectra.md', 'mathematics/fixed-map/native_inherited_return_grids_sine_superposition_and_poisson_power_laws.md'),1)]
for path,expected in zip(paths,('fad43f2bf3f9312b79fc73948bd30b650b2688a79363e0bbf28be8510cfff4e6', '0931de623b1629cead1e4db177dad402106557956f4e5dbbe881f3bccad9bbce')):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise RuntimeError('Invalid exact proof source: '+path.name)
print(json.dumps({"scope":"genuine exact B and numerical size arithmetic plus Lie/finite Haar identities, not a simulation of the actual asymptotic ensemble or Lean proof of analytic coupling","sources":[hashlib.sha256(z.read_bytes()).hexdigest() for z in paths],"counts":dict(sorted(ct.items()))},sort_keys=True,indent=2))
