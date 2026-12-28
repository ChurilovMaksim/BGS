#!/usr/bin/env python3
"""Independent finite checks of the fold-budgets and quasipolynomial conic transfer; distinct analytic claims are labeled."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import itertools,math,json
from collections import Counter
import numpy as np
from scipy.linalg import expm
def check(c,k,out):
    if not c:raise RuntimeError(k)
    out[k]+=1
fold=Counter();cone=Counter()
for m in [4,6,8,9,10,12]:
 ds=[p for p in range(1,m) if not m%p]
 def mask(x,p,t):
    return sum(len(set(x[i::p]))>1 for i in range(p))<=t*p
 def lf(x):
    return tuple((6*x[i]-x[(i-1)%m]-x[(i+1)%m])%3 for i in range(m))
 for t in (F(0),F(1,4),F(2,5)):
    fs={p:set() for p in ds}
    for x in itertools.product(range(2),repeat=m):
       ps={p for p in ds if mask(x,p,t)}
       for p in ps:
          check({q for q in ds if not q%p}<=ps,'exact_raw_split_columns_with_floors',fold)
          fs[p].add(lf(x))
    for p,q in itertools.product(ds,repeat=2):
       if not q%p:check(fs[p]<=fs[q],'complete_force_images_nest_without_injectivity',fold)
    primes=[q for q in ds if all((m//q)%k for k in range(2,math.isqrt(m//q)+1))]
    check(set.union(*fs.values())==set.union(*(fs[q] for q in primes)),'exact_prime_maximal_force_image_union',fold)
rng=np.random.default_rng(763414)
for n in [5,7,9,11]:
 v=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));v[0,0]=0
 masks=[rng.random((n,n))<x for x in [.5,.4,.35]]
 union=np.logical_or.reduce(masks)
 for g in masks+[union]:
    vals=np.fft.fft2(g*v)
    check(abs(np.mean(abs(vals)**2)-np.sum(abs(g*v)**2))<5e-12,'normalized_nonzero_Parseval_no_grid_factor',fold)
 check(np.sum(abs(union*v)**2)<=sum(np.sum(abs(g*v)**2) for g in masks)+1e-12 and np.sum(abs(union*v)**2)<=sum(np.max(abs(np.fft.fft2(g*v)))**2 for g in masks)+1e-12,'positive_union_energy_bound_after_normalization',fold)
 check(abs(sum(np.sum(g*v) for g in masks)-np.sum(union*v))>1e-4,'overlapping_signed_union_not_sum_negative_control',fold)
for n in [50,127,1031,3001,7001]:
 avg=F(0)
 for m in range(n,2*n):
    x=m
    for p in range(2,math.isqrt(x)+1):
       if x%p==0:
          avg+=F(1,p)
          while x%p==0:x//=p
    if x>1:avg+=F(1,x)
 check(float(avg/n)<.65+sum(1/k for k in range(2,2*n+1))/n,'clock_count_multiple_reciprocal_not_spectral_weight',fold)
def V(M):return 16*math.log1p(M/10**6)**2
def ty(k,c):
 u=k+c/math.sqrt(2);s=k-c/math.sqrt(2)
 return abs(k)+abs(c)/math.sqrt(2),(1 if abs(s)>=2*abs(u) else -1 if abs(s)<=abs(u)/2 else 0)
for k,c in itertools.product(range(-43,44),range(-37,38)):
 if not(k or c):continue
 M,t=ty(k,c);core=int(M/100); tk=3*k+2*c;tc=4*k+3*c
 for x,y in itertools.product(range(-core,core+1),repeat=2):
    if abs(x)+abs(y)/math.sqrt(2)>M/100:continue
    M1,t1=ty(tk+x,tc+y)
    penalty=min(V(M)-V(M/4),V(2*M)-V(M),V(M))
    check(t1*V(M1)-t*V(M)<=-penalty+1e-22,'finite_centered_conic_core_weight_decrease',cone)
 if t:check(M<=4*abs(c)+1e-14,'endpoint_weights_cost_only_vertical_height',cone)
grid=np.arange(64)/64;X,Y=np.meshgrid(grid,grid,indexing='ij')
r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
g=np.cos(14*np.pi*X)+r(X)/10+r(X)*np.sin(2*np.pi*X)/100+r(X+.5)*(-.6*np.cos(2*np.pi*Y)+.8*np.sin(2*np.pi*Y))/100-.1
C=np.fft.fft2(g)/g.size
mom=sum(2*np.pi*(abs(k)+abs(l))*abs(C[k%64,l%64]) for k in range(-9,10) for l in [-1,0,1])
check(mom<50 and math.sqrt(2)*mom<71,'actual_fourier_first_moment_direct_DFT',cone)
for n in [9,15,41]:
 j=np.arange(n);A=np.zeros((n,n),complex)
 for k,l in itertools.product(range(-9,10),[-1,0,1]):
    A[j,(j+l)%n]+=C[k%64,l%64]*np.exp(2j*np.pi*k*(j/n+l/(2*n)))
 Xa,Ya=np.meshgrid(j,j,indexing='ij');M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*Xa*Xa-2*Xa*Ya+3*Ya*Ya))%n)/n)/np.sqrt(n)
 def W(k,c):
    out=np.zeros((n,n),complex);out[j,(j+c)%n]=np.exp(2j*np.pi*k*(j/n+c/(2*n)));return out
 for t in [1e-80,.013]:
    U=expm(1j*n*t*A)@M
    for k,c in [(1,0),(-2,1),(3,-1),(-1,-1)]:
       S=U@W(k,c)@U.conj().T
       modes=np.array([np.fft.fft(S[j,(j+b)%n])/n for b in j])
       check(abs(np.sum(abs(modes)**2)-1)<5e-14,'true_native_Weyl_column_l2_not_l1',cone)
       # Derivative: two Weyl orderings differ by the exact sine; phase convention is ordinary midpoint.
       for h,l in [(0,1),(2,0),(-1,1)]:
          Wn=W(h,l);Wt=W(k,c)
          cm=np.linalg.norm(Wn@Wt-Wt@Wn,'fro')/math.sqrt(n)
          check(abs(cm-2*abs(math.sin(math.pi*(h*c-k*l)/n)))<5e-14,'physical_finite_Weyl_commutator_lift_modulus',cone)
coeff=sum((F(10-j,10+3*j) for j in range(1,10)),F(0))/10
check(coeff==F(8748156177,37085148100) and coeff>F(2358,10000),'exact_nine_tier_layer_cake_gain',cone)
check((F(233,100000)-F(1,500))*F(8,10)>F(25,100000)>50*F(1,500)**2,'two_sided_entropy_endpoint_margin',cone)
print(json.dumps({'fold_scale':dict(fold),'true_weyl_cone':dict(cone),'scope':'finite checks of formulas, not asymptotic numerical extrapolation'},sort_keys=True))
