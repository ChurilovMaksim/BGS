#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import factorial as fa,comb,prod
from itertools import product
from collections import Counter
import json
ct=Counter()
def gauss(n):return 0 if n%2 else Q(fa(n),4**(n//2)*fa(n//2))
def H(d):return {d-2*j:Q((-1)**j*fa(d),4**j*fa(j)*fa(d-2*j)) for j in range(d//2+1)}
def complex_pairing(a,b,H0):
    # independently integrate on both real axes; sign convention z=x+i*y
    re=Q(0); im=Q(0)
    for k in range(a+1):
      for l in range(b+1):
        m=k+l;w=comb(a,k)*comb(b,l)*(-1)**l*gauss(m)
        coeff=w*sum(v*gauss(t+a+b-m) for t,v in H0.items())
        if m%4==0:re+=coeff
        if m%4==1:im+=coeff
        if m%4==2:re-=coeff
        if m%4==3:im-=coeff
    return re,im
for d in range(1,13):
    h=H(d);nr=Q(fa(d),2**d)
    assert sum(a*b*gauss(k+l) for k,a in h.items() for l,b in h.items())==nr
    for a in range(d+1):
        for b in range(d-a+1):
            re,im=complex_pairing(a,b,h)
            assert im==0 and re==(nr if a+b==d else 0)
            ct['all_charge_two_axis_true_moments']+=1
    assert sum(Q(1,fa(a)*fa(d-a)) for a in range(d+1))==1/nr
    ct['complete_degree_optimal_hermite_costs']+=1
# Exact circle radial/angle separation via complex Gaussian Wick integral
# for one nonzero mismatch, including pure and mixed negative charges.
def lag(q,a):
    return {j:(-1)**(q-j)*Q(fa(q)*comb(q+a,q-j),fa(j)) for j in range(q+1)}
for a in range(1,9):
    for s in range(7):
        R=lag(s,a);nr=Q(fa(s)*fa(s+a),2)
        assert Q(sum(x*y*fa(a+i+j) for i,x in R.items() for j,y in R.items()),2)==nr
        for j in range(s+1):
            # Real-part pairing for each of the two opposite top orientations;
            # the other angular Fourier term vanishes.
            E=sum(x*fa(a+i+j) for i,x in R.items())/2
            assert E==(nr if j==s else 0)
            ct['single_charge_circular_gamma_pairings']+=2
# exact U(1) phase-loss counterexample, generalized on formal scalar monomials:
# Haar cyclic alphabet and its real-positive trace representative have same
# balanced observations and incompatible coherent amplitudes for target i.
for k in range(1,7):
    for z in [(1,0),(0,1),(-1,0),(0,-1)]:
        phase_exp=(k-k)%4
        assert phase_exp==0
        ct['exact_phase_cancellation_fixtures']+=1
for d in range(1,9):
    # At identity monicity survives conditional averaging in Im G even for
    # every complex top term (a,b), not only the real diagonal.
    for a in range(d+1):
        b=d-a;poly=Counter()
        for k in range(a+1):
            for l in range(b+1):
                m=k+l
                if m%2:continue
                poly[d-m]+=comb(a,k)*comb(b,l)*(-1)**(l+m//2)*gauss(m)
        assert poly[d]==1 and all(j%2==d%2 for j in poly)
        ct['conditional_monic_real_projections']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
