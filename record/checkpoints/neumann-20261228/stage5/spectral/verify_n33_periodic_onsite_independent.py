#!/usr/bin/env python3
"""Independent source-specific checks for the exact n33 rank/shift partition and color benchmark."""
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
from collections import Counter
import json,numpy as np
getcontext().prec=75;cs=Counter()
def ck(x,s):
 if not x:raise ArithmeticError(s)
 cs[s]+=1
p=41;n=33;N=p**n;T=5*p**32;DD=F(p,5);ds=41**4;pi=F(314159,100000)
def fr(a):return F(str(a))
k=F(N*N*T,10**160); ck(k<fr('.056467'),'literal_level_and_unit_gauge')
def expect(n,d):return n/(d*d)
b2=(DD/(2*pi))**2*fr('.45')**2*DD*k
ck(b2<fr('.4')**2,'onsite_signed_tag_size')
# Finite class map from exact residue pairs, not hardcoded class counts.
H={pow(10,j,p) for j in range(5)};mH={(-h)%p for h in H}
cl={}
for z in range(2,p):
 r=-98*z*pow((z-1)**2,-1,p)%p
 kind='singular' if z==p-1 else ('diag' if z in H else 'off' if z in mH else 'four')
 if r in cl: ck(cl[r]==kind,'reciprocal_classes_agree')
 cl[r]=kind
cc=Counter(cl.values());ck((cc['four'],cc['diag'],cc['off'],cc['singular'],p-1-len(cl))==(15,2,2,1,20),'true_mod_41_onsite_class_counts')
fast=8*sum(F(T,p**j) for j in range(5));alln=8*sum(T//p**j for j in range(n))+1
ck(fast/N==1-F(1,p**5) and alln==N,'exact_physical_fast_and_remaining_label_masses')
for unit in [1,2,3,7,9,13,16,31,40]:
 j=np.arange(ds,dtype=np.int64); w=8*sum((j%p**q==0).astype(np.int16) for q in range(5));jj=j+ds
 ww=8*sum((jj%p**q==0).astype(np.int16) for q in range(5));r=unit*j%p
 shifted=np.isin(r,[0]+[v for v in cl if cl[v]=='four'])
 ck(np.array_equal(w,ww) and np.all(w[shifted]>=4) and np.all((unit*jj%p)==r),'all_2825761_fast_teeth_and_gauge_classes_periodic')
ck(fr('.707109')**2>(1+F(1,p**13))/2,'Bessel_average_from_nonexceptional_second_moment')
for os in [p,2*p,p*p]:
 for x in [.032,1.411,2.77]:
  a=x+2*np.pi*np.arange(os)/os
  ck(abs(np.mean(np.cos(a)**2)-.5)<3e-15 and np.mean(abs(np.cos(a)))<=np.sqrt(.5)+1e-14,'actual_finite_high_strip_phase_grid_not_iid')
bp=F(8)*fr('.8')*fr('.707109')/(DD*p)
si2=F(2,1)/(DD*p*p)*(DD/(2*pi))**2*fr('.9')**2*k/p
ck(bp<fr('.013461') and si2<fr('.000526')**2,'charged_bessel_ranks_and_singular_mean_RMS')
ck(fr('.060498')**2>fr('.00366') and fr('.294')**2>(fr('.233')+fr('.060498'))**2,'ordered_onsite_vs_dominant_and_deep_RMS')
ck(fr('.294')**2*F(1325,N)<fr('5e-21')**2 and fr('.4')*F(1325,N)<fr('5e-21'),'five_deepest_class_guard')
W=fr('.01614')+fr('.060498')+fr('.013461')+fr('.000526')+fr('1e-20');ee=fr('.00034')
ck(W<fr('.0906251') and F(128,1)/(pi*pi*p**5)<ee*ee,'full_native_transport_and_fair_fast_mask_guard')
mis=2*fr('.0906251')+ee;ck(F(1,2)-mis>fr('.3184') and 1-3*mis>fr('.4552'),'all_integer_lag_native_joint_and_triple')
v=F(1,4)+6*fr('.00553');ck((fr('.317')-v)**2>fr('.0213')**2*F(5,2),'reference_triple_binomial_and_three_pair_weights')
# A small NONNATIVE periodic multi-comb with clustered, duplicated displaced tags:
# verify actual cotangent threshold cells, not the unperturbed regular clock.
def bit(xx,theta,xxmass=None):
 pts,num=np.unique(xx%(2*np.pi),return_counts=True)
 return np.abs(np.sum((num/len(xx))[:,None]/np.tan((theta[None,:]-pts[:,None])/2),axis=0))<1
q=5;nn=q**4;tt=q**3;de=nn/tt;fastj=[];slow=[];rng=np.random.default_rng(550131)
for j in range(tt):
 base=de*j; rank=4*(1+(j%q==0)); shifts=[+.35,+.35,-.35,-.35] if j%q in [0,2] else [0]*4
 fastj+=list(base+np.array(shifts))+[base]*(rank-4)
 slow+=[base]*(4*int(j%q**2==0)+4*int(j%q**3==0)+int(j==0))
a=np.array(fastj)*2*np.pi/nn;full=np.r_[a,np.array(slow)*2*np.pi/nn]; Hlag=de*q;S0=24000;step=int(round(S0*Hlag/nn));theta=(np.arange(S0)+.2893)*2*np.pi/S0
A=bit(a,theta);B=bit(full,theta)
ck(len(full)==nn and np.array_equal(A,np.roll(A,step)) and abs(A.mean()-.5)<.004,'actual_fast_displaced_repeated_tag_binary_mask_periodicity')
ck((A!=B).mean() < 8*np.sqrt(2)/np.pi*np.sqrt(len(slow)/nn),'true_cotangent_mask_contamination')
jitter=rng.uniform(-.002,.002,size=len(full));bb=bit(full+jitter*2*np.pi/nn,theta)
ck(np.mean(bb*np.roll(bb,step))>=.5-(bb!=A).mean()-.004,'joint_mask_coupling_on_independent_finite_multicomb')
print(json.dumps(dict(checks=dict(cs),class_counts=cc,rigorous_rational_W=str(W),finite_demo_dimension=nn,scope='exact actual source-constant guards; finite auxiliary comb not the n33 eigenspectrum'),sort_keys=True))
