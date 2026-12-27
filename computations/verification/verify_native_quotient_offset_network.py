#!/usr/bin/env python3
"""Finite quotient-mask controls, not a simulator of native W6 phases.
Exact subgroup/cardinality/constraint enumeration; complex Fourier numerics
check the same finite identity and norm inequality on heterogeneous carriers.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math
import cmath
import numpy as np


def add(x,y,n): return tuple((a+b)%n for a,b in zip(x,y))
def mul(c,x,n): return tuple((c*a)%n for a in x)
def subv(x,y,n): return add(x,mul(-1,y,n),n)
def dot(x,y,n): return sum(a*b for a,b in zip(x,y))%n

def subgroup_image(C, slots, n):
    groups=[tuple(range(0,n,d)) for d in slots]
    return {tuple(sum(C[j][i]*xs[j] for j in range(len(xs)))%n for i in range(len(C[0])))
            for xs in product(*groups)}

def quotient_case(n, C, steps, bases, hidden, overrides=None, seeds=2):
    r=len(C[0]); s=len(C); G=list(product(range(n),repeat=r))
    basis_groups=[subgroup_image([C[j] for j in B],[steps[j] for j in B],n) for B in bases]
    H=subgroup_image([C[j] for j in hidden],[steps[j] for j in hidden],n) if hidden else {tuple(0 for _ in range(r))}
    if overrides is not None:H=overrides
    dual=[g for g in G if all(dot(g,h,n)==0 for h in H)]
    assert len(dual)*len(H)==len(G)
    indices=[]
    for B,A in zip(bases,basis_groups):
        restriction={}
        for g in dual:
            chi=tuple(dot(g,C[j],n)%(n//steps[j]) for j in B)
            restriction[chi]=restriction.get(chi,0)+1
        idx=len(H&A);indices.append(idx)
        assert len(restriction)*idx==len(A)
        assert len(set(restriction.values()))==1
        assert all(all(dot(g,a,n)==0 for a in H&A) for g in dual)
        # Every dual restriction exactly annihilates H intersect A; index and
        # uniform cardinalities check surjectivity (not presumed independence).
    arrays=[tuple(range(0,n,d)) for d in steps]
    roots=tuple(cmath.exp(2j*math.pi*j/n) for j in range(n))
    checks=0
    for seed in range(seeds):
        rng=np.random.default_rng(1284+seed+n)
        vals=[{x:complex(int(rng.integers(-2,3)),int(rng.integers(-2,3))) for x in A} for A in arrays]
        hats=[[sum(f[x]*roots[(-u*x)%n] for x in f) for u in range(n)] for f in vals]
        L=[sum(abs(y)**2 for y in f.values())**.5 for f in vals]
        cap=[max(map(abs,a)) for a in hats]
        bound=math.sqrt(indices[0]*indices[1])*math.prod(L[j] for B in bases for j in B)*math.prod(cap[j] for j in range(s) if j not in bases[0]+bases[1])
        for eta in [tuple(0 for _ in range(r)),tuple(1%n for _ in range(r))]:
            direct=0j
            for xs in product(*arrays):
                y=tuple(sum(C[j][i]*xs[j] for j in range(s))%n for i in range(r))
                if subv(y,eta,n) in H:direct+=math.prod(vals[j][x] for j,x in enumerate(xs))
            fourier=sum(roots[dot(g,eta,n)]*math.prod(hats[j][dot(g,C[j],n)] for j in range(s)) for g in dual)/len(dual)
            assert abs(direct-fourier)<1e-8*(1+abs(direct))
            assert abs(direct)<=bound+1e-8
            checks+=1
    return checks,tuple(indices),len(H)


def matmul(A,B,n):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%n for j in range(2)) for i in range(2))
def matvec(A,x,n):return tuple(sum(A[i][k]*x[k] for k in range(2))%n for i in range(2))
def powL(m,n):
    A=((1,0),(0,1));L=((3,-4),(-2,3))
    for _ in range(m):A=matmul(A,L,n)
    return A

def Bmat(ms,n):
    B=((1,0),(0,1))
    for m in ms:
        A=powL(m,n);A=tuple(tuple((A[i][j]-(i==j))%n for j in range(2)) for i in range(2));B=matmul(B,A,n)
    return B

def fixed(m,n):return [x for x in product(range(n),repeat=2) if matvec(powL(m,n),x,n)==x]
def Dm(m):
    a,b=2,6
    for _ in range(m): a,b=b,6*b-a
    return a-2

def toral_case(n,ms):
    # r=1, disjoint bases slots0,1, hide 2,3; test the *actual integer L*
    # fixed subgroups on a finite torus grid (these need not exhaust G_m).
    cs=(1,-1,2,-3);visible=(0,1);hidden=(2,3);s=len(ms)
    groups=[fixed(m,n) for m in ms];zero=(0,0)
    K={add(mul(cs[2],x,n),mul(cs[3],y,n),n) for x,y in product(groups[2],groups[3])}
    basis=[{mul(cs[j],x,n) for x in groups[j]} for j in visible]
    kern=[];possible=[]
    for ell in hidden:
        B=Bmat([math.gcd(ms[ell],ms[u]) for u in range(s) if u!=ell],n)
        admissible={x for x in groups[ell] if mul(cs[ell],matvec(B,x,n),n)==zero}
        det_bound=cs[ell]**2*math.prod(Dm(math.gcd(ms[ell],ms[u])) for u in range(s) if u!=ell)
        assert len(admissible)<=det_bound
        possible.append(admissible)
    tuples=list(product(groups[2],groups[3]))
    for A in basis+[ {zero} ]:
        feasible=[(x,y) for x,y in tuples if add(mul(cs[2],x,n),mul(cs[3],y,n),n) in A]
        assert all(x in possible[0] and y in possible[1] for x,y in feasible)
        assert len(K&A)<=len(feasible)<=len(possible[0])*len(possible[1])
    kernel_count=sum(add(mul(cs[2],x,n),mul(cs[3],y,n),n)==zero for x,y in tuples)
    assert len(K)*kernel_count==len(tuples)
    checks=0
    for eta in [zero,(1%n,0),(0,1%n)]:
        target={add(eta,h,n) for h in K}
        feasible=[(x,y) for x,y in product(groups[0],groups[1]) if add(mul(cs[0],x,n),mul(cs[1],y,n),n) in target]
        for j in visible:
            R=Bmat([math.gcd(ms[j],ms[u]) for u in range(s) if u!=j],n)
            images={mul(cs[j],matvec(R,z[j],n),n) for z in feasible}
            assert len(images)<=1
            det_bound=cs[j]**2*math.prod(Dm(math.gcd(ms[j],ms[u])) for u in range(s) if u!=j)
            assert len({z[j] for z in feasible})<=det_bound
            checks+=1
    return checks,len(K),kernel_count

if __name__=='__main__':
    cases=[]
    C=[(1,0),(0,1),(1,1),(0,1),(2,1)];B=((0,1),(2,3))
    for n,steps in [(4,(1,1,2,1,1)),(6,(2,1,3,2,1)),(6,(3,2,1,3,2))]:
        cases.append(quotient_case(n,C,steps,B,(4,)))
        cases.append(quotient_case(n,C,steps,B,(),{(x,0) for x in range(n)}))
    cases.append(quotient_case(30,[(1,),(1,),(1,)],(15,10,6),((0,),(1,)),(2,)))
    assert cases[-1][1:]==((1,1),5) # full hidden quotient with zero basis intersections
    tc=[]
    for n in (3,5,7,9,11,13,16):
        for ms in ((1,2,3,4),(2,3,4,5),(3,3,6,9),(4,6,10,14)):
            tc.append(toral_case(n,ms))
    print({'quotient_fourier_cases':sum(c[0] for c in cases),'restriction_indices':[(x[1],x[2]) for x in cases],
           'toral_coset_fibre_checks':sum(x[0] for x in tc),'grid_cases':len(tc),
           'grid_hidden_sizes':sorted(set(x[1] for x in tc)),'status':'PASS'})
