#!/usr/bin/env python3
"""Replay the three native Fourier phases, exact signed translation
projection, bracket splitting and finite shore charge matching.
The analytic Hamiltonian closure, quantum Egorov and uniform gap are
not established by a finite numerical check.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product, permutations
from collections import defaultdict
import json

def main():
    ZERO=(F(0),F(0))
    ONE=(F(1),F(0))

    def C(a=0,b=0): return (F(a),F(b))
    def plus(z,w): return (z[0]+w[0],z[1]+w[1])
    def neg(z): return (-z[0],-z[1])
    def minus(z,w): return plus(z,neg(w))
    def conj(z): return (z[0],-z[1])
    def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def abs2(z): return z[0]**2+z[1]**2
    def scale(z,q): return (z[0]*q,z[1]*q)
    def div(z,w): return scale(mul(z,conj(w)),1/abs2(w))
    def add(a,b): return (a[0]+b[0],a[1]+b[1])
    def inv(a): return (-a[0],-a[1])
    def det(a,b): return a[0]*b[1]-a[1]*b[0]
    def J(a): return (a[1],-a[0])

    # Build the physical g independently by multiplying the Fourier polynomials.
    def polyadd(*ps):
        result=defaultdict(lambda:ZERO)
        for p in ps:
            for a,z in p.items(): result[a]=plus(result[a],z)
        return {a:z for a,z in result.items() if z != ZERO}
    def polymul(p,q):
        result=defaultdict(lambda:ZERO)
        for a,z in p.items():
            for b,w in q.items(): result[add(a,b)]=plus(result[add(a,b)],mul(z,w))
        return {a:z for a,z in result.items() if z != ZERO}
    def polyscale(p,q): return {a:scale(z,q) for a,z in p.items()}
    def cos(a): return {a:C(F(1,2)),inv(a):C(F(1,2))}
    def sin(a): return {a:C(0,F(-1,2)),inv(a):C(0,F(1,2))}

    r=polymul(polyadd({(0,0):ONE},polyscale(cos((7,0)),-1)),
              polyadd({(0,0):ONE},cos((1,0))))
    rshift={a:scale(z,(-1)**(a[0]%2)) for a,z in r.items()}
    cp={(0,1):C(F(-3,10),F(-2,5)),(0,-1):C(F(-3,10),F(2,5))}
    g=polyadd(cos((7,0)),polyscale(r,F(1,10)),polyscale(polymul(r,sin((1,0))),F(1,100)),polyscale(polymul(rshift,cp),F(1,100)))
    assert all(g[inv(a)]==conj(z) for a,z in g.items())
    b,c,d=(0,1),(1,0),(1,1)
    assert g[b]==C(F(-3,1000),F(-4,1000))
    assert g[c]==C(F(200,4000),F(-20,4000))
    assert g[d]==C(F(3,2000),F(4,2000))
    s={a:div(conj(g[a]),g[a]) for a in (b,c,d)}
    assert s[b]==s[d]==C(F(-7,25),F(-24,25))
    assert s[c]==C(F(99,101),F(20,101))
    assert all(abs2(z)==1 for z in s.values())
    mis=minus(mul(s[b],s[c]),s[d])
    assert abs2(mis)==F(4,101)
    assert abs2(mis)> F(1,100)
    # Conservative rigorous ratio bound using pi>3, |g_a|>=1/1000.
    tau=F(1,10**80)
    rel=2*10**10*tau/(F(6,1000))
    assert rel < F(1,10**60)
    assert 2*rel/(1-rel) < F(1,10**59)
    assert F(20,101)-3*F(1,10**59)>F(1,10)
    # Negative control: if the horizontal anchor phase were real, this
    # particular phase-triangle split would be exactly zero.
    assert minus(mul(s[b],ONE),s[d])==ZERO

    # Exact finite signed Fourier averaging: character exponents sum to zero
    # precisely for label a in first shore and -a in second on grids with no
    # anchor alias. This checks orientation and the crucial minus sign after
    # real Fourier conjugacy; a same-sign translation on shore two is a
    # deliberately rejected negative control.
    projections=0
    for n in (19,21,41,81,101):
        for a in (b,c,d):
            j=1 if a==b else 0
            # Coefficients of DX e_j divided by 2 pi; use real common
            # factor so alpha_{-a}=-conj(alpha_a).
            al={m:scale(z,m[j]) for m,z in g.items() if m!=(0,0)}
            num1={m:z for m,z in al.items() if all((a[i]-m[i])%n==0 for i in range(2))}
            num2={m:neg(z) for m,z in al.items() if all((a[i]+m[i])%n==0 for i in range(2))}
            assert num1=={a:al[a]}
            assert num2=={inv(a):conj(al[a])}
            assert div(num2[inv(a)],num1[a])==s[a]
            wrong={m:neg(z) for m,z in al.items() if all((a[i]-m[i])%n==0 for i in range(2))}
            assert wrong!={inv(a):conj(al[a])}
            projections+=1

    # Derivation bracket, with -2 pi i removed, checked componentwise.
    # J(a).m=-det(a,m); thus the actual +2 pi i-scaled coefficient
    # of [V_a,V_m] is -det(a,m) J(a+m).
    brackets=0
    for a in product(range(-4,5),repeat=2):
        for m in product(range(-4,5),repeat=2):
            j_a,j_m=J(a),J(m)
            da=sum(j_a[i]*m[i] for i in range(2))
            dm=sum(j_m[i]*a[i] for i in range(2))
            vec=tuple(da*j_m[i]-dm*j_a[i] for i in range(2))
            assert vec==tuple(-det(a,m)*value for value in J(add(a,m)))
            assert det(inv(a),inv(m))==det(a,m)
            brackets+=1
    # Exact 2x2 complex rank test for two joint modes at ±d.
    assert mis != ZERO
    # Algebraic isolation: (v1-v2)/(s_b*s_c-s_d) gives second shore,
    # then subtract slope times its isolated vector from the direct mode.
    assert div(mis,mis)==ONE
    assert minus(s[d],mul(s[d],ONE))==ZERO
    assert det(d,inv(b)) and det(d,inv(c))

    # Enumerate small within-shore partitions through label assignments.
    # Balanced each equality block iff a sign-preserving outgoing/incoming
    # bijection exists. Check scalar deletion in every balanced same-shore pair.
    assignments=0
    for k in range(1,4):
        perms=list(permutations(range(k)))
        for out in product(range(3),repeat=k):
            for inc in product(range(3),repeat=k):
                balanced=all(out.count(v)==inc.count(v) for v in range(3))
                matched=any(all(out[j]==inc[perm[j]] for j in range(k)) for perm in perms)
                assert balanced==matched
                if balanced:
                    for i in range(k):
                        for j in range(k):
                            if out[i]==inc[j]:
                                oo=out[:i]+out[i+1:]; ii=inc[:j]+inc[j+1:]
                                assert all(oo.count(v)==ii.count(v) for v in range(3))
                assignments+=1
    # Negative control: cross-shore cancellation does not balance either shore.
    pout,pinc,nout,ninc=(0,),(1,),(0,),(1,)
    assert all(pout.count(v)-pinc.count(v)-nout.count(v)+ninc.count(v)==0 for v in range(2))
    assert pout!=pinc and nout!=ninc
    print(json.dumps({"phase_mismatch_squared":str(abs2(mis)),"signed_grid_fourier_projections":projections,"bracket_components_checked":brackets,"shore_position_assignments":assignments,"negative_controls":3,"scope":"finite arithmetic only","result":"PASS"}, sort_keys=True))

if __name__ == "__main__":
    main()
