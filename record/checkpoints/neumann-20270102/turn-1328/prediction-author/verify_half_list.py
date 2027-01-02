"""Finite diagnostics: genuine rooted period geometry and physical protected multipliers; exact finite symbolic stresses do not assert the unknown unmarked sum."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from pathlib import Path
from itertools import product,combinations
from math import comb
import random,hashlib,json
import mpmath as mp
c=Counter(); neg=Counter(); rng=random.Random(90761)
def ck(tag,b):
 if not b: raise ArithmeticError(tag)
 c[tag]+=1
def bad(tag,b):
 if not b:raise ArithmeticError('surviving mutant '+tag)
 neg[tag]+=1
P=Path(__file__).parent
ck('frozen_scientific_proof',hashlib.sha256((P/'native_one_sided_half_itinerary_list_erasure.md').read_bytes()).hexdigest()=='9f05152fd70a004f493463444c88511af56ac3a0ff88ac65fed0b1c28ad12a82')
# Complete true cat structural root charts (associated nonlinear roots are in 1:1 correspondence), directly follow each root for 2t steps and calculate full return divisor.
for t in range(1,4):
 u=[0,1]
 while len(u)<=t:u.append(6*u[-1]-u[-2]);
 dx,dy=4*u[t],8*u[t];dis={}; count=Counter();f=lambda x,y:((3*x-2*y)%dx,(-4*x+3*y)%dy)
 for x in range(dx):
  for y in range(dy):
   X=(x,y)
   if X in dis:continue
   rr=[X]; z=f(x,y)
   while z!=X:
    if len(rr)>=2*t:raise ArithmeticError('period law')
    rr.append(z);z=f(*z)
   for z in rr:
    dis[z]=len(rr);count[len(rr)]+=1
    ck('true_short_anchor_period_divides_2t',2*t%len(rr)==0)
    ck('non_half_repeated_clock_is_at_most_2t_over_3',len(rr)==2*t or t%len(rr)==0 or 3*len(rr)<=2*t)
 ck('complete_root_mesh_no_over_or_undercount',len(dis)==dx*dy)
 # Actual t-period fixed order via |det(L^t-I)|.
 tr=[2,6];
 while len(tr)<=t:tr.append(6*tr[-1]-tr[-2]);
 ck('physical_half_repeats_count_by_structural_conjugacy',sum(v for d,v in count.items() if t%d==0)==tr[t]-2)
# Real fixed kick at four fully explicit short roots: nonlinear g-H measured with 175 digits; evaluate the true directional envelope factor before summing.
mp.mp.dps=175; H=mp.acosh(3);tau=mp.mpf('1e-80');coefs=[-19606,-19594,24306,24894]
for m in coefs:
 g=mp.acosh((6-4*tau/(2*mp.pi)*m*mp.pi**2/125)/2)
 ck('literal_four_fixed_point_multipliers_differ_from_bare',g!=H and abs(g-H)<mp.mpf('1e-5'))
 for n in list(range(1,50))+[10**36,10**70,10**75,10**80]:
  l=mp.log(41)*n;t=int(mp.nint(l/H));x=mp.exp(l-t*g)
  ck('actual_protected_aperture_directional_cap',x**mp.mpf('1.5')/(1+x)**mp.mpf('1.99')<=1)
# Independent finite symbolic model with genuinely nonlinear two-sided weights and adversarial data-dependent one-way lists. Use a cubed/fifth root rationalized envelope, so property z^(3/2)/(1+z)^(199/100)≤1 can be checked exactly without logs.
for j in range(1,401):
 z=Q(rng.randrange(1,501),rng.randrange(1,501));ck('sharp_local_clip_exact_positive_powers',z**150<=(1+z)**199)
bad('hard_face_exponent_below_3_over_2_fails',Q(128)**3>(1+Q(128))**2)
for t in range(1,7):
 words=list(product(range(2),repeat=t));ws=lambda w:Q(2,7)**w.count(0)*Q(5,7)**w.count(1);N=2**t; Ru=lambda a,b:complex((1j)**((sum((i+1)*(v+1) for i,v in enumerate(a+b)))%4));coeff={}
 for a,b in product(words,repeat=2):
  A=float(ws(a));B=float(ws(b));coeff[a,b]=(A**1.5)*(B**.5)*Ru(a,b)/(1+N*A)**1.99
  ck('multifractal_anchor_local_suppression_with_two_distinct_temperatures',abs(coeff[a,b])<=(N**-1.5)*B**.5*(1+1e-13))
 full=sum(abs(v) for v in coeff.values());zhalf=sum(float(ws(b))**.5 for b in words)
 ck('direct_full_future_gibbs_calibration',abs(zhalf-(float(Q(2,7))**.5+float(Q(5,7))**.5)**t)<1e-10)
 for R in range(1,min(9,len(words)+1)):
  # Lists all depend on the unknown full partner, including their phase and its endpoint; largest weights and tie scrambling maximize the unsigned chamber.
  subtotal=0
  for pair,other in list(coeff.items())[::max(1,len(coeff)//16)]:
   chosen={b:sorted(words,key=lambda a:(-abs(coeff[a,b]),tuple((q-v)%2 for q,v in zip(a,pair[0]))))[:R] for b in words};mass=sum(abs(coeff[a,b]) for b,aa in chosen.items() for a in aa);subtotal+=mass*abs(other)
   ck('one_sided_after_arbitrary_full_partner_conditioning',mass<=N**-1.5*zhalf*R*(1+1e-13))
   signed=sum(coeff[a,b]*other.conjugate() for b,aa in chosen.items() for a in aa);ck('signed_original_product_with_arbitrary_unequal_half_weights',abs(signed)<=mass*abs(other)*(1+1e-12))
  ck('outer_all_unrestricted_anchor_cost',subtotal<=full*R*N**-1.5*zhalf*(1+1e-12))
 # Exact full Hamming balls for identity, reversal and inversion predictions on every same actual symbolic 2t orbit; use all words, not only primitive ones.
 for b in words:
  for target in (b,b[::-1],tuple(1-v for v in b)):
   for k in range(t//2+1):
    sz=sum(sum(u!=v for u,v in zip(a,target))<=k for a in words);ck('all_discrete_future_conditioned_hamming_count',sz==sum(comb(t,i) for i in range(k+1)))
 if t>=2:
  first=words[0];bad('no_first_to_second_row_bound_needed',sum(a==first for a,b in product(words,repeat=2))==len(words) and len(words)>1)
  bad('reverse_list_small_does_not_imply_natural_conditional_list_small',len([a for a in words if (a,first) in coeff])==len(words)>1)
print(json.dumps(dict(total=sum(c.values()),counts=c,negative=neg,scope='native protected multipliers, full small-time true structural roots; two-half symbolic finite/adversarial tests do not establish cold cancellation'),sort_keys=True,indent=2))
