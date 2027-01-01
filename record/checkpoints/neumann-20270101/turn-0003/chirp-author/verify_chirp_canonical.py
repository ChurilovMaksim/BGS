"""Finite conditional spectral construction; no measured native trace and no replacement of the physical kick."""
import numpy as np,math,json,hashlib
from collections import Counter
from pathlib import Path
from fractions import Fraction as Q
from scipy.special import fresnel
from scipy.integrate import quad
r=Path(__file__).resolve().parent
pin='6a3425533635d3dd47be81ace9398de02750e6d36ef7c39f7348c4080abb269e'
if hashlib.sha256((r/'alias_free_routable_chirp_arbitrary_canonical_hard_bulk.md').read_bytes()).hexdigest()!=pin:raise RuntimeError('source pin')
C=Counter();examples=[];nearalias=0
def ck(k,t,n=1):
 if not t:raise ArithmeticError(k)
 C[k]+=n
def near(k,x,y,tol=2e-8):
 aa=np.asarray(x);bb=np.asarray(y);ck(k,np.max(abs(aa-bb))<=tol*(1+np.max(abs(bb))))
def w(t):return 16*max(0.,1-4*abs(t-1.5))**2
def K(alpha,l):
 val=0.
 for k in range(math.ceil(1.25*alpha)-1,math.ceil(1.75*(alpha+l))+1):
  a=max(1.25,k/(alpha+l));b=min(1.75,k/alpha)
  if b>a:val+=quad(lambda x:w(x)/x,a,b,points=([1.5] if a<1.5<b else []))[0]
 return val/l
def indexK(alpha,l):
 # Independent integral over slope space via exact tent corners.
 cuts=[alpha,alpha+l]
 for k in range(1,math.ceil(1.75*(alpha+l))+1):
  for t in (1.25,1.5,1.75):
   if alpha<k/t<alpha+l:cuts.append(k/t)
 cuts=sorted(set(cuts))
 return sum(quad(lambda u:sum(w(k/u) for k in range(max(1,math.floor(1.25*u)),math.ceil(1.75*u)+1))/u,a,b)[0] for a,b in zip(cuts,cuts[1:]))/l
for a in (2.,3.12,4.75,6.,8.125,24.5,40.5,75.2,110.5,200.5):
 for L in (1/8,.061,.17):
  k=K(a,L);near('two_independent_slope_integrals',k,indexK(a,L),2e-9)
  if a>=24:ck('Riemann_swept_mean8over3',abs(k-8/3)<40/a)
for A in (.01,.37,4/3,8/3,8.,37.5):
 D=1;eps=.7
 while True:
  a=4*D/eps+25;k=K(a,.125);b=A/(D*D*k)
  if (a+.0625)*b<.25 and D*b<.25:break
  D*=2
 ck('arbitrary_nonnegative_target_budget',D/a<eps/4 and b>0 and b*(a+.0625)<.25 and D*b<.25)
 near('calibrated_exact_energy',D*D*b*k,A);examples.append(('calibrated',A,D,round(a,5),round(b,8)))
def interval_sum(t,a,beta,N,B,k):
 c=t*beta/N;v=t*a-k;lo=v/math.sqrt(c);hi=lo+math.sqrt(c)*B
 S,C=fresnel(math.sqrt(2)*np.array([lo,hi]))
 return np.exp(-1j*np.pi*v*v/c)*((C[1]-C[0])+1j*(S[1]-S[0]))/math.sqrt(2*c)
def raw(N,m,a,b,L):
 B=math.floor(b*N);j=np.arange(B,dtype=float);t=m/N
 return np.exp(2j*np.pi*((t*a*j+t*L*j*j/(2*b*N))%1)).sum()
for N,a,b in ((521,4.,.09375),(1009,6.1,.035),(1681,4.,.04375),(4099,4.2,.051),(8191,6.1,.035),(68921,4.,.03125),(2825761,4.,.03125)):
 L=.125;beta=L/b;B=int(b*N);mm=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
 sample=mm if N<=4099 else np.unique(mm[np.linspace(0,len(mm)-1,91,dtype=int)])
 vals=[];errs=[]
 for m in sample:
  t=m/N;z=raw(N,m,a,b,L);v=t*beta;bden=B/N
  num=sum(t*a<k<t*(a+L) for k in range(1,20))
  ck('true_single_stationary_alias_all_clocks',num<=1)
  ck('uniform_normalized_quadratic_trace_all_sampled',abs(z)<=2.2*math.sqrt(N/v)+10)
  # Direct complete-square complex Fresnel includes multiple neighboring nonstationary integrals with signs.
  k0=round(t*a)
  proxy=sum(interval_sum(t,a,beta,N,B,k) for k in range(k0-4,k0+5))
  ck('discrete_original_sum_vs_independent_fourier_integrals',abs(proxy-z)<2.6)
  margin=min(abs(x-round(x)) for x in (t*a,t*(a+L)))
  if margin>.032 and N>=68921:
   ff=num/v;ck('stationary_indicator_off_endpoint',abs(abs(z)**2/N-ff)<13/math.sqrt(N)/margin+.001)
  if num:nearalias+=1
  vals.append(abs(z)**2/N)
 wt=[w(t/N) for t in sample]
 examples.append(('band',N,B,round(np.max(vals),7),round(np.average(vals,weights=wt),7)))
ck('observed_both_stationary_and_dark_regions',nearalias>30)
# At an exact stationary endpoint the complete half-Fresnel cannot be equated to zero or the full interior.
N=1000000;a=4.;b=.03125;L=.125;m=3*N//2;t=m/N;z=raw(N,m,a,b,L);ratio=abs(z)/math.sqrt(N/(t*L/b))
ck('endpoint_half_Fresnel_not_zero_or_one',abs(ratio-.5)<.025)
# If single stationary alias fails, cross interference really changes the summed intensities.
ns=20003;Lbad=1.74;bb=.11;aa=2.31;neg=0
for m in range(28500,28620):
 t=m/ns;h=sum(t*aa<k<t*(aa+Lbad) for k in range(1,10))/(t*Lbad/bb)
 z=raw(ns,m,aa,bb,Lbad);neg+=abs(abs(z)**2/ns-h)>.04
ck('multiple_alias_wrong_incoherent_approximation',neg>15)
def ps(A,its):
 return np.array([np.sum(np.exp(1j*m*A)) for m in its])
def repair_bg(N,target,carrier,Q,J,H):
 n=N-len(carrier);js=np.arange(1,Q)
 # Independent finite test density has moments .045N, −.018N and a nontrivial determinant. Use
 # physical bump mass subtracted by empirical bin counts instead of the analytical continuum approximation;
 # variation/rounding bound is unchanged. This finite specimen is deliberately not the literal native map.
 edges=np.linspace(0,2*np.pi,J+1);mass=N*(np.diff(edges)+.09*np.diff(np.sin(edges))-.018*np.diff(np.sin(2*edges)))/(2*np.pi)
 countC=np.histogram(np.mod(carrier,2*np.pi),bins=edges)[0]
 approx=mass-countC;floor=np.floor(approx).astype(int);rest=n-floor.sum();floor[np.argsort(approx-floor)[-rest:] if rest else []]+=1
 ck('pressure_background_positive_cell_budget',min(floor)>=0 and sum(floor)==n)
 groups=[(edges[i]+edges[i+1])/2+(np.arange(l)-(l-1)/2)*2*np.pi/(H*N) for i,l in enumerate(floor)]
 x=np.concatenate(groups);detphase=.42
 x+=(np.mod(detphase-sum(carrier)-sum(x)+np.pi,2*np.pi)-np.pi)/n
 def rows(ang):
  return np.stack([np.ones(n)]+[v for j in js for v in (np.cos(j*ang),np.sin(j*ang))],axis=1)
 def primitive(ang):return np.array([np.mean(ang)]+[v for j in js for v in (np.mean(np.sin(j*ang))/j,-np.mean(np.cos(j*ang))/j)])
 U=rows(x);Gram=U.T@U/n
 goal=np.array([np.mean(x)]+[v for j,z in zip(js,target-ps(carrier,js)) for v in (z.imag/(j*n),-z.real/(j*n))])
 cc=np.zeros(U.shape[1])
 for _ in range(14):cc+=np.linalg.solve(Gram,goal-primitive(x+U@cc))
 ans=x+U@cc
 near('exact_target_nonlinear_moment_repair_numeric',ps(ans,js)+ps(carrier,js),target,1e-8)
 near('exact_det_after_repair_numeric',np.prod(np.exp(1j*np.r_[ans,carrier])),np.exp(.42j),3e-8)
 ck('empirical_coercivity',min(np.linalg.eigvalsh(Gram))>.32)
 ck('smooth_perturbation_preserves_background_separation',min(np.diff(np.r_[ans,ans[:1]+2*np.pi]))>.7*2*np.pi/(H*N))
 return ans
for N,Q,J in ((1009,3,11),(1681,4,13),(4099,4,19),(8191,5,21)):
 js=np.arange(1,Q);tar=np.zeros(Q-1,dtype=complex);tar[0]=.045*N;tar[1]=-.018*N
 a=6.1;L=.125;b=.032;D=2;B=int(b*N);j=np.arange(B);first=2*np.pi*(a*j/N+(L/b)*(j/N)**2/2)+.113
 carrier=np.r_[first,first+.62/N**4];low=repair_bg(N,tar,np.array([]),Q,J,4.2)
 bg=repair_bg(N,tar,carrier,Q,J,4.2);mms=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
 sample=mms if N<=4099 else mms[::2]
 lo=ps(low,sample);bbg=ps(bg,sample);pu=ps(carrier,sample)+bbg
 ck('dense_segment_no_Bragg_cap',max(max(abs(lo)),max(abs(bbg)))<3.5*J)
 high=np.r_[carrier,bg];ss=np.sort(np.mod(high,2*np.pi));arr=np.r_[ss,ss+2*np.pi]
 for s in (.125,1.,2.,8.,25.):ck('uniform_pointwise_counts_corrected_union',max(np.searchsorted(arr,ss+s/N,'right')-np.arange(N))<8*(1+s))
 examples.append(('fully_repaired_nonnative',N,round(max(abs(lo)),6),round(max(abs(pu))/math.sqrt(N),6)))
print(json.dumps({'pinned':pin,'controls':dict(sorted(C.items())),'total':sum(C.values()),'examples':examples,'endpoint_ratio':round(ratio,8),'negative_double_aliases':int(neg),'scope':'gaussian quadratures and corrected spectra are finite nonnative checks. No estimates of the native cold canonical value.'},sort_keys=True))
