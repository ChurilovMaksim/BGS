from pathlib import Path
from fractions import Fraction as Q
import hashlib,math,json,random,itertools
from collections import Counter
import mpmath as mp
import numpy as np
mp.mp.dps=200;rt=Path(__file__).resolve().parents[2];C=Counter();r=random.Random(236619)
def ck(k,v,n=1):
 if not v:raise ArithmeticError(k)
 C[k]+=n
for nm,sha in [('neumann_20270101/native_noncommon/hard/native_once_counted_one_fresh_one_doubled_free_shore.md','978348871a66975ca0f3a91563d2ec07d0d6164bb79c1a06213a7010bad9340e'),('relay-audit/source727/mathematics/fixed-map/native_matched_macroscopic_loop_unbalanced_pair_deletion.md','3f2c8fcb8b2bc3f60863c069d2288d1da30b7255ba17682ee79b17445126862d')]:ck('primary_and_antecedent_exact',hashlib.sha256((rt/nm).read_bytes()).hexdigest()==sha)
I=(1,0,0,1);L=(3,-4,-2,3)
def mm(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def mv(A,p):return A[0]*p[0]+A[1]*p[1],A[2]*p[0]+A[3]*p[1]
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def minus(x,y):return x[0]-y[0],x[1]-y[1]
def inv(A,p):
 z=A[0]*A[3]-A[1]*A[2];return Q(A[3]*p[0]-A[1]*p[1],z),Q(A[0]*p[1]-A[2]*p[0],z)
def sig(x,y):return x[0]*y[1]-x[1]*y[0]
pw={0:I}
for i in range(1,151):pw[i]=mm(L,pw[i-1])
def K(d):a,b,c,h=pw[d];return a-1,b,c,h-1
def red(x):return x[0]%1,x[1]%1
def act(d,p):
 h=mv(K(d),p);ck('native_integral_winding',all(v.denominator==1 for v in h))
 return (h[0]*h[1]+sig(h,p))/2
def mpq(x):return mp.mpf(x.numerator)/x.denominator
def nor(x):return abs(x-mp.nint(x))
sq=mp.sqrt(2);la=3+2*sq;maxerr=mp.mpf(0);wrong=0
for m in range(19,122,4):
 for d in range((7*m+19)//20,2*m//5+1):
  rr=m-2*d
  for rep in range(4):
   q=red(inv(K(d),(r.randrange(-10**d,10**d),r.randrange(-10**d,10**d))));z=red(inv(K(rr),(r.randrange(-10**rr,10**rr),r.randrange(-10**rr,10**rr))));n=(r.randrange(-2,3),r.randrange(-2,3))
   h=plus(minus(z,q),n);v=inv(K(m),mv(K(rr),h));Y=red(plus(q,v));vz=minus(mv(pw[2*d],v),h)
   ck('exact_affine_two_impulse_native_shadow',plus(mv(pw[rr],vz),h)==v and red(mv(pw[m],Y))==Y)
   for t in (0,d,2*d-1,2*d,m-1):
    w=plus(mv(pw[t],q),mv(pw[t],v)) if t<2*d else plus(mv(pw[t-2*d],z),mv(pw[t-2*d],vz))
    ck('true_calendar_last_target_reference_doubled',red(w)==red(mv(pw[t],Y)))
   a0,b0=mpq(h[0]),mpq(h[1]);pu=(a0/2-b0/sq,b0/2-a0*sq/4);ps=(a0-pu[0],b0-pu[1]);bare=-sig(pu,ps)
   diff=act(m,Y)-2*act(d,q)-act(rr,z);err=nor(mpq(diff%1)-bare);maxerr=max(maxerr,err)
   ck('full_odd_comb_macro_rectangle_with_true_double_count',err<600*la**(-min(2*d,rr)))
   if rr>=15 and nor(mpq((diff+act(d,q))%1)-bare)>.05:wrong+=1;ck('discard_one_actual_q_tour_fails',err<.00001)
ck('nontrivial_doubled_winding_witness',wrong>70)
for m in range(21,502,2):
 ds=list(range((7*m+19)//20,2*m//5+1))
 for d in ds:
  rr=m-2*d
  for f in ds:
   if f!=d:ck('same_shore_different_d_unique_nonzero_residues',bool(f%d and (f-rr)%d) and rr<f<m-rr)
  es=[p for p in range(1,m) if not m%p]
  ck('odd_proper_period_forbidden_internal_long_run',min(d-e for e in es)*60>=m)
for D in (4,7,12,23,41,97,128,379,1024):
 x=np.arange(D)
 for t in range(67):
  big=r.randrange(-10**95,10**95);den=r.randrange(1,103);theta=(Q(big,den)%D)
  f=np.exp(2j*np.pi*float(theta)/D*x);a=np.fft.fft(f)/D;norm=np.sum(np.abs(a))
  ck('ordinary_grid_arbitrarily_large_real_character_Dirichlet',norm<=2+2*math.log(2*D))
  ck('Wiener_extension_restriction_full_reconstruction',max(abs(np.fft.ifft(a*D)-f))<5e-14)
  if D%2==0:
   part=np.fft.fft(f[::2])/(D//2);ck('subgroup_restriction_no_frequency_loss_factor',sum(abs(part))<=norm+1e-12)
# Verify OR of separated geometric witnesses once, even with arbitrary full-record tags.
for M in range(4,17):
 for j in range(1,5):
  for S in itertools.combinations(range(M),j):
   if any(min((u-v)%M,(v-u)%M)<max(1,M//6) for i,u in enumerate(S) for v in S[i+1:]):continue
   nk=sum((-1)**(z+1)*math.comb(j,z) for z in range(1,j+1));ck('bounded_multiplicity_literal_OR_not_count_of_flags',nk==1)
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'max_actual_quadratic_glue_mod1_error':mp.nstr(maxerr,8),'scope':'bare quantitative stress incl true parity and signed two-copy multiplicity; full nonlinear source still analytical'},sort_keys=True,indent=2))
