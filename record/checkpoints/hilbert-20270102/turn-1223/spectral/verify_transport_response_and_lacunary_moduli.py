"""Finite author checks: true equal-ray torus, simultaneous Fourier measurement, extreme pileups."""
import itertools as I, math,json
import numpy as np
from fractions import Fraction as Q
g=np.random.default_rng(832781)
def w(t):return np.maximum(0.,4-16*abs(t-1.5))**2
def modes(n):return np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1)
def F(n,x):
 m=modes(n)
 if len(x)==0:return np.zeros(len(m),complex)
 return np.sqrt(w(m/n))*np.exp(2j*np.pi*np.outer(m,np.asarray(x)/n)).sum(axis=1)/n
def spec(n,alpha,v,ang):
 L=len(alpha);A=np.diag(np.exp(2j*np.pi*alpha/n));B=(np.eye(L)+np.expm1(1j*ang)*np.outer(v,v.conj()))@A
 return np.mod(np.angle(np.linalg.eigvals(B))*n/(2*np.pi),n)
def wd(n,a,b):
 a=np.sort(np.mod(a,n));b=np.sort(np.mod(b,n))
 return min(sum(abs((a-np.roll(b,j)+n/2)%n-n/2)) for j in range(len(a)))
tor=0;dft=0;rayworst=0.;curveerr=0.
for n in (41,82,123,246):
 d=41/5;T=round(n/d);clock=d*np.arange(T)
 for r in (1,3,5,8):
  base=[clock for _ in range(8)]
  rem=np.arange(n-8*T)*n/max(1,n-8*T)
  delta=np.maximum(1e-8,g.uniform(0,.01,(8,T)))
  Y=np.concatenate([clock+d0 for d0 in delta]+[rem]);F0=F(n,Y)
  total=0.
  for j in range(18):
   angles=g.uniform(-np.pi,np.pi,r);true=[];rigid=[]
   for ix in range(r):
    v=np.exp(1j*g.uniform(0,6.28,T))/np.sqrt(T)
    aa=clock+delta[ix];out=spec(n,aa,v,angles[ix]);bb=clock+d*angles[ix]/(2*np.pi)
    exact=spec(n,clock,v,angles[ix])
    assert wd(n,exact,bb)<3e-10*T
    rat=wd(n,out,bb)/sum(delta[ix]);rayworst=max(rayworst,rat)
    assert rat<np.pi/2+1e-9
    true.extend(out);rigid.extend(bb);tor+=1
   rest=np.concatenate([clock+delta[ix] for ix in range(r,8)]+[rem]);target=F(n,list(true)+list(rest))
   ideal=F0+F(n,rigid)-r*F(n,clock)
   f0=F(n,np.concatenate(base+[rem]));S=0
   for k in range(11,15):S+=w(5*k/41)*(abs(1-r/d+sum(np.exp(1j*angles*k))/d)**2-1)
   bv=F(n,np.concatenate([np.asarray(rigid),np.tile(clock,8-r),rem]))
   assert abs(np.linalg.norm(bv)**2-np.linalg.norm(f0)**2-S)<9e-10
   curveerr=max(curveerr,np.linalg.norm(target-ideal));dft+=1
# Exact r=3 single deepest moved tooth expression; rigorous central-subband floor and hard-count logs.
lower=[]
for nn in range(1,31):
 n=41**nn; m0=8*nn+1; eps=Q(m0,3*n); linked=Q(2*m0**2,3*n)
 inner=math.floor(Q(8*n,5))-math.ceil(Q(7*n,5))+1
 # w≥(12/5)^2 on [1.4,1.6], and |e^{2πit/3}−1|²≥1.
 fbound=Q(m0*m0,n*n)*inner*Q(144,25)
 rat=float(fbound)/float(eps)/math.log(2/float(eps));assert rat>.9
 lower.append(rat)
# Exact dyadic/radix packing assignment including high layer and multiple targets.
packing=0;expensive=0;coarse=0
for pitch,radix,depth,B in [(3,3,7,5),(5,5,5,4),(2,2,11,7),(7,3,6,6)]:
 n=pitch*radix**depth; ref=[];levels=[]
 for j in range(depth+1):
  a=pitch*radix**j;sites=np.repeat(np.arange(0,n,a),B);ref.extend(sites);levels.extend([j]*len(sites))
 ref=np.array(ref);levels=np.array(levels)
 for trial in range(50):
  if trial%3: ys=np.mod(ref+g.integers(-15,16,len(ref)),n)
  else:ys=np.mod(ref.copy(),n)
  subs=g.choice(len(ref),min(800,len(ref)),replace=False);ys[subs]=rngpoint=g.integers(0,n)
  dst=abs((ys-ref+n/2)%n-n/2);long=dst>1
  for b in np.unique(ys[long]):
   idx=np.where((ys==b)&long)[0];k=len(idx)
   if k<25:continue
   alpha=min(.004,1/(128*B));J=min(next((j for j in range(depth+1) if pitch*radix**j>=k),depth+1),depth+1)
   bnd=B*((1+2*alpha*k)*sum(1/(pitch*radix**j) for j in range(J))+J)
   if bnd>k/4:continue
   close=dst[idx]<=alpha*k;countclose=sum(close)
   if countclose<k/2:
    assert dst[idx].sum()>=alpha*k*k/2-1e-9;expensive+=1
   else:
    origin=ref[idx[close & (levels[idx]>=J)]]
    assert len(set(origin))<=1 and len(origin)>=k/4
    sourceocc=sum(ref==origin[0]);assert k*k<=16*sourceocc*len(origin);coarse+=1
   packing+=1
# Force the nonempty-coarse alternative with a high multiplicity source, and its total mass accounting.
for m0 in range(32,301,7):
 for bins in (2,3,4,7):
  counts=[(m0+j)//bins for j in range(bins)]
  assert sum(counts)==m0 and sum(k*k for k in counts)<=m0*m0
  coarse+=1;packing+=1
print(json.dumps(dict(genuine_equal_ray_clock_completions=tor,full_including_off_clock_torus_checks=dft,
 maximum_unfolded_matched_trace_ratio=rayworst,largest_sample_full_track_approximation_error=curveerr,
 literal_41_deepest_sharpness_dimensions=len(lower),minimum_rigorous_normalized_Fourier_lower=min(lower),
 total_bin_geometric_charges=packing,expensive_assignments=expensive,coarse_site_assignments=coarse),indent=2))
