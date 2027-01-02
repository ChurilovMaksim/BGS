"""Independent finite and analytic controls for e5065a4b. Fixed seeds not needed."""
import json, math, collections, itertools
import mpmath as mp
from fractions import Fraction as F
mp.mp.dps=55
counts=collections.Counter()
def ck(key,p):
    if not p: raise ValueError(key)
    counts[key]+=1
B=1/(9*mp.pi); kappa=-mp.zeta(mp.mpf(1)/2)/3
# Closed adverse: averaging iid posterior assignments first returns deterministic q=1/2.
# Direct nonoscillatory Fermi integral (not the author's Mellin rearrangement).
kann=4*mp.sqrt(B)*mp.quad(lambda u:1/(1+mp.exp(u*u)),[0,1,3,7,mp.inf])
ck("exact_annealed_cost_ratio",abs(kann/kappa-2*(mp.sqrt(2)-1))<mp.mpf('1e-49'))
ck("strict_explicit_wrong_edge_cost",mp.mpf('.685')<(kann/kappa)**2<mp.mpf('.688'))
# Check the posterior error and log odds of the uniform mixture through beta moments:
# gamma shapes (2,1) and (1,2), observed q=Gx/(Gx+Gy). Given +, Q density 2q, not uniform.
for n in range(1,151):
    ep=F(2,n+2); em=F(2,(n+1)*(n+2)); ck("exact_gamma_beta_mixture_moments",(ep+em)/2==F(1,n+1))
    ck("not_quenched_fair_bit_moments", abs(ep-F(1,2)**n)>0)
for t in ('0.01','.3','2.1','10','27'):
    t=mp.mpf(t)
    h=lambda q:-mp.log(1-q+q*mp.exp(-t))
    mh=mp.quad(h,[0,.25,.5,.75,1])
    ck("conditional_log_strict_jensen",mh>h(mp.mpf('.5')))
    ck("one_row_integrand",abs(mh-(1-t/mp.expm1(t)))<mp.mpf('1e-48'))
# Entire two-sided atoms: direct factored rational input identity deals correctly with a sign flip.
for x0 in range(-60,61):
 for D in (F(1,3),F(2),F(5,2)):
    x=F(x0,7); f=lambda z:z/(1+z*z)
    b=f(x)-f(x+D); c=D*(x*(x+D)-1)/((1+x*x)*(1+(x+D)**2))
    ck("signed_coefficient_exact",b==c)
# Both local cumulant exponents under exponential tilt are strictly negative for small h.
for j in range(1,50):
 delta=F(j,51)
 for ell in (6,12,25):
    h=delta/ell
    ck("strict_tilted_upper_decay",float(1-h)**.5 > float(1-h*(1+delta)/2))
    ck("strict_tilted_lower_decay",float(1+h)**.5>float(1+h*(1-delta)/2))
# Exact 1/2-stable CDF has transform exp(-k sqrt t). Check both constants
# for a one-sided atomless distribution with independently known density.
for a in (mp.mpf('.25'),mp.mpf('.6'),mp.mpf('1.7')):
 for t in (mp.mpf('1e-1'),mp.mpf('1'),mp.mpf('4'),mp.mpf('27')):
    # y=a/sqrt x removes both edge singularities.
    integ=2/mp.sqrt(mp.pi)*mp.quad(lambda y: mp.exp(-y*y-t*(a/y)**2),[0,.25,1,2,mp.inf])
    ck("levy_stable_direct_laplace",abs(integ-mp.exp(-2*a*mp.sqrt(t)))<mp.mpf('1e-49'))
 for z in (25,50,100,200):
    eps=a*a/z; ratio=-eps*mp.log(mp.erfc(mp.sqrt(z)))/(a*a)
    ck("exact_edge_tauberian_adverse",1<ratio<1+mp.log(4*z)/z)
print(json.dumps({"scope":"independent controls of quenched block-series and sharp tilt; not native BGS","total":sum(counts.values()),"counts":dict(sorted(counts.items())),"kappa_annealed":str(kann),"kappa_quenched":str(kappa),"wrong_edge_cost_ratio":str((kann/kappa)**2)},sort_keys=True,indent=2))
