import sys,json,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from fractions import Fraction as F
from collections import Counter
rng=np.random.default_rng(7636409);counts={};diags={}
def ck(n,b):counts[n]=counts.get(n,0)+1;assert bool(b),n
def md(n,v):diags[n]=max(float(v),diags.get(n,0))
# Exact independent formulas for radial Gamma correction, block-rank, all clumps, variance cap, and BC scales.
for N in (2,3,7,17,41,97,1681,68921):
 for L in (1,2,7,41,100):
  maxB=math.ceil(N/L)
  for bb in sorted({1,min(N,maxB),max(1,maxB//2)}):
   sizes=[1]*(bb-1)+[N-bb+1];d=bb-1
   # sum_i (P_ii)^2 = sum_b 1/m_b -2 (#blocks)/N +1/N
   pdiag=sum(F(1,k) for k in sizes)-F(2*bb-1,N);gp4=F(N*(N+1)*(N+2)*(N+3),N**4);mean=F(d,N+1);var=(d*d+2*d+6*pdiag)/(N*N*gp4)-mean*mean
   ck('exact_coarse_Haar_variance_bound',0<=var<=F(8*d,N*N));ck('coarse_BC_mean',mean<=F(1,L));ck('coarse_BC_variance_O1N',var<=F(8,N));ck('block_P_diag_bounds',0<=pdiag<=d)
   if d==0: ck('one_complete_clump_zero_noise',var==mean==0)
# Explicit disjoint-cutoff two-window monomial covariance. Label repeats handled within each window,
# overlaps cross-window combine factorial moments; never infer global independence of weights.
def ratio(N,m):return F(N**m,math.prod(range(N,N+m)))
for N in (41,1681,68921,2825761):
 for m in range(1,9):
  for j in range(1,9):
   e=abs(ratio(N,m+j)-ratio(N,m)*ratio(N,j));ck('exact_two_origin_disjoint_monomial_covariance',e<=F(m*j,N));ck('uniform_Haar_vs_independent_monomial_moment',abs(ratio(N,m)-1)<=F(m*(m-1),2*N))
# Signed-bin weak-l1 collapse and integral derivative tested with extreme clumps, low densities, broad heights,
# no first moment UI on x and no locally unbounded probe assertion.
for N in (41,113,1681):
 for mode in ('all_one_tooth','two_high_clumps','sparse_random'):
  if mode=='all_one_tooth':x=np.full(N,N*.41)
  elif mode=='two_high_clumps':x=np.r_[np.full(N//2,N*.12),np.full(N-N//2,N*.81)]
  else:x=np.r_[np.full(N//3,N*.41),rng.uniform(0,N,N-N//3)]
  g=rng.exponential(size=N);e=g/g.mean();s=e-1
  for L in (1,4,11):
   k=(x/L).astype(int);bb=np.bincount(k,weights=s);cc=np.bincount(k);good=cc>0;tv=np.sum(abs(bb))/N;Z=np.sum(bb[good]**2/cc[good])/N;ck('actual_frozen_coarse_absolute_mass',tv<=np.sqrt(Z)+2e-14)
   for R in (2.1,10.5,50.):
    p=(np.arange(4093)+.17)*N/4093;f=lambda y:np.real(np.pi/N/np.tan(np.pi*(p[:,None]+1j*R-y[None,:])/N));orig=np.zeros(len(p));coarse=np.zeros(len(p));centers=np.minimum((np.arange(len(bb))+.5)*L,N)
    for i in range(0,N,90):orig+=f(x[i:i+90])@s[i:i+90]
    for i in range(0,len(bb),90):coarse+=f(centers[i:i+90])@bb[i:i+90]
    ck('true_periodic_Cauchy_collapse',np.mean(abs(orig-coarse))<=2*np.pi*L/R+2e-10)
    integr=lambda t:(np.pi/N)**2/(np.sin(np.pi*t/N)**2+np.sinh(np.pi*R/N)**2) if R/N<100 else 0;v=quad(integr,0,N,epsabs=1e-10,points=[0,N/2,N])[0];expected=np.pi**2/(N*np.sinh(np.pi*R/N)*np.cosh(np.pi*R/N));ck('real_derivative_integral_exact',abs(v-expected)<1e-10 and expected<=np.pi/R)
    # Bound Markov tail with explicit generous absolute constant (from positive/negative H split and 2π residual).
    for delta in (.02,.1,.7,2.):
     tail=np.mean(abs(orig)>delta);rhs=20/delta*(tv+L/R);ck('signed_weak_L1_coarse_envelope',tail<=rhs+1/len(p));md('maximum_lhs_rhs_weak_plain',tail/max(rhs,1e-15))
# Exact origin-integrated continuous shift discrepancy for discontinuous bounded tests of several subwindow counts.
D=41/5
for n in (1,2,3):
 N=41**n;T=5*41**(n-1);teeth=np.arange(T)*D;r=np.full(T,8,dtype=int)
 for j in range(1,n):r[np.arange(T)%41**j==0]+=8
 r[0]+=1
 ck('bare_valuation_exact_mass',r.sum()==N)
 for R in (1.3,9.7,20.2):
  # Piecewise-constant local signal of two distinct subwindows; derive all breakpoints and exact primitive.
  windows=[(-R,.3*R),(-.2*R,R)];br=np.unique(np.r_[0.,N,*[(teeth-a)%N for a,b in windows],*[(teeth-b)%N for a,b in windows]])
  mids=(br[1:]+br[:-1])/2
  # efficient count from periodic prefix sum, rather than evaluating all lifted copies.
  q=np.concatenate([teeth-N,teeth,teeth+N]);z=np.tile(r,3);cs=np.r_[0,np.cumsum(z)];v=[]
  for a,b in windows:
   i=np.searchsorted(q,mids+a,side='left');j=np.searchsorted(q,mids+b,side='right');v.append(cs[j]-cs[i]);
  hh=((3*v[0]**2+7*v[1]+11*v[0]*v[1])%997)/996.;pr=np.r_[0,np.cumsum(np.diff(br)*hh)];mu=pr[-1]/N
  def cumulative(x):m=np.floor(x/N);x=x-m*N;i=np.clip(np.searchsorted(br,x,side='right')-1,0,len(hh)-1);return m*pr[-1]+pr[i]+(x-br[i])*hh[i]
  for length in (1.1,7.3,42.1,108.8,341.,N*.91,N*1.35,5*N+2.7):
   u=np.r_[rng.uniform(-N,N,100),br[np.linspace(0,len(br)-1,50,dtype=int)]];discrep=np.max(abs((cumulative(u+length)-cumulative(u))/length-mu));K=min(max(0,n-1),max(0,int(np.log(max(1,length/D))/np.log(41))));bound=(2*D+4*R*(K+1)+4*R+8*R*(1+R/D))/length;ck('continuous_origin_shift_arithmetic_discrepancy',discrep<=bound+1e-8);md('shift_error_scaled',discrep*length/math.log(2+length))
# Finite fixed-direction exact bare rank-one roots at ALL selected phases (Haar comparator, not simulated native pulse).
# One shared Gamma set at each n; root paths monotonically increasing, count-one event by exact origin sweep.
for n in (1,2):
 N=41**n;T=5*41**(n-1);r=np.full(T,8,dtype=int);j=np.arange(T)
 for k in range(1,n):r[j%41**k==0]+=8
 r[0]+=1;g=np.array(rng.gamma(r,1));g/=g.sum();phases=[.0625,.125,np.pi-.0625,np.pi,np.pi+.0625];Y=[];mns=[]
 for ph in phases:
  # roots on teeth coordinate, normalized cot gap equation.
  level=1/np.tan(ph/2);ys=np.array([i+brentq(lambda u:np.sum(g/np.tan(np.pi*(i+u-j)/T))-level,1e-10,1-1e-10,xtol=1e-13) for i in j]);Y.append(ys);ck('actual_positive_gap_roots',np.all((ys-j>0)&(ys-j<1)))
  # each tooth has residual multiplicity r-1 >=7; each gap root one. f=1 count of one in width D/4.
  pos=np.r_[j,ys];cts=np.r_[r-1,np.ones(T,dtype=int)];radius=.125;br=np.unique(np.r_[0.,T,(pos-radius)%T,(pos+radius)%T]);mid=(br[1:]+br[:-1])/2;cc=((abs((mid[:,None]-pos[None,:]+T/2)%T-T/2)<radius)@cts);mns.append(np.dot(np.diff(br),cc==1)/T)
 for k in range(len(phases)-1):
  ck('fixed_single_direction_phase_monotone',np.all(Y[k+1]>=Y[k]-1e-10));ck('fixed_direction_total_angular_travel',abs(np.sum(Y[k+1]-Y[k])*2*np.pi/T-(phases[k+1]-phases[k]))<1e-8);ck('fixed_direction_count_lipschitz',abs(mns[k+1]-mns[k])<=(phases[k+1]-phases[k])/np.pi+1e-9)
 diags[f'finite_shared_weight_count_gap_n{n}']=float(min(mns[2:])-max(mns[:2]));ck('sampled_comparator_separated_phases',min(mns[2:])-max(mns[:2])>.077)
print(json.dumps({'status':'PASS','total':sum(counts.values()),'counts':counts,'diagnostics':diags,'scope':'Finite algebra and comparator only; native limit is analytic, no numerical native design asserted.'},sort_keys=True,indent=2))
