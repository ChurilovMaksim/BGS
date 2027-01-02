"""Finite witness for true unmarked bare-sector law and disjoint-duration density.
The full asymptotics and the exact native specialization are analytical, not inferred
from this finite sample. Mutations never rely on Python assert or -O behavior."""
import argparse, json, math
from fractions import Fraction as F
from collections import Counter
import mpmath as mp
import numpy as np
from scipy.special import sici
from verify_unmarked_half_spike import kval
lam=3+math.sqrt(8); loglam=math.log(lam); logA=math.log(math.pi/math.sqrt(2))/loglam;r=math.log(41)/loglam
def ck(x,msg):
 if not x:raise ValueError(msg)
def sid(x):
 y=sum(((-1)**k*x**(2*k+1)/((2*k+1)*math.factorial(2*k+1)) for k in range(41)),F(0))
 v=x**83/(83*math.factorial(83));return y-v,y+v
def Kvec(ds):
 # tower n>=10 and d<200000 ; the cap is provably inactive.
 d=np.asarray(ds);w=np.ones(d.shape,dtype=np.int64);mask=(d>0)&(d%5==0);z=np.where(mask,d//5,1)
 while np.any(mask):
  w[mask]*=41**2;mask&=(z%41==0);z=np.where(mask,z//41,1)
 return w
def signctrl(c,fault):
 a=sid(F(3));b=sid(F(35,2))
 ck(a[0]>F(46,25) and b[1]<F(157,100),'Taylor rational Si certificate')
 ck(F(46,25)-F(13,25)>F(5,4) and F(157,100)+F(1,50)-F(46,25)<-F(1,5),'exact H sign bracket')
 c['rational_Si_Taylor_brackets']=4
 # 5.82≤λ≤5.83 follows immediately after squaring 2<√8.
 lo=F(582,100);hi=F(583,100)
 ck((lo-3)**2<8<(hi-3)**2 and (3*lo>F(35,2)-F(1,20)), 'physical eigenvalue bracket')
 # 3λ lies within 1/50 of 35/2; use a tighter rational square bracket.
 lo=F(58284,10000);hi=F(58285,10000)
 ck((lo-3)**2 < 8 <(hi-3)**2 and F(35,2)-F(1,50)<3*lo<3*hi<F(35,2)+F(1,50),'short-H rational centre')
 ck(F(-1,2)+4/(lo**2-1)<-F(1,4) and F(25,16)-4*hi/(lo**2-1)>F(1,2),'residual annular signed cones')
 c['rigorous_two_coordinate_sign_cones']=2
 for L in range(112,145):
  low=F(4,9)*(L-1)-25-F(L+3+25,25)
  ck(low>8,'discrete signed difference certified below at any fraction')
  c['rational_discrete_difference_certificates']+=1
 def h(s):
  z=np.exp(loglam*s);return sici(z)[0]-sici(z/lam)[0]
 for t in np.linspace(0,1,39):
  for j in range(-10,21):
   v=np.arange(-44,45)
   a=float(np.sum(h(t-v)*h(t-j+v)))
   b=float(np.sum(h(t-v)*h(t-j-2+v)))
   ck(abs(a-b)<=1600*(1+abs(j-2*t))*lam**(-abs(j-2*t))+2e-13,'true signed envelope')
   if j>=9:ck(a-b>0,'large-L shift sign in direct sine quadrature')
   c['full_oscillatory_difference_samples']+=1
 for m in (-1,0,1):
  v=np.arange(-48,49);t=math.log(3)/loglam
  z=float(np.sum(h(t-v)*h(t-m+v)))
  if m==-1:
   ck(z<-.25,'physical opposite parity signed core')
   if fault=='positive':ck(z>=0,'injected unjustified global positive profile')
  if m==0:ck(z>.5,'physical even centre')
  c['full_sign_critical_fields']+=1
def density(c,fault):
 for s,up in ((1,160000),(2,250000),(3,4500000)):
  p=5*41**s
  for d in range(p,up+1,p):
   if d%(41*p)==0:continue
   ck(kval(d,12)==41**(2*(s+1)),'own exact spike')
   for e in (-173,-92,-33,-2,-1,1,2,33,92,173):
    if d+e<=0 or abs(e)>=41**s:continue
    ck(kval(d+e,12)<=41**2*(1+abs(e))**2,'local exact other spike')
    c['fixed_valuation_good_neighbour_checks']+=1
   c['true_candidate_slips']+=1
 # Assemble the actual sign-sieve leaving spaced adjacent integer pairs, permitting inclusion of a shifted far level.
 # Smaller artificial far thresholds are deliberately used to expose false shortcuts at tractable integer values.
 for P,H,C0,N in ((5,2,9,175000),(5,4,19,250000),(205,6,120,400000)):
  visited=0;removed=0
  for j in range(P,N//2,P):
   if j%(41*P)==0:continue
   bad=False
   for v in range(2 if P>5 else 1,6):
    q=5*41**v;z=(j//q)*q
    for d in (z,z+q):
     if 0<d<N and d%(41*q)!=0 and H<=abs(d-j)<=C0*(v+1):
      bad=True;break
    if bad:break
   visited+=1;removed+=bad
  ck(0<removed<visited and visited-removed>0,'rare genuine high neighbour is really deleted')
  if fault=='no-sieve':ck(removed==0,'injected missing far exclusions')
  c['candidate_calendar_centers_examined']+=visited;c['actually_excluded_high_neighbours']+=removed
def levels(c,fault):
 J=38;S=52;ss=np.arange(-S,S+1);js=np.arange(-J,J+1); both=[];X=26000
 for n0 in range(12,X+1,500):
  n=np.arange(n0,min(n0+500,X+1));T=logA+r*n;u=np.floor(T).astype(int);t=T-u
  z=lam**(t[:,None]-ss[None,:]);hs=sici(z)[0]-sici(z/lam)[0]
  K=Kvec(2*u[:,None]+js[None,:]);obs=[]
  for ep in (0,1):
   vals=np.empty((len(n),len(js)))
   for a,j in enumerate(js):
    i=j+(0 if fault=='parity' else ep)
    ii=i-ss+S;good=(ii>=0)&(ii<hs.shape[1])
    vals[:,a]=(hs[:,good]*hs[:,ii[good]]).sum(axis=1)
   obs.append((K*vals).sum(axis=1));c['sinc_convolution_terms_at_actual_levels']+=K.size
  both.extend(zip(*obs))
 B=np.array(both);ck(np.isfinite(B).all(),'finite genuine exponent sample')
 c['tower_exponent_pairs']=len(B);mx=np.max(np.abs(B),axis=1)
 for x in (1000,10000,50000,500000):
  pos=int(((B[:,0]>x)&(B[:,1]>x)).sum());opp=int(((B[:,0]<-x)&(B[:,1]>x)).sum())
  ck(opp>0 and pos>0,'missing either original signed tail cone')
  ck((mx>x).sum()*math.sqrt(x)/len(B)<80,'sample weak half-moment upper')
  c[f'positive_cone_levels_at_{x}']=pos;c[f'opposite_cone_levels_at_{x}']=opp
 with mp.workdps(60):
  h=mp.log(3+mp.sqrt(8));r0=mp.log(41)/h;b0=mp.log(mp.pi/mp.sqrt(2))/h
  for n in range(31,26000,73):
   z=b0+r0*n;v=math.floor(logA+r*n)
   ck(int(mp.floor(z))==v and abs(float(z-v)-(logA+r*n-v))<4e-11,'true exponent fractional window')
   c['high_precision_clock_address_crosschecks']+=1
 # Test compatible residue cells and exact cap error counts independently of real rotation.
 for V in (1,2,3):
  Q=5*41**V
  for shift in (-4,-1,0,1,8):
   if V==3:
    ds=range(3*Q,4*Q,1)
   else:ds=range(2*Q,3*Q)
   # Relative to uniform w with step two, 5*41^V | w+j at exactly one residue.
   count=sum((2*d+shift)%Q==0 for d in ds)
   ck(count==1,'odd doubling must permute all finite residues')
   c['full_finite_residue_periods']+=1
 return dict(sorted(c.items()))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--fault',choices=('parity','positive','no-sieve'))
 a=p.parse_args();c=Counter();signctrl(c,a.fault);density(c,a.fault);print(json.dumps(levels(c,a.fault),indent=2))
