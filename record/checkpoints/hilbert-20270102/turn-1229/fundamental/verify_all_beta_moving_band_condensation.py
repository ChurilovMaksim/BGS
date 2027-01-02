"""Finite tests for 3d63c5e4 and 61eebad7; ensembling is not used as a proof of an LDP."""
import math, json, itertools
import numpy as np
from scipy.special import gammaln, logsumexp
rng=np.random.default_rng(41336302271)
checks={}; flags={}
def ck(k,ok):
 if not bool(ok): raise ArithmeticError(k)
 checks[k]=checks.get(k,0)+1
def band(N):
 m=np.arange(math.floor(5*N/4),math.ceil(7*N/4)+1)
 w=np.maximum(4-16*abs(m/N-1.5),0)**2
 return m[w>0],w[w>0]
def dmat(a):
 delta=a[:,None]-a[None,:]
 return abs(delta-np.rint(delta))
def logDelta2(a):
 d=dmat(a); u=d[np.triu_indices(len(a),1)]
 return float(2*np.log(2*np.sin(np.pi*u)).sum())
def calcF(a):
 m,w=band(len(a)); z=np.exp(2j*np.pi*a[:,None]*m).mean(axis=0)
 return w@abs(z)**2
def clock(N,Q,h):
 L=max(1,int(N//Q)); k,R=divmod(N,L)
 off=h*(np.arange(k+1)/(k+1)-.5)
 if R>0 and math.comb(L,R)<=90000:
  mat=np.exp(2j*np.pi*np.arange(L)[:,None]*np.arange(R)/L); best=None; bestlog=-np.inf
  for s in itertools.combinations(range(L),R):
   xl=2*np.linalg.slogdet(mat[np.array(s),:])[1]
   if xl>bestlog: best,bestlog=s,xl
  S=np.asarray(best)
  ck("partial_bottom_Cauchy_Binet_lower",bestlog>=R*math.log(L)-(gammaln(L+1)-gammaln(R+1)-gammaln(L-R+1))-1e-10)
 elif R: S=np.floor(np.arange(R)*L/R).astype(int)
 else: S=np.array([],dtype=int)
 tracks=[np.arange(L)/L+off[j]/N for j in range(k)]
 if R: tracks+=[S/L+off[k]/N]
 return np.concatenate(tracks),L,k,R,S,off
alloc=0; mismatch=0.; worst_recon=0.; phase_saves=0
for N in (13,24,41,57,79,100,121,186):
 for Q in (2,3,5,7,9,13,22):
  if Q>N: continue
  for h in (.06,.19):
   a,L,k,R,S,off=clock(N,Q,h); qp=N/L
   ld=logDelta2(a); lp=k*L*math.log(L)
   if R: lp+=logDelta2(np.asarray(S)/L)
   for i in range(k):
    for j in range(i+1,k):
     lp+=2*L*math.log(abs(2*math.sin(math.pi*(off[i]-off[j])/qp)))
    if R: lp+=2*R*math.log(abs(2*math.sin(math.pi*(off[i]-off[k])/qp)))
   mismatch=max(mismatch,abs(ld-lp)/(1+abs(ld)))
   ck("partial_complete_resultants_equal_true_logVandermonde",abs(ld-lp)<2e-8*(1+abs(ld)))
   ck("sharp_qlogq_product_exponent",L*k*(k-1)+2*k*R<=N*qp+1e-8)
   DD=N*math.log(N)-ld
   ck("constructive_discriminant_upper",DD<N*qp*(math.log(qp)+18+3*abs(math.log(h))))
   m,w=band(N); res=(m%L==0)
   for trial in range(3):
    jit=(rng.random(N)-.5)*h/(50*N*(k+1)); v=a+jit
    z=np.exp(2j*np.pi*v[:,None]*m).mean(axis=0)
    ck("full_box_resonance_inc_incomplete_clock_grid",np.min(np.real(z[res]),initial=1)>=math.cos(2*np.pi*1.75*h)-1e-10)
    ck("nonnegative_band_resonant_lower",calcF(v)+1e-9>=(max(0,math.cos(2*np.pi*1.75*h))**2)*w[res].sum())
    d0=np.sort((a%1)); gap=np.min(np.diff(np.r_[d0,d0[0]+1]))
    d=dmat(a); np.fill_diagonal(d,np.inf)
    ck("two_direction_inverse_square_jitter_budget",max((gap/d)**2@np.ones(N))<4+1e-8)
    d=dmat(v); tri=d[np.triu_indices(N,1)]; ex=-np.log(np.minimum(1,2*np.pi*tri))/math.log(N)
    AA=2*ex.sum()/N**2; rr=2.3; frac=2*np.sum(N*tri<=rr)/N**2
    ck("macroscopic_excess_baseline",AA+1e-10>=max(0,1-math.log(2*np.pi*rr)/math.log(N))*frac)
    # Exact expectation over uniformly shifted grid squares, including diagonal.
    coarse=N/max(2,int(N/9)); s2bar=np.maximum(1-d*N/coarse,0).sum()
    R0=min(2.,coarse/3); ck("coarse_random_shift_proximity_capture",s2bar>=(1-R0/coarse)*(N*d<=R0).sum()-1e-9)
    # Test size-bias and global Gram discriminant upper using exact cell spacings.
    for shift in (0.,.37*coarse):
     bins=np.floor((v*N-shift)%N/coarse+1e-12).astype(int)
     _,kks=np.unique(bins,return_counts=True); s2=np.sum(kks**2)
     ck("size_biased_jensen",np.sum(kks**2*np.log(kks))+1e-9>=s2*math.log(s2/N))
     loggram=0.; crude=0.; tight=0.; gam=.42
     for i in set(bins):
      row=(v[bins==i]*N-shift)%N; K=len(row)
      lpairs=np.abs(row[:,None]-row[None,:])[np.triu_indices(K,1)]
      loggram+=K*(K-1)*math.log(2*math.pi)+2*np.log(lpairs).sum()-2*gammaln(np.arange(K)+1).sum()
      crude+=K*(K-1)*math.log(2*math.pi*max(1.,coarse))-2*gammaln(np.arange(K)+1).sum()
      tight+=2*np.sum(lpairs<qp**(-gam))*gam*math.log(qp)
     actual=logDelta2(v)-N*math.log(N)
     ck("Fischer_interpolation_and_node_saved_microcost",actual<=loggram+5e-8 and loggram<=crude-tight+5e-8)
     phase_saves+=int(tight>0)
    alloc+=N*(N-1)
# Exact Fourier matrix normalization / arbitrary beta and slope.
for N in (2,3,5,13,41,111,2500,100000):
 for be in (.25,1.,2.,3.7,7.):
  lz=gammaln(1+N*be/2)-N*gammaln(1+be/2)
  ck("Dyson_normalizer_order_N",0-1e-8<=N*be/2*math.log(N)-lz<12*(1+be)*N)
  for t in (be/2-1,be/2,be/2+.037,be/2+2):
   xs=np.linspace(0,1,107)
   ck("extreme_pressure_and_critical_flatness",max(abs(np.maximum(0,(t-be/2))-np.max((t-be/2)*xs)), max(0.,-np.min((be/2-t)*xs+max(0.,t-be/2))))<1e-10)
# Macrocluster boxes: distinct profiles reaching same x=1/2.
geom={}
for N in (50,100,200,600):
 for typ in ("one","two"):
  eps=.03/math.log(2*N)
  if typ=="one":
   k=int(np.sqrt(.5)*N); a=np.r_[eps*np.arange(k)/(N*k),.25+.25*np.arange(N-k)/(N-k)]
  else:
   k=N//2;a=np.r_[eps*np.arange(k)/(N*k),.5+eps*np.arange(N-k)/(N*(N-k))]
  m,w=band(N); b=w.sum()/N; X=calcF(a)/(N*b); logE=(N*math.log(N)-logDelta2(a))/(N*N*math.log(N))
  geom[f"{typ}_{N}"]=[round(float(X),7),round(float(logE),7)]
  if N>=200: ck("two_distinct_macroprofiles_same_band_fraction",abs(X-.5)<.013)
# Uniform small/large decay and arbitrarily tiny deficits, evaluating compensated 1-cos exactly as 2 sin^2.
for N in (19,42,99,211):
 m,w=band(N); b=w.sum()/N
 for deficit in (.09,.006,1e-9,1e-17,1e-90,1e-240):
  a=(np.arange(N)+.5)/N*.05*math.sqrt(deficit)/N
  d=np.abs(a[:,None]-a[None,:]); dd=d[np.triu_indices(N,1)]; loss=0.
  for mm,ww in zip(m,w): loss+=ww*np.sum(4*np.sin(np.pi*mm*dd)**2)/(N*N*w.sum())
  ck("ultra_saturation_true_band_compensated",0<loss<deficit)
  DD=N*math.log(N)-logDelta2(a); T=N**2*(math.log(N)+.5*math.log(1/deficit))
  ck("edge_jitter_discriminant_scale_sanity",.7<DD/T<2.1)
print(json.dumps({"checks":checks,"total_checks":sum(checks.values()),"true_ordered_distances_in_moving_packet_controls":alloc,
 "close_node_improvement_nonempty":phase_saves,"max_relative_log_resultant_error":mismatch,
 "macro_one_and_two_cluster_examples_X_D_over_speed":geom},indent=2,sort_keys=True))
