"""Actual fixed-map conductor, original hard labels, true annuli and total-degree table.
The asymptotic/Lindemann-Weierstrass claims remain analytic, not fitted to these arrays."""
import argparse,math,json,random,itertools
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
import numpy as np
from scipy.special import sici
import mpmath as mp
from verify_foliated_corner import (group,power,mi,det,mv,invmv,mat,L,I)
la=3+math.sqrt(8)
def ck(x,msg):
 if not x:raise ValueError(msg)
def powmod(m,p):
 o=I;a=L
 while m:
  if m&1:o=tuple(i%p for i in mat(o,a))
  a=tuple(i%p for i in mat(a,a));m//=2
 return o
def do_conductor(c,fault):
 rng=random.Random(137914);count=0
 for n in (1,2,3,7,11,35,80):
  N=41**n;M=N*41
  for t in (11,12,13,14):
   m=5*41**(n-1)*t
   ck(5*N<=4*m<=7*N,'actual difficult clock not in band')
   V=tuple(v%M for v in mi(powmod(m,M)))
   ck(all(i%N==0 for i in V),'not full common 41 order')
   W=tuple((i//N)%41 for i in V);ck(det(W)%41!=0,'wrong 41-primary Smith block')
   if fault=='order':ck(2*n<=n,'adverse confusing group order with its exponent')
   c['maximum_Smith_exponents_actual_band_clocks']+=1
 for m in list(range(52,72))+[2105,2115,2255,2735,2800,2860]:
  n=1 if m<100 else 2;N=41**n;A=mi(power(m))
  for j in range(13):
   w=(rng.randrange(-135,152),rng.randrange(-129,138));x,y=invmv(A,w)
   z=F(w[0]*w[1]+w[0]*y-w[1]*x,2)
   R=(N*z)%1
   ck(R.denominator%41!=0,'true phase has 41 in reduced order')
   if z.denominator%41==0:count+=1
   for s in (1,3,8):
    f=(R.numerator*pow(41,s,R.denominator))%R.denominator
    ck((41**(n+s)*z)%1==F(f,R.denominator),'Frobenius does not change frequency on the true root')
    c['rational_winding_conjugate_checks']+=1
 ck(count>10,'never actually funded cancellation of a 41 denominator')
 c['raw_41_geometry_denominators_cancelled']=count
 for D in (1,2,3,4,5,8,13):
  T=math.lcm(*range(1,D+1))
  for p in (7,11,13,17,19,23,29,31,37,43,47,53):
   for j in range(1,D+1):
    if (p-1)%j:continue
    k=pow(41,T,p)
    ck(pow(k,(p-1)//j,p)==1,'fixed bounded-degree coefficient subfield')
    c['finite_Frobenius_subfield_tests']+=1
def mask(c):
 for m in (3,4,5):
  D,S=group(m);g=sorted(S);den=math.lcm(*[D//math.gcd(D,a,b) for a,b in g])
  s=D//den;g=np.array(g,dtype=np.int64)//s
  arr=np.empty((m,len(g),2),dtype=np.int64);arr[0]=g
  for i in range(1,m):arr[i]=(arr[i-1]@np.array([[3,-2],[-4,3]]))%den
  prim=np.ones(len(g),dtype=bool)
  for i in range(1,m):prim &= np.any(arr[i]!=g,axis=1)
  chosen=np.where(prim)[0]
  # Original circular mask on every displacement in G, then original full union over lags (not a private flagged term).
  mark=np.zeros((den,den),dtype=bool);v=(arr+den//2)%den-den//2
  e=np.all(v@np.array([[3,-2],[-4,3]]) ==np.roll(v,-1,axis=0),axis=2)
  H=(m+1)//2
  use=np.any(np.array([np.all(np.roll(e,-i,axis=0)[:H],axis=0) for i in range(m)]),axis=0)
  use &= ~np.all(e,axis=0);mark[g[:,0],g[:,1]]=use
  A=mi(power(m));actions=[]
  for x,y in g.tolist():
   w0,w1=mv(A,(x,y));ck(w0%den==0 and w1%den==0,'unlifted true root')
   w0//=den;w1//=den;actions.append(F(w0*w1*den+w0*y-w1*x,2*den))
  # Specialize to N=41 at the same actual small group; not an asymptotic canonical level test.
  Q=math.lcm(*[(41*a).denominator for a in actions]);ck(math.gcd(Q,41)==1,'shared changed usable conductor')
  ang1=np.array([int((41*a%1)*Q) for a in actions]); ang2=np.array([int((41**3*a%1)*Q) for a in actions])
  old=np.zeros(Q,dtype=np.int64);new=old.copy()
  sites=chosen if m<5 else chosen[::127]
  for ix in sites:
   dif=(g[ix]-arr[:,chosen,:])%den
   keep=mark[dif[:,:,0],dif[:,:,1]].any(axis=0)&~np.all(dif==0,axis=2).any(axis=0)
   j=chosen[keep];c['true_primitive_pair_candidates']+=len(chosen);c['true_unmarked_half_union_accepted']+=len(j)
   old+=np.bincount((ang1[ix]-ang1[j])%Q,minlength=Q)
   new+=np.bincount((ang2[ix]-ang2[j])%Q,minlength=Q)
  P=pow(41,2,Q);ex=np.zeros_like(old);ex[(P*np.arange(Q))%Q]=old
  ck(np.array_equal(new,ex) and np.sum(old)>0,'complete accepted histogram did not undergo common map')
  c['full_hard_masks_conjugated_componentwise']+=int(np.sum(old>0))
def gev(c,fault):
 js=np.arange(-35,36);ss=np.arange(-54,55)
 def h(t):
  z=la**t
  return sici(z)[0]-sici(z/la)[0]
 t=math.log(3)/math.log(la);hv=h(t-ss);ratio=[]
 for j in range(5,20):
  a=float(np.sum(hv*h(t-j+ss)));b=float(np.sum(hv*h(t-(j+1)+ss)))
  ck(a>0 and b/a>1/la,'positive limiting projective ratios')
  ratio.append(b/a)
 ck(len(set(round(x,10) for x in ratio))==len(ratio),'distinct real annulus rays')
 c['annular_positive_distinct_directions']=len(ratio)
 r=math.log(41)/math.log(la);b0=math.log(math.pi/math.sqrt(2))/math.log(la)
 def field(n):
  T=r*n+b0;u=int(T);fr=T-u;hvec=h(fr-ss);coords=[]
  ds=2*u+js;ks=[]
  for d in ds.tolist():
   k=1
   if d%5==0:
    d//=5;k=41**2
    while d%41==0:d//=41;k*=41**2
   ks.append(k)
  for ep in (0,1):
   x=0
   for j,k in zip(js,ks): x+=k*float(np.sum(hvec*h(fr-(j+ep)+ss)))
   coords.append(x)
  return coords
 rows_seen=set()
 for H in (1,2,3):
  groups=[];prev=17
  for d in range(H,-1,-1):
   one=[];prev_rat=[]
   for n in range(prev+15+(3-prev-15)%6,8000,6):
    if n<prev+15:continue
    a,b=field(n)
    if abs(a)<7 or abs(a)>9000:continue
    frac=b/a
    if not -.8<frac<3.1 or any(abs(frac-z)<.12 for z in prev_rat):continue
    rows_seen.add(n);one.append((n,(a/100,b/100)));prev_rat.append(frac);prev=n
    if len(one)==d+1:break
   ck(len(one)==d+1,'did not reconstruct an ordered true arithmetic progression')
   groups.append(one)
  rows=sum(groups,[]);degrees=sum([[d]*(d+1) for d in range(H,-1,-1)],[])
  exp=[(d-v,v) for d in range(H,-1,-1) for v in range(d+1)]
  if fault=='collapse':rows=[(n,(a,a)) for n,(a,b) in rows]
  with mp.workdps(105):
   mat0=[[mp.mpf(a)**p*mp.mpf(b)**q for p,q in exp] for n,(a,b) in rows]
   leading=mp.mpf(1);cnt=0
   for d in range(H,-1,-1):
    b=mp.matrix([[mat0[i][j] for j in range(cnt,cnt+d+1)] for i in range(cnt,cnt+d+1)])
    leading*=mp.det(b);cnt+=d+1
   ck(abs(leading)>mp.mpf('1e-37'),'collapse of real irreducible homogeneous blocks')
   @lru_cache(None)
   def normalized(rem):
    if not rem:return 0,mp.mpf(1)
    i=len(rows)-len(rem);vals=[]
    for j,k in enumerate(rem):
     e,v=normalized(rem[:j]+rem[j+1:]);vals.append((degrees[k]*rows[i][0]+e,(-1)**j*mat0[i][k]*v))
    e=min(z for z,_ in vals);return e,sum(y*mp.mpf(41)**(-2*(z-e)) for z,y in vals)
   ex0,z=normalized(tuple(range(cnt)))
   ck(ex0==sum(rows[i][0]*degrees[i] for i in range(cnt)),'wrong minimal radial exponent')
   ck(abs(z-leading)<abs(leading)*mp.mpf('1e-13'),'actual scaled total-degree determinant')
   c['true_annulus_total_degree_monomial_rows']+=cnt;c['true_annulus_total_degree_entries']+=cnt**2
   c['nontrivial_radial_DP_cofactors']+=normalized.cache_info().currsize
 c['distinct_exponent_progression_samples']=len(rows_seen)
def main():
 a=argparse.ArgumentParser();a.add_argument('--fault',choices=('order','collapse'));x=a.parse_args();c=Counter()
 do_conductor(c,x.fault);mask(c);gev(c,x.fault);print(json.dumps(dict(sorted(c.items())),indent=2))
if __name__=='__main__':main()
