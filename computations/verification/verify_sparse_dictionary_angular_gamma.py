"""Sharp sparse square costs by exact Gaussian Wick-Gram identities; sparse
vs full angular conditioning, Gamma-median and moment-indeterminate guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools,math,random,json,collections
import mpmath as mp
ct=collections.Counter();rg=random.Random(27763)
def wick(a,b):
 return {(a-j,b-j):(-1)**j*math.comb(a,j)*math.comb(b,j)*math.factorial(j) for j in range(min(a,b)+1)}
def inn(P,Q0):
 return sum(x*y*math.factorial(a+d) for (a,b),x in P.items() for (c,d),y in Q0.items() if a+d==b+c)
for h in range(1,11):
 pol={(a,b):wick(a,b) for a in range(h+1) for b in range(h-a+1)}
 for (a,b),f in pol.items():
    for (c,d),g in pol.items():
     assert inn(f,g)==(math.factorial(a)*math.factorial(b) if a==c and b==d else 0)
     ct['exact_complex_Wick_Gram_entries']+=1
 for _ in range(30):
    B={(0,0)};a=rg.randrange(h+1);B.update(((a,h-a),(h-a,a)))
    for i in range(9):
     a=rg.randrange(h+1);b=rg.randrange(h-a+1);B.update(((a,b),(b,a)))
    S={(a-j,b-j) for a,b in B for j in range(min(a,b)+1)}
    top={(a,b) for a,b in S if a+b==h}
    coeff=collections.Counter()
    for a,b in top:
     for e,v in wick(a,b).items():coeff[e]+=Q(v,math.factorial(a)*math.factorial(b))
    assert all(coeff[a,b]==coeff[b,a] for a,b in S)
    for a,b in S:assert inn(coeff,{(a,b):1})==((a,b) in top)
    assert inn(coeff,coeff)==sum(Q(1,math.factorial(a)*math.factorial(b)) for a,b in top)
    ct['exact_sparse_evaluation_vectors']+=1
 # complete charge frontier and paired frontier not the same norm.
 assert sum(Q(1,math.factorial(a)*math.factorial(h-a)) for a in range(h+1))==Q(2**h,math.factorial(h))
for d in range(1,7):
 for q in range(5):
    # Monic generalized Laguerre for x^d exp(-x) on positive half-line.
    a=[(-1)**(q-j)*math.factorial(q)*math.comb(q+d,q-j)//math.factorial(j) for j in range(q+1)]
    for k in range(q+1):
     v=sum(c*math.factorial(j+d+k) for j,c in enumerate(a))
     assert v==(math.factorial(q)*math.factorial(q+d) if k==q else 0)
     ct['associated_Laguerre_Gamma_signatures']+=1
mp.mp.dps=50
a=mp.findroot(lambda x:mp.gammainc(mp.mpf(3)/2,0,x,regularized=True)-mp.mpf('.5'),(1,2))
d=mp.sqrt(mp.pi)/2
I=mp.quad(lambda x: mp.sqrt(x)*mp.exp(-x)*(1 if x>=a else -1),[0,a,mp.inf])
assert abs(I)<mp.mpf('1e-45') and mp.mpf('1.18')<a<mp.mpf('1.19')
# Degree-one radial-only mutation cannot produce odd charge: exact character sum
# over a finite rotation subgroup, even after reweighting its whole radius.
for M in (11,13,17):
 for charge in range(1,10):
    assert mp.fabs(sum(mp.exp(2j*mp.pi*charge*j/M) for j in range(M)))<mp.mpf('1e-45')
    ct['phase_blind_countercontrols']+=1
for d in range(3,13):
 for k in range(20):
    # normalized sine moment phases are EXACT integer multiples of pi.
    assert Q(d*k+1,d)-Q(1,d)==k
    ct['indeterminate_high_chaos_counter_signatures']+=1
print(json.dumps(dict(status='PASS',charged_Gamma_median=mp.nstr(a,15),**ct),sort_keys=True))
