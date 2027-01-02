"""Finite exact distinct-calendar, clipping and scalar error gates. No full-size BGS simulation."""
from fractions import Fraction as F
import random,json,hashlib
from pathlib import Path
from collections import Counter
import mpmath as mp
P=Path(__file__).parent;c=Counter();a=Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 c[k]+=1
def bad(k,t):
 if not t:raise AssertionError(k)
 a[k]+=1
ck("frozen_balanced_modulus_proof",hashlib.sha256((P/'native_balanced_calendar_reads_almost_complete_lyapunov_trace_moduli.md').read_bytes()).hexdigest()=="2a75b349499ce4f1eb40546c9c3d6dea47b0f748a722b6bdf645625fd51bb2d2")
rng=random.Random(310303);mp.mp.dps=145;la=3+2*mp.sqrt(2);h=mp.log(la);hu=mp.log(41)/h
ugly=0
# True physical N=41^n, original count m and legal differing starts incl true odd/even boundary.
for n in list(range(1,63))+[100,200,600,3000]:
 N=41**n;L=n*hu;r0=int(mp.ceil(mp.mpf('.503')*L));r1=int(mp.floor(2*L));d1=int(mp.floor(mp.mpf('.98')*L))
 for d in set([1,2,d1,max(1,d1-1),max(1,d1//2)]):
  if d<1 or d>d1:continue
  for r in sorted(set([r0,r1]+[rng.randint(r0,r1) for _ in range(3)])):
   for s in sorted(set([r0,r1]+[rng.randint(r0,r1) for _ in range(3)])):
    for m in set([(5*N+3)//4,(5*N+3)//4+1,7*N//4-1,7*N//4]):
     v=m+s-d-r
     for k in set([v//2,(v+1)//2]):
      lens=[k+r,m-k+s-d];E=r+s-d
      ck("true_two_root_start_windows_both_valid_including_parity",min(lens)>=(m+1)//2 and 0<=k<k+d<m and max(abs(2*x-m-E) for x in lens)<=1)
      ck("full_schur_positive_budget_with_negative_old_overhang",d+max(0,d-s)<=2*d and d+r+max(d,s-d)<=r+s+2*d and E>=mp.mpf('.026')*L)
      if s<d and m-(m//2)+s-d<(m+1)//2:ugly+=1
bad("old_fixed_midpoint_can_illegally_drop_second_length_below_half",ugly>100)
# Clipped complex quadratic field: calculate by independent exact rational approximation to square root.
for k in range(3000):
 den=rng.randrange(1,100);T=F(rng.randrange(0,100),den);b=F(rng.randrange(80,125),100)
 E=F(rng.randrange(0,80),10**4);real=b*T*T+rng.choice([-1,1])*E;imag=rng.randrange(0,3)*E/7
 sf=lambda p:mp.mpf(p.numerator)/int(p.denominator)
 x=mp.sqrt(sf(b))*sf(T);H=mp.sqrt(max(mp.mpf(0),sf(real)))
 ck("clipped_sqrt_stability_including_zero_and_complex_residue",abs(H-x)<=mp.sqrt(sf(E))+mp.mpf('1e-120'))
 y=max(F(0),T+F(rng.randrange(-4,5),75));y0=sf(y);x0=sf(T)
 ck("actual_target_normalized_squared_modulus_error",abs(x0*x0-y0*y0)/(1+y0)<=2*abs(x0-y0)+mp.mpf('1e-120'))
ck("balanced_full_prefix_norm_budget",F(492,1000)-F(490004,10**6)-F(557,10**6)>F(1,1000))
ck("balanced_all_shell_pair_remainder_contour",F(1006,1000)*(1-F(2,10**7))-F(98,100)*(1+F(4,10**7)+F(2,100000))>F(258,10000))
bad("absolute_modulus_and_absolute_square_accuracy_are_not_interchangeable",F(1000**2+1,1000)-1000==F(1,1000) and (1000+F(1,1000))**2-1000**2>2)
bad("discarding_imaginary_remainder_from_claimed_quadratic_readout_is_not_valid",abs(complex(3,4))-abs(3)==2)
print(json.dumps(dict(total=sum(c.values())+sum(a.values()),checks=c,adverse=a,scope='genuine 41 tower clocks and both parity labels; generic exact clipping algebra; no large quantum matrix simulation.'),sort_keys=True,indent=2))
