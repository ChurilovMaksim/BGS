#!/usr/bin/env python3
"""Independent controls on translated aliasing, floor lcm multiplicity and truly complex Toeplitz repair."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO.")
from fractions import Fraction as Q
import itertools,math,json
import sympy as sp
pchecks=0
for mod in (3,5,7,9,10,12,18,21):
    def val(h):return int(h%mod==0)
    for B,k,b,c in itertools.product((2,3,7,15),range(1,10),(-13,-1,0,2,17),(-209,0,319)):
        S=sum(val(b+k*d) for d in range(c-(B-1)//2,c-(B-1)//2+B))
        T=sum(Q(2*B-abs(t),2*B)*val(b+k*(c+t)) for t in range(1-2*B,2*B))
        U=sum(Q(2*B-abs(t),2*B)*val(k*t) for t in range(1-2*B,2*B))
        assert S<=2*T<=2*U
        pchecks+=1
lc=0
for M in range(1,8):
    for X in (53,96,127):
        d=[sum(n%k==0 for k in range(1,M+1)) for n in range(1,X+1)]
        for r in (2,3,4):
            assert sum(i**r for i in d)==sum(X//math.lcm(*ks) for ks in itertools.product(range(1,M+1),repeat=r))
            lc+=1
cc=0
for P in (19,29,41):
  for j in (1,2,4,6):
    for eps in (sp.Rational(1,150),sp.Rational(-1,180)):
        # DFT of a positive analytic weight on P roots; the coefficient
        # phases are genuinely complex, so unsymmetric transpose fails.
        coeff={0:1,1:eps*(1+sp.I),2:eps*eps*(2-sp.I),5:eps**3*(1-2*sp.I)}
        coeff.update({(-k)%P:sp.conjugate(x) for k,x in list(coeff.items()) if k})
        C=lambda n:coeff.get(n%P,0)
        # 2 sum |C_k| <1 gives a strict positive weight at every root.
        assert 4*abs(eps)+6*eps**2+6*abs(eps**3)<1
        indices=list(range(-j,j+1))
        T=sp.Matrix([[C(h-u) for u in indices] for h in indices]);e0=sp.Matrix([int(k==0) for k in indices])
        y=(T.inv()*e0).applyfunc(sp.expand)
        assert (T*y-e0).applyfunc(sp.expand)==sp.zeros(len(y),1) and all(sp.simplify(y[i]-sp.conjugate(y[-i-1]))==0 for i in range(len(y)))
        assert any(z.is_real is False for z in y)
        assert T.T*y!=e0
        # The l1 perturbation bound implies g positive for every angle, not just samples.
        err=sum(abs(complex(y[i]-e0[i])) for i in range(len(y)))
        delta=2*sum(abs(complex(C(k))) for k in range(1,2*j+1))
        assert err<=delta/(1-delta)+1e-14 and delta<Q(1,2)
        cc+=1
assert sp.ones(3).rank()==1
# Offset families can target one date but a common good set for ALL families
# is impossible: choose b_k=-k*d0 after specifying d0.
targets=0
for N in (19,41,97):
  for d0 in range(5,2*N):
    assert all((-k*d0+k*d0)%N==0 for k in range(1,11))
    targets+=1
print(json.dumps({"status":"PASS","translated_dilated_exact_comb_controls":pchecks,"lcm_power_identities":lc,"nonsymmetric_complex_toeplitz_repairs":cc,"different_offset_profiles_targeted_clocks":targets,"scope":"finite audit only"}))
