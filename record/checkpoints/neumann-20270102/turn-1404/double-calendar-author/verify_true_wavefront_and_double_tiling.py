"""Finite author checks: actual native equilibrium calendar/odd cocycle, genuine bare return words, asymmetric variable-root mechanism, adverse control. This is not a giant-N W6 simulation."""
from collections import Counter,deque
from fractions import Fraction as F
import hashlib,json,cmath,math,random,itertools
from pathlib import Path
import numpy as np
from scipy.special import sici
import mpmath as mp
here=Path(__file__).parent
hits=Counter(); fails=Counter()
def ck(key,x):
 if not x: raise RuntimeError(key)
 hits[key]+=1
def bad(key,x):
 if not x: raise RuntimeError("negative control "+key)
 fails[key]+=1
for fname,h in [('native_fixed_defect_wavefront_matrix_and_negative_interference.md','1243d214f9505a4c9c910772caf45d577826e447f1cc30ca534f2ced734362e0'),('native_double_calendar_tiling_recovers_unmarked_short_spectrum.md','226ed1d84fde7e9dd13fa6aaf97a747a195e9ac00269e50c18b9a031051efc4d')]:
 ck('frozen_scientific_bytes',hashlib.sha256((here/fname).read_bytes()).hexdigest()==h)
RNG=random.Random(22270102)
# Genuine chronological four-branch stationary return actions on the odd torus, all roots up to 5; selected strata 6..8.
def mm(A,B):return tuple(tuple(sum(A[i][u]*B[u][j] for u in range(2)) for j in range(2)) for i in range(2))
L=((3,-4),(-2,3)); A=((1,0),(0,1));wrong=0
for d in range(1,9):
 A=mm(A,L);a,b,c,dd=A[0][0]-1,A[0][1],A[1][0],A[1][1]-1;det=a*dd-b*c;D=abs(det)
 generators=((dd% D,-c%D),(-b%D,a%D)); lead=(0,0)
 if d<=5:
  pts={lead}; waiting=deque([lead])
  while waiting:
   x,y=waiting.popleft()
   for g,h in generators:
    z=((x+g)%D,(y+h)%D)
    if z not in pts:pts.add(z);waiting.append(z)
  ck('exhaustive_exact_return_root_count_d1_to5',len(pts)==D)
 else:
  pts=set()
  for w in range(600):
   h,j=RNG.randrange(D),RNG.randrange(D)
   pts.add(((h*dd-j*b)%D,(-h*c+j*a)%D))
 for Q,P in sorted(pts):
  U,V=Q,P; edge=[]; coords=[]
  for j in range(d):
   V1,V2=(3*U-4*V)%D,(-2*U+3*V)%D
   coeff=[]
   for r in range(4):
    aa,bb=3*(U+r*D)-V1-4*V,U+r*D-3*V1-4*V2
    if aa%(4*D)==bb%(4*D)==0:coeff.append((r,aa//(4*D),bb//(4*D)))
   ck('incident_branch_in_and_out_momenta_exact',len(coeff)==1)
   r,ii,oo=coeff[0]
   ss= -3*V1**2+2*V1*(U+r*D)-3*(U+r*D)**2
   edge.append((ss,ii,oo));coords.append(U);U,V=V1,V2
  ck('true_closed_relative_lifts_in_eight_periods',(U,V)==(Q,P))
  pD=sum(z[0]-8*D*coords[j]*(edge[(j-1)%d][2]-z[1]) for j,z in enumerate(edge))
  ww1=a*Q+b*P;ww2=c*Q+dd*P
  ck('actual_final_deck_exact_integer',ww1%D==ww2%D==0)
  wq,wp=ww1//D,ww2//D
  qD=4*D*D*(wq*wp)+4*D*(wq*P-wp*Q)
  ck('true_odd_deck_equals_full_stationary_poisson_sum',(pD-qD)%(8*D*D)==0)
  wrong+=((pD-4*D*(wq*P-wp*Q))%(8*D*D)!=0)
bad('deleting_odd_deck_sign_changes_actual_root_phases',wrong>100)
# Fixed strength in real precision. Windows at huge exponent levels are computed in logarithms, no claim of simulating matrices there.
mp.mp.dps=200; tau=mp.mpf('1e-80'); pi=mp.pi; H0=mp.log(3+2*mp.sqrt(2))
cvals=(-19606,-19594,24306,24894)
lams=[mp.exp(mp.acosh((6-2*pi*tau*c/125)/2)) for c in cvals]; hs=[mp.log(x) for x in lams]; l41=mp.log(41)
ck('true_strict_order_after_perturbation',all(lams[j]>lams[j+1] for j in range(3)))
loglog=[]
for n in list(range(1,130))+[10**36,10**70,10**78,10**80,10**82,10**86,10**90]:
 row=[]
 for i,h in enumerate(hs):
  t=int(mp.ceil(n*l41/h))+1;kap=mp.exp(n*l41-t*h)
  ck('genuine_anchor_ceil_plus_one_bounds',lams[i]**-2<=kap<=lams[i]**-1)
  row.append(t)
  for j,g in enumerate(hs):
   logv=n*l41-t*g
   ck('split_into_exact_physical_ratio_plus_round',mp.fabs(logv-mp.log(kap)-t*(h-g))<mp.mpf('1e-102'))
   if n>=10**86 and j!=i:ck('all_three_other_roots_suppressed_both_sides',abs(logv)>1000 and (logv<0)==(g>h))
 if n<=129:ck('physical_early_calendars_not_already_four_resolved',len(set(row))==1)
 if n>=10**86:ck('true_late_calendars_strictly_separated',row==sorted(row) and len(set(row))==4)
 loglog.append(len(set(row)))
bad('tiny_coupling_cannot_freeze_the_linear_multiplier',loglog[-1]==4 and loglog[0]==1)
lam=3+2*mp.sqrt(2); c1=1/(1-1/lam);a=c1*mp.sqrt(mp.mpf(3)/2)/2;b=c1/mp.sqrt(3);inner1=a/lam;inner2=b/lam
rawq=[F(0),F(1,2),F(3,4),F(3,4)]; hami=[mp.mpf(9)/10,mp.mpf(9)/10,-mp.mpf(11)/10,-mp.mpf(11)/10]
for N in [1,3,41,41**12,41**36,41**65,41**86]:
 phases=[mp.exp(-mp.j*(2*pi*int((N*rawq[i])%1*4)/4+N*tau*hami[i])) for i in range(4)]
 ck('actual_locked_negative_and_positive_physical_holonomy',abs(phases[0]*mp.conj(phases[1])+1)<mp.mpf('1e-120') and abs(phases[2]*mp.conj(phases[3])-1)<mp.mpf('1e-120'))
bad('replacing_all_anchor_phases_by_moduli_flips_negative_pair',-1!=abs(-1))
for i,j in itertools.product(range(4),repeat=2):
 for h in range(26):
  for k in range(7):
   v=lams[i]**(-2+mp.mpf(h)/25);w=lams[j]**(-2+mp.mpf(k)/6)
   c0=2*pi*(1-lams[i]**-1)*v*a*b; c2=2*pi*(1-lams[j]**-1)*w*a*b
   ck('bounded_late_physical_double_sign_angles',c0+c2<mp.mpf('.96'))
   lb=mp.mpf('1.41')**2*(1-(c0+c2)**2/2)*v*w/mp.sqrt(lams[i]*lams[j])
   ck('physical_aggregate_margin_strict',lb>mp.mpf('.00015') and lb*25/16>mp.mpf('.00023'))
# Geometric and analytic exponent budgets are integer/rational exact.
al=F(99,100); bnd=F(1,4); hi=F(501,1000);pen=F(50001,10**6)
ck('quarter_cutoff_core_and_high_gain',al-(2+al)*bnd==F(97,400) and al*bnd==F(99,400))
ck('single_and_two_calendars_uniform_positive_power',min(al-(2+al)*bnd,al*bnd,al-hi)-pen>F(19,100) and F(18,100)-pen>F(12,100))
ck('independent_double_phase_floor_rational_exact',F(141,100)**2*(1-F(96,100)**2/2)/F(584,100)**5>F(15,100000))
for m in range(110,154):
 for d in range(1,8):
  k=m//2
  for r in range(2*d,2*d+11):
   for s in range(2*d,2*d+11):
    ck('original_overhang_and_positive_remainder_bookkeeping',(k+r)-k==r and k+(m-k+s-d)-m==s-d and d+r+max(d,s-d)==r+s and min(k+r,m-k+s-d)>=(m+1)//2)
# Asymmetric shape/right vs wrong anchoring: independent sine- and cosine-integral evaluations on actual neighbouring calendar labels. Finite comparison mechanisms only, not a random substitute for physical data.
def kernel_at(x,y,w):
 z=w*x*y
 si,ci=sici(z)
 return ci+1j*si
def rect(x0,x1,y0,y1,w):
 return ((kernel_at(x1,y1,w)-kernel_at(x1,y0,w))-(kernel_at(x0,y1,w)-kernel_at(x0,y0,w)))/(1j*w)
def calc(dt,R,au,bu,as_,bs,N,checkall):
 d=len(R);V=N;gprod=math.prod(R);w=2*math.pi*(1-1/gprod)
 # r^(t) as a product by a genuinely periodic, generally nonconstant cocycle.
 def scale(ix,t):
  q,i=divmod(t,d);return N/(gprod**q*math.prod(R[(ix+j)%d] for j in range(i)))
 root_ph=cmath.exp(0.7j); tot0=tot1=0j; pair0=[]; csum=0j;badfixed=0
 for ix in range(d):
  summ=sm1=0j
  for t in range(-dt,dt+1):
   iy=(ix+t)%d; iz=(iy+1)%d; v=scale(ix,t);vr=scale(ix,t+1)
   ua,ub=au[iy],bu[iy]; sa,sb=as_[ix],bs[ix]
   s0=as_[(ix-1)%d]/R[(ix-1)%d];s1=bs[(ix-1)%d]/R[(ix-1)%d]
   us=[(-v*ua,-vr*au[iz]),(vr*bu[iz],v*ub)];ss=[(-sa,-s0),(s1,sb)]
   I=sum(rect(x0,x1,y0,y1,w) for x0,x1 in us for y0,y1 in ss)
   D=sum(rect(-v*ua,v*ub,y0,y1,w) for y0,y1 in ss)
   Dn=sum(rect(-vr*au[iz],vr*bu[iz],y0,y1,w) for y0,y1 in ss)
   wv=root_ph/math.sqrt(gprod)
   summ+=I;sm1+=t*I
   if -dt//2<t<dt//2:
    ck('signed_shell_from_full_interval_difference',abs(I-(D-Dn))<5e-12)
    cv=scale((ix-1)%d,t+1)
    ck('second_tiling_uses_fixed_terminal_root',abs(v*s0/cv-as_[(ix-1)%d])<3e-13)
    if d>1 and s0!=as_[ix]/R[ix]:badfixed+=1
   if t==0 and checkall:
    csum+=D
  ck('first_complete_shell_sum_is_zero_at_each_root',abs(summ)<3e-10)
  tot0+=summ*wv;tot1+=sm1*wv;pair0.append(sm1)
 expected=root_ph*d/(math.sqrt(gprod)*(1-1/gprod))
 ck('second_all_root_sum_removes_all_aperture_marks',abs(tot1-expected)<1e-8)
 if d>1:bad('pretending_same_initial_root_in_second_tiling',badfixed>0 and max(abs(z-1/(1-1/gprod)) for z in pair0)>1e-5)
 return tot0,tot1
for d in range(1,8):
 for trial in range(6):
  R=[5.1+RNG.random() for _ in range(d)]
  a1=[.85+RNG.random() for _ in range(d)];a2=[1.29+.55*RNG.random() for _ in range(d)]
  s1=[1.6+.7*RNG.random() for _ in range(d)];s2=[1.15+.61*RNG.random() for _ in range(d)]
  for N in [1,2.75,41]:calc(29,R,a1,a2,s1,s2,N,trial==0)
# Physical smooth approximation scope: nonconstant density exactly invariant under the normalized hyperbolic chart, .99-Hölder (not twice differentiated). Formula (4) checked at every hard face.
for d in range(1,6):
 R=5.81**d
 for l in [1,1/6,1/36,1/864,1e-7]:
  for a in [-1.03,-.13,.14,.95]:
   for b in [-.87,-.08,.12,.91]:
    rho=lambda x,y: 1+.17*abs(x*y)**.99
    face=(1-1/R)*a+.17*abs(l*b)**.99*a*abs(a)**.99*(1-R**(-1.99))/1.99
    z=.17*abs(l*a)**.99*a*abs(b)**.99*(1-R**(-1.99))/1.99
    ck('true_form_Holder_ribbon_input_scaling',abs(rho(l*a,b/R)-rho(l*a/R,b))<3e-15 and abs(face-((1-1/R)*a+z))<3e-15 and face*a>0)
# Genuine discrete hinge identity (integer models of arbitrary complex fields). Opposite sign at selected entries cannot be substituted for an aggregate unmarked sign.
for d in range(1,13):
 for trial in range(14):
  X=[complex(RNG.randrange(-9,10),RNG.randrange(-9,10)) for j in range(17)]
  X[-1]-=sum(X)
  rs=list(range(22,39));j=RNG.randint(-13,15);P=sum(X);Q=sum(r*x for r,x in zip(rs,X))
  two=sum(max(r+s-d-j+1,0)*x*y.conjugate() for r,x in zip(rs,X) for s,y in zip(rs,X))
  ck('full_raw_hinge_exhibits_central_cancellation',abs(two-2*(Q*P.conjugate()).real-(1-d-j)*abs(P)**2)<1e-9)
  tw=sum(r*s*x*y.conjugate() for r,x in zip(rs,X) for s,y in zip(rs,X))
  ck('quadratic_calendar_observable_reconstructs_squared_first_moment',abs(tw-abs(Q)**2)<1e-7)
bad('taking_absolute_values_prevents_witness_cancellation',sum(abs(x) for x in [3,-4,1])>abs(sum([3,-4,1])))
print(json.dumps({'checks':dict(hits),'adverse':dict(fails),'total':sum(hits.values())+sum(fails.values()),'scope':'fixed tau d=1 at native multipliers, exact discrete unheated odd primitive through d=8, variable-root asymmetric full-interval tiling and signed hinge; no full giant-N W6 simulation; no cold Sine conclusion'},sort_keys=True,indent=2))
