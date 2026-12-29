if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math,json,random
import numpy as np


def physical(L,P,e,guard,rng,nwords):
 n=L*P;K=max(2,2*int(np.sqrt(n/(2*L))/2));G=2*guard;lo=P//2-K;hi=lo+2*K;assert 0<=lo-guard<lo<hi<hi+guard<=P
 Q=math.lcm(2*n,L*G,4*n,19);j=np.arange(n,dtype='int64');b=j//P;s=j%P;U0=np.array([rng.randrange(Q)for _ in range(n)],dtype='int64');U1=U0.copy();E=(s>=lo)&(s<hi);G0=(s>=lo-guard)&(s<lo);G1=(s>=hi)&(s<hi+guard);sgn=np.where(((s-lo)%K)<K//2,1,-1);beam=np.where((s-lo)<K,-1,1)
 U0[E]=(b[E]*e*(Q//L)+beam[E]*(Q//19)+(s[E]-lo)%K)%Q;U1[E]=(U0[E]+sgn[E]*(Q//(4*n)))%Q
 for U in (U0,U1):
  U[G0]=(b[G0]*e*(Q//L)+(s[G0]-lo+guard)*(Q//(L*G)))%Q
  U[G1]=(b[G1]*e*(Q//L)+(s[G1]-hi+guard)*(Q//(L*G)))%Q
 # Many arbitrary common entries outside the guard deliberately do NOT have projective covariance.
 assert any((U0[(j+P)%n]-U0[j])%Q!=(e*(Q//L))%Q)
 accepted=dirtypaths=cleanpaths=0
 for _ in range(nwords):
  r=rng.randrange(2,9);exps=[rng.choice((-1,1))for _ in range(r)];shift=[rng.choice((-1,0,1))for _ in range(r-1)];shift+=[-sum(shift)];aa=[rng.randrange(-2,3)for _ in range(r)];h=sum(exps);u=sum(aa);offs=[0]
  for v in shift:offs.append(offs[-1]+v)
  if h==0 or (e*h+u)%L==0 or max(offs)-min(offs)>guard:continue
  # Actual basis-path sums with exact integer Weyl midpoint phases.
  path=j.copy();tot0=np.zeros_like(j);tot1=np.zeros_like(j);touch=np.zeros(n,dtype=bool)
  for d,a,v in zip(exps,aa,shift):
   touch|=E[path];z=a*(2*path+v)*(Q//(2*n));tot0=(tot0+d*U0[path]+z)%Q;tot1=(tot1+d*U1[path]+z)%Q;path=(path+v)%n
  assert np.array_equal(path,j);assert np.array_equal(touch,np.roll(touch,-P));rho=((e*h+u)*(Q//L))%Q
  for tot in (tot0,tot1):assert np.all((np.roll(tot,-P)-tot)[touch]%Q==rho)
  assert np.array_equal(tot0[~touch],tot1[~touch]);assert rho!=0 and (L*rho)%Q==0
  # e-th roots remove the entire dirty part even when the individual histograms are different.
  assert abs(np.sum(np.exp(2j*np.pi*tot0[touch]/Q))-np.sum(np.exp(2j*np.pi*tot1[touch]/Q)))<3e-9
  accepted+=1;dirtypaths+=int(touch.sum());cleanpaths+=int((~touch).sum())
 return n,accepted,dirtypaths,cleanpaths

def arithmetic():
 c=0
 for n in range(6,113):
  N=41**n;L=41**(n//3);P=N//L;e=41**((n//3)//2)+1
  # Integer root envelopes avoid any numerical estimate at enormous N.
  for h in range(1,24):
   R=int(round(N**(1/32)))
   while R**32>N:R-=1
   while (R+1)**32<=N:R+=1
   assert R**32<=N<(R+1)**32
   if h*e>9*R and h*e+9*R<L:
    assert all(0<abs(h*e+a)<L for a in range(-9,10));c+=1
 return c

def run():
 rng=random.Random(34755);xs=[physical(l,p,e,g,rng,t)for l,p,e,g,t in ((5,63,2,11,90),(7,75,3,14,90),(11,83,4,14,90),(13,101,4,15,90),(17,117,6,17,90),(41,41**2,2,5,24))];assert sum(z[1]for z in xs)>200
 return dict(exact_physical_guard_cells_words_dirty_clean=xs,exact_signed_nonzero_degree_words=sum(z[1]for z in xs),exact_dirty_position_path_checks=sum(z[2]for z in xs),exact_clean_position_path_checks=sum(z[3]for z in xs),exact_nonalias_scale_checks=arithmetic(),native_dimension_41_cubed_included=xs[-1][0],scope='True finite label/midpoint paths, arbitrary noncovariant common complements and all signs. Arrays are nonnative; no actual large quantum matrix was substituted and no finite simulation proves the all-orders limit.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
