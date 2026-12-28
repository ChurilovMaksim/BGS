"""Independent exact range-compressed quartic via a two-variable Schur pencil, not the author's 4x4 determinant."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
import sympy as sp
from collections import defaultdict, Counter
from math import gcd
import json
from functools import reduce
C=Counter()
def ck(b,k):
    if not b:raise RuntimeError(k)
    C[k]+=1
q=sp.Rational; I=sp.I; vals={0:4,-1:-2,1:-2,-6:-1,6:-1,-7:2,7:2,-8:-1,8:-1}
# Four simultaneous Poisson applications as differential operations on ordinary Laurent polynomials.
R={k:q(v,4) for k,v in vals.items()};F={-3:1};b=-4
for _ in range(4):
    f=defaultdict(int)
    for t,d in F.items():
        for k,r in R.items():f[t+k]+=r*d*(b*k-t)
    F=f;b+=1
ck(F[-35]==q(35**4,4**4) and F[29]!=0,'true_unique_outgoing_extremes')
eta=((-3-4*I)/5)**4
D=sp.Matrix([[sp.expand(eta*F.get(k,0)),sp.expand(sp.conjugate(eta)*F.get(-k,0))] for k in range(-35,36)])
E=sp.zeros(71,2);E[34,0]=E[36,1]=1
B=E.T*D;W=(D.conjugate().T*D).applyfunc(sp.simplify);z=sp.symbols('z');id=sp.eye(2)
Q=(((2*z*id-B.conjugate().T)*(2*z*id-B))-W).applyfunc(sp.expand);p=sp.Poly(Q.det().expand(),z)
_,p=p.clear_denoms();p=p.primitive()[1];got=tuple(map(int,p.all_coeffs()));want=(16777216000000,216619024384000,-26148235491639756610666496,-156011913619743362225318400,8614732714212883421354421550312484375)
ck(got==want,'independent_two_by_two_schur_characteristic_polynomial')
ints=[(-1041900,-1041890),(-687770,-687760),(687755,687765),(1041885,1041895)]
for a,b in ints:
    ck(p.eval(a)*p.eval(b)<0,'integer_endpoint_separated_root_existence');ck(p.count_roots(a,b)==1,'independent_sturm_one_root_per_interval')
for l in range(1,63):
    for j in range(4*l,4*l+24):ck(sp.binomial(j+l-1,j)<=2**(j+l),'summable_majorant_for_true_all_frequency_columns')
tau=q(1,10**80);s=2000*tau;a=2*s**4
ck(2*(1000*tau)**5/(1-1000*tau)+2*a**2+4*a**2/(1-2*a)<sp.Rational(2001,1000)*10**15*tau**5,'elementary_crude_tail_check')
ck(sp.Rational(3,2)*(1000*tau)**5/(1-1000*tau)+2*a**2+4*a**2/(1-2*a)<2*10**15*tau**5,'literal_four_outlier_perturbation_bound')
ck((sp.Rational(2)*sp.pi)**4*q(687755,24*200**4)>q(25,1000),'actual_outlier_threshold_margin')
print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'primitive_characteristic_polynomial':got,'scope':'exact finite native coefficients, spectral pencil and threshold; no proof of operator-norm lift by computation'},sort_keys=True))
