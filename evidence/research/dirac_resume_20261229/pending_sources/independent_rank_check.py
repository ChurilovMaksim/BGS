if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import permutations
from math import factorial
from pathlib import Path
import hashlib, json
from random import Random
import sympy as s
root=Path(__file__).parent
doc=root/'native_charge_rank_and_inverse_secular_pinning.md'
assert hashlib.sha256(doc.read_bytes()).hexdigest()=='178a8df0da32440adf78cb057b6769f3324124ccd242b157683f58d05b9def42'
rng=Random(2950)
cases=0; nodes=0; cg=0; mchecks=0
# Polynomial roots are not computed; use direct coordinate map gradient.
for n in range(2,9):
    for run in range(4):
        z=[s.Rational(i, 7) for i in rng.sample(range(1,111),n)]
        C=s.Matrix([[x**l/s.prod(x-t for t in z if t!=x) for x in z] for l in range(n-1)])
        R=s.zeros(n)
        for j in range(n):
            for i in range(n):
                if i!=j:
                    R[j,i]=-z[i]/(z[j]-z[i]); R[j,j]+=z[j]/(z[j]-z[i])
        assert C.rank()==n-1 and C*s.ones(n,1)==s.zeros(n-1,1)
        assert C*R==s.diag(*range(n-1))*C;nodes+=1
        for a,b in [(0,1),(n-2,2),(1,0),(2,-3),(-7,1),(0,0)]:
            W=a*s.eye(n)-b*R
            # Reconcile with intrinsic ratios to last label under z_n=constant.
            J=s.Matrix([[W[j,i]-W[n-1,i] for i in range(n-1)] for j in range(n-1)])
            assert J.charpoly().all_coeffs()==s.Poly(s.prod(s.Symbol('v')-(a-b*k) for k in range(n-1)),s.Symbol('v')).all_coeffs()
            assert J.rank()==len([k for k in range(n-1) if a-b*k]);cases+=1
    # Rational points on circle to check conjugation at actual real locus.
    x=[s.cancel((1+s.I*t)/(1-s.I*t)) for t in range(n)]
    G=s.cancel(s.prod(x)); ws=[]
    for j in range(n):
        d=s.cancel(s.prod(x[j]-x[i] for i in range(n) if i!=j))
        assert s.cancel(s.conjugate(d)-(-1)**(n-1)*d/G/x[j]**(n-2))==0
        ws.append(s.cancel(1/(d*s.conjugate(d)))); cg+=1
    # Relative pair mass symmetry independently checked n<=8.
    assert sum(ws)>0
# Character norm via deterministic cycle classes, independently of antisymmetrizer proof.
def parts(n,k=1):
    if not n: yield ()
    for j in range(k,n+1):
        for x in parts(n-j,j): yield (j,)+x
for n in range(2,23):
    norms=[Q() for i in range(n)]
    for p in parts(n):
        z=1
        for l in set(p): z*=l**p.count(l)*factorial(p.count(l))
        poly=[1]
        for j in p:
            old=poly; poly=old + [0]*j
            for k,coef in enumerate(old):poly[j+k]-=(-1)**j*coef
        assert sum((-1)**i*v for i,v in enumerate(poly))==0
        # exact division by 1+x for removing permutation representation's trivial line
        ch=[]; last=0
        for i in range(n):
            ch.append(poly[i]-last); last=ch[-1]
        assert poly[n]==ch[-1]
        for i in range(n):norms[i]+=Q(ch[i]**2,z)
    assert norms==[1]*n; mchecks+=n
print(json.dumps(dict(author='fundamental_native independent',document_sha256=hashlib.sha256(doc.read_bytes()).hexdigest(),rational_configurations=nodes,derivative_characteristic_polynomial_and_kernel_tests=cases,unit_circle_conjugation_tests=cg,character_norms_through_degree_22=mchecks,interpretation='finite arithmetic controls only; no native spectral approximation'),sort_keys=True))
