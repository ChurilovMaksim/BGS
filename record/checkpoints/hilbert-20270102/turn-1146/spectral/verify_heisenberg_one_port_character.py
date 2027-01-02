"""Finite exact branching, root-string, full band CUE cumulant and U(2) inverse replay."""
import itertools as it
import json
import math
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def dimension(la):
    m=len(la)
    return math.prod(la[i]-la[j]+j-i for i in range(m) for j in range(i+1,m))//math.prod(j-i for i in range(m) for j in range(i+1,m))

def children(la):
    return it.product(*(range(b,a+1) for a,b in zip(la,la[1:])))

def parts(k,maxpart=None):
    if k==0: yield ()
    else:
        for j in range(1,min(k,k if maxpart is None else maxpart)+1):
            for tail in parts(k-j,j): yield (j,)+tail

def center_dist(la):
    h={}
    for mu in children(la):
        a=sum(la)-sum(mu); h[a]=h.get(a,0)+dimension(mu)
    return h

def ceil_sqrt(x):
    j=math.isqrt(x.numerator//x.denominator)
    return j if F(j*j)==x else j+1

sig=pair=levels=both=small=0; observed=(F(1),None); res=[]
for n in range(2,9):
  for k in range(0,8):
    for pos in parts(k):
     for neg in parts(k):
      if len(pos)+len(neg)>n: continue
      la=pos+(0,)*(n-len(pos)-len(neg))+tuple(-i for i in reversed(neg)); d=dimension(la)
      h=center_dist(la); assert sum(h.values())==d and sum(a*b for a,b in h.items())==0
      v=F(sum(a*a*b for a,b in h.items()),d)
      C=sum(a*a+(n-1-2*i)*a for i,a in enumerate(la))
      assert v==F(C,n*(n+1)) and C<=2*k*k+2*k*n
      q=F(h.get(0,0),d); W=1+v; M=ceil_sqrt(32*W)
      assert q>=1/(2048*W*M)
      assert q>=1-F(2*k,n)
      if q<observed[0]: observed=(q,(n,k,la))
      sig+=1
      if n<=5 and k<=5:
         h2={}
         for mu in children(la):
             a=-sum(mu)
             for nu in children(mu):
                 key=(a,sum(mu)-sum(nu)); h2[key]=h2.get(key,0)+dimension(nu)
         assert sum(h2.values())==d
         assert all(x==h2[(b,a)] for (a,b),x in h2.items())
         bounded=sum(x for (a,b),x in h2.items() if a*b<0 and abs(a)<=M)
         assert bounded <= 2*M*h.get(0,0)
         if q<F(1,8): assert F(bounded,d)>=1/(1024*W)
         pair+=1
for n,k in [(12,15),(15,26),(30,45),(45,70)]:
    la=(k,)+(0,)*(n-2)+(-k,); h=center_dist(la); d=dimension(la)
    q=F(h[0],d); assert sum(h.values())==d
    res.append(dict(N=n,k=k,q=float(q)));levels+=1
# Exact circle Dom/phase inverse for N=2, all rational cosines. Haar projection
# average of the spin-j character is P_j(2|a|^2-1); derive P_j recursively.
def padd(a,b):
    return [(x+y) for x,y in it.zip_longest(a,b,fillvalue=0)]
def scale(a,c): return [x*c for x in a]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
     for j,y in enumerate(b): c[i+j]+=x*y
    return c
def integ(a): return sum(F(x,i+1) for i,x in enumerate(a))
for co in [F(i,8) for i in range(-8,9)]:
    x=[F(1),-4*(1-co),4*(1-co)]; pp=[F(1)]; p=x
    ch0=F(1); ch=1+2*co
    for j in range(1,13):
        assert integ(p)==ch/F(2*j+1)
        # Exact unbiased squared trace for an arbitrary closed relative angle.
        Tv=2+(2*j+1)*integ(p)-(2*j-1)*integ(pp)
        assert Tv==2+ch-ch0;both+=1
        pp,p=p,scale(padd(scale(mul(x,p),2*j+1),scale(pp,-j)),F(1,j+1))
        ch0,ch=ch,2*co*ch-ch0
# cumulant logdet expansion via ordered set partitions, traces computed by
# intersection of cyclically shifted finite projection index intervals.
partitions=[]
for r in range(1,5):
    for b in it.product(range(r),repeat=4):
        if len(set(b))==r: partitions.append((r,b))
def cumul4(n,m,l):
    vals=[m,-m,l,-l]; total=F()
    for r,b in partitions:
        shifts=[0]*r
        for bi,a in zip(b,vals): shifts[bi]+=a
        sums=[0]+list(it.accumulate(shifts))
        tr=max(0,n+min(sums)-max(sums))
        total+=F((-1)**(r+1)*tr,r)
    assert total.denominator==1
    return total.numerator
def ww(n,m): return 16*max(F(),1-4*abs(F(m,n)-F(3,2)))**2
cov=0; variances=[]
for n in [2,3,4,8,13,22,32,49,64]:
    inds=[m for m in range(1,2*n) if ww(n,m)]
    mean=sum(ww(n,m)*min(n,m) for m in inds)/(n*n)
    var=F()
    for m in inds:
     for l in inds:
        u=cumul4(n,m,l); assert abs(u)<=26*n
        co=u+(min(m,n)**2 if m==l else 0)
        if m==l: assert co>=0
        cov+=1; var+=ww(n,m)*ww(n,l)*co/F(n**4)
    if n>=2: assert var>=0
    variances.append(dict(N=n,mean=float(mean),N_var=float(n*var)))
# Adverse families: determinant sector is invisible; for N=2, q->0 as
# bandwidth/N->infinity, so a uniform bound without an A dependence is false.
for j in range(1,129):
   assert center_dist((j,j)).get(0,0)==0
   h=center_dist((j,-j)); assert F(h[0],sum(h.values()))==F(1,2*j+1)
   small+=2
print(json.dumps(dict(balanced_signatures=sig,two_coordinate_exact_root_strings=pair,
 heisenberg_edges=res,finite_U2_conditional_inverse_checks=both,
 minimum_checked_q=dict(q=str(observed[0]),signature=observed[1]),
 exact_band_pair_covariances=cov,canonical_CUE=variances,
 adverse_uniform_or_unbalanced_claims=small),indent=2))
