"""Independent central-hinge mass/velocity packet check: no reuse of author's program, exact finite term expansion and native fixed multipliers; explicit asymmetric two/three-period orbit countercontrols."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math,cmath,random,itertools
from collections import Counter
import mpmath as mp
from scipy.special import sici
pr=Path(__file__).parent.parent.parent/'jan2-native-seam/hinge-spectrum/native_unmarked_central_hinge_spectral_mass_and_lyapunov_velocity_packets.md'
c=Counter();a=Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 c[k]+=1
def bad(k,t):
 if not t:raise AssertionError(k)
 a[k]+=1
ck("frozen_target",hashlib.sha256(pr.read_bytes()).hexdigest()=="63d126b3fe4fa85b7d59822d7082f20899973243ed018d11b3f890bb254c1b33")
rg=random.Random(437031)
for d in range(1,14):
 for r in range(d,43):
  for s in range(d,43):
   up=r+s-d
   z=sum(max(up-j+1,0) for j in range(0,95))
   ck('exact_parity_mixed_raw_threshold_area_vs_all_five_calendar_terms',2*z==2*r*s+r*r+s*s+(3-2*d)*(r+s)+(d-1)*(d-2))
for M in range(1,10):
 D={i:complex(rg.randrange(-5,6),rg.randrange(-7,8)) for i in range(-M,M+1)}
 W={t:D.get(t,0j)-D.get(t+1,0j) for t in range(-M-1,M+1)}
 for k in range(-2*M-3,2*M+5):
  h=-sum(max(0,r+s-k+1)*x*y.conjugate() for r,x in W.items() for s,y in W.items())
  s=-sum(x*D.get(k-r,0j).conjugate() for r,x in D.items())
  ck('true_conjugated_Hankel_not_autocorrelation',h==s)
bad('single_parity_can_lose_nonzero_triangular_area',sum((4-j+1) for j in range(0,5,2))!=15)
# Unordered genuine half-grid Lyapunov pairs are distinct only at literal tau. Since N=41^(huge n) cannot be formed, retain the two physical cross-phase classes symbolically as powers of z.
mp.mp.dps=200; tau=mp.mpf('1e-80');p=mp.pi;cs=[-19606,-19594,24306,24894]
T=[6-2*p*tau*i/125 for i in cs];H=[mp.acosh(x/2) for x in T];v=[1/x for x in H];labs=list(itertools.combinations_with_replacement(range(4),2));vv=[v[i]+v[j] for i,j in labs]
minimum=min(abs(vv[i]-vv[j]) for i in range(10) for j in range(i))
ck('genuine_actual_ten_sum_speeds_have_nonzero_linear_gaps',minimum>mp.mpf('3e-83') and len(set(sorted(vv)))==10)
ck('true_taylor_linear_order_equals_order_at_actual_tau',sorted(range(10),key=lambda j:vv[j])==sorted(range(10),key=lambda k:cs[labs[k][0]]+cs[labs[k][1]]))
Nn=10**89;ln=Nn*mp.log(41);delta=minimum/4
ck('model_late_root_packet_windows_resolved_by_actual_irrational_multipliers',ln*delta>mp.mpf('1e6'))
for i,j in labs:
 near=int(mp.nint((v[i]+v[j])*ln-1))
 for ia,ja in labs:
  ck('all_true_late_pair_center_assignments_unchanged_under_integer_round', (abs(mp.mpf(near)-(v[ia]+v[ja])*ln)<delta*ln)==((ia,ja)==(i,j)))
bare=[1,-1,1j,1j]
for n in list(range(1,82))+[110]:
 N=41**n;arg=2*mp.mpf(N)*tau
 for i,j in labs:
  amp=[1/mp.sqrt(x-2) for x in T]
  relative=bare[i]*complex(bare[j]).conjugate()
  s1=0 if i<2 else 1;s2=0 if j<2 else 1
  zz=mp.exp(1j*arg*(s1-s2));raw=-((1 if i==j else 2)*mp.re(relative*zz))*amp[i]*amp[j]
  if i==j:ck('four_individual_finite_physical_pure_masses',abs(raw+1/(T[i]-2))<mp.mpf('1e-184'))
  elif i//2==j//2:ck('two_native_odd_untwisted_protected_opposite_cross_signs',mp.sign(raw)==(1 if i==0 else -1) and abs(abs(raw)-2*amp[i]*amp[j])<mp.mpf('1e-184'))
  else:ck('true_equilibrium_all_four_cross_magnitudes_no_normality_assumption',abs(abs(raw)-2*abs(mp.sin(arg))*amp[i]*amp[j])<mp.mpf('1e-175'))
# Counterexample to averaging each root separately: explicit nonsymmetric normalized shell gauges on complete varying cycles. Velocity chart is generic, not FM001 replacement.
def ii(x,y,K):
 s,c=sici(K*x*y);return c+1j*s
def rectangle(x0,x1,y0,y1,K):return (ii(x1,y1,K)-ii(x1,y0,K)-ii(x0,y1,K)+ii(x0,y0,K))/(1j*K)
for d in [2,3,4]:
 clusters=[]
 for cl in range(3):
  rate=[5.0+1.23*cl+rg.random()*.41 for i in range(d)];H0=sum(map(math.log,rate));rd=math.prod(rate)
  a1=[.85+rg.random()*.55 for i in range(d)];a2=[1.11+rg.random()*.61 for i in range(d)];b1=[.53+rg.random()*.6 for i in range(d)];b2=[.87+rg.random()*.72 for i in range(d)]
  logN=5e4;vel=d/H0;t0=int(logN*vel);D={}
  sx=[]
  for ix in range(d):
   sx0=0j;sx1=0j
   for dt in range(-22,23):
    t=t0+dt;iy=(ix+t)%d;times,res=divmod(t,d);v0=math.exp(logN-times*H0-sum(math.log(rate[(ix+j)%d]) for j in range(res)))
    lo=-b1[ix];lo1=-b1[(ix-1)%d]/rate[(ix-1)%d];hi=b2[ix];hi1=b2[(ix-1)%d]/rate[(ix-1)%d]
    sr=sum(rectangle(-v0*a1[iy],v0*a2[iy],i,j,2*math.pi*(1-1/rd)) for i,j in [(lo,lo1),(hi1,hi)])
    sx0+=sr
    D[t]=D.get(t,0j)+sr
   sx.append(sx0)
  alpha=cmath.exp(1j*1.3*(cl+1))/math.sqrt(rd)
  cc=(d/(1-1/rd))*alpha
  ck('terminal_reindexed_complete_nonlinear_velocity_class_contains_all_periodic_roots',abs(alpha*sum(sx)-cc)<2e-10)
  bad('individual_root_total_not_determined_only_by_its_multiplier',max(abs(j-(1-1/rd)**-1) for j in sx)>1e-5)
  clusters.append((vel,cc,{t:alpha*z for t,z in D.items()}))
 speed=[(x[0]+y[0],i,j) for i,x in enumerate(clusters) for j,y in enumerate(clusters) if i<=j]
 gap=min(abs(x[0]-y[0]) for i,x in enumerate(speed) for y in speed[:i]);delta=gap/3
 buckets=[0j]*len(speed)
 for i,C in enumerate(clusters):
  for j,E in enumerate(clusters):
   for r,x in C[2].items():
    for s,y in E[2].items():
     pos=r+s-d
     for z,pp in enumerate(speed):
      if abs(pos/logN-pp[0])<delta:buckets[z]-=x*y.conjugate()
 for z,(v0,i,j) in enumerate(speed):
  target=-clusters[i][1]*clusters[j][1].conjugate()
  if i!=j:target=2*target.real
  ck('false_independence_or_wrong_sign_changes_measured_packet',abs(buckets[z]-target)<4e-9)
# Actual elementary nearest-integer bootstrap for rational comparison rescaled sine powers: the closed bound must not imply equidistribution.
for den in range(2,89):
 for num in range(1,den):
  seq=[];t=num%den;seen={}
  while t not in seen:
   seen[t]=len(seq);seq.append(t);t=41*t%den
  if t==0:continue
  cyc=seq[seen[t]:]
  ck('finite_periodic_nearest_integer_ejection_away_from_zero',max(min(v,den-v) for v in cyc)*42>=den)
print(json.dumps(dict(total=sum(c.values())+sum(a.values()),checks=c,adverse=a,scope='genuine fixed physical multiplier/holonomy plus independent nonconstant signed orbit packet kernels. Not a proof that full unmarked threshold equals central subtotal.'),sort_keys=True,indent=2))
