#!/usr/bin/env python3
"""Finite exact raw-box Ward and complete maximal-period removal controls.
Gaussian rational toy prefix arrays and exact finite shift sums only;
no unmarked native energy or earlier-period cancellation is inferred."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from random import Random
import json
rng=Random(5500344)
ZERO=(Q(0),Q(0))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,s):return (a[0]*s,a[1]*s)
def inner(a,b):return a[0]*b[0]+a[1]*b[1]
def norm(a):return inner(a,a)
def sumc(a):
    s=ZERO
    for z in a:s=add(s,z)
    return s
def randc():return (Q(rng.randrange(-20,21),13),Q(rng.randrange(-20,21),17))

def K(a):return norm(sumc(a))
def C(a):
    N=len(a); s=sumc(a)
    b=sumc([scale(z,Q(r)-Q(N-1,2)) for r,z in enumerate(a)])
    return -2*inner(s,b)

own_cases=0; tail_cases=0
# Synthetic exact arrays with full cutoff at N. Impose I_m=0 exactly
# (the actual proof uses exponentially small I_m); also test arbitrary I_m.
for N in range(1,70):
    for m in range(N+1,2*N+1):
        for exact_imprimitive in (0,1):
            head=[randc() for _ in range(N)]
            p=sumc(head)
            I=ZERO if exact_imprimitive else randc()
            S=scale(sub(p,I),Q(1,m))
            earlier=[sub(z,S) for z in head]+[scale(S,-1)]*(m-N)
            r=sumc(earlier[:N]); c=Q(m-N,m)
            assert sumc(earlier)==I
            assert all(x==scale(S,-1) for x in earlier[N:])
            tail_cases+=1
            own=[S]*N
            assert K(own)+2*inner(sumc(own),r)+K(earlier[:N])==K(head)
            assert K(own)+2*inner(sumc(own),r)==2*N*inner(S,p)-N*N*norm(S)
            assert C(own)==0
            assert r==add(scale(p,c),scale(I,Q(N,m)))
            if exact_imprimitive:
                assert K(earlier[:N])==c*c*K(head)
                assert C(earlier[:N])==c*C(head)
            own_cases+=1

# Exact shifted identity response of raw box ideal coefficient.
shift_cases=0
for N in range(2,90):
    m=N+2
    for u in range(min(N,12)):
        for v in range(min(N,12)):
            L=N-max(u,v)
            actual=sum(N+m-1-u-v-2*j for j in range(L))
            assert actual==L*(m-min(u,v))
            shift_cases+=1

# Complete 2-single raw vector with all d<m and all high clocks.
feedback_cases=0; compare_cases=0
for N in range(1,95):
    for m in range(N+1,2*N+1):
        for d in range(1,m):
            k=m-d; s=max(N-d,0); L=min(k,N)-s
            # Integer interval formula, independent of the closed expression:
            v=[int(j<N)-int(j+d<N) for j in range(k)]
            b=[j*int(j<N)-(j+d)*int(j+d<N) for j in range(k)]
            pair=sum(z*z for z in v)
            ward=(N+m-1)*pair-2*sum(x*y for x,y in zip(v,b))
            assert pair==L and ward==L*(N+m-2*s-L)
            feedback_cases+=1
            q0=min(k,N); q1=max(N-d,0); q2=max(N-2*d,0)
            F=q0-2*q1+q2
            FW=m*F+q0*(N-q0)
            if d<N:
                a=min(d,N-d); c=max(d,N-d)
                assert F-pair==-a and FW-ward==-a*(m-c)
                assert 2*(FW-ward)-(2*m+N)*(F-pair)==a*(2*c+N)
            else:
                assert F==pair and FW==ward
            compare_cases+=1
# Exact canonical numerical lower contraction margins.
assert (1-Q(4,5))**2==Q(1,25)
assert 1-Q(4,5)**2==Q(9,25)

print(json.dumps({
 'full_own_clock_complex_exact_arrays':own_cases,
 'constant_tail_and_full_imprimitive_sum_cases':tail_cases,
 'matched_raw_pressure_shift_weight_cases':shift_cases,
 'strictly_shorter_two_single_raw_vector_cases':feedback_cases,
 'exact_raw_triangle_feedback_difference_cases':compare_cases,
 'canonical_gain_margins':['1/25','9/25'],
 'scope':'exact finite rational algebra; not physical earlier-sector cancellation'
},sort_keys=True,indent=2))
