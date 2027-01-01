"""Independent reconstruction of moving coordinate-detection histories and sparse envelope."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from math import comb,log,exp,ldexp
import numpy as np
import json

def count(m,k,h,T):
 def C(a,b):return comb(a,b) if a>=b>=0 else 0
 return comb(k,h)*sum((-1)**j*comb(h,j)*C(m-1-(k-h)*T-j*T,k-1) for j in range(h+1))
def main():
 rng=np.random.default_rng(746113); part=rword=fact=times=cens=hcoeff=pair=tilts=shift=0.; worst=wn=0.
 for n in (3,4,7,9):
  for scenario in range(3):
   U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] if scenario!=1 else np.roll(np.eye(n,dtype='complex'),1,axis=0); I=np.eye(n,dtype='complex');m=6
   def evaluate(W):
    nonlocal part,rword,fact,times,cens,worst,wn
    total=0j;D=len(W); ident=np.eye(D);labels=rng.permutation(D);powers=[np.linalg.matrix_power(W,j) for j in range(m+1)]
    for i in range(0,D,2):
     A=labels[i:i+2]; dots=[A]+[rng.choice(D,size=(rng.integers(0,min(2,D)+1)),replace=False) for j in range(m-1)]+[A];P=[np.diag(np.isin(np.arange(D),a).astype(float)) for a in dots]; H={};G={}
     for s in reversed(range(m)):
      Hs=P[s].astype(complex);ii=P[s].astype(complex)
      for t in range(s+1,m+1):
       v=W@Hs; b=P[t]@v; Hs=(ident-P[t])@v; H[s,t]=b; G[s,t]=P[t]@powers[t-s]@P[s]
       rec=P[t]@powers[t-s]@P[s]-sum((P[t]@powers[t-u]@P[u]@H[s,u] for u in range(s+1,t)),np.zeros_like(W));assert np.linalg.norm(rec-b)<1e-10;fact+=1
       e=np.linalg.svd(b,compute_uv=False)[0];assert e<1+2e-13;times+=1
     sal=0j
     for bits in product((False,True),repeat=m-1):
      rel=[0]+[j+1 for j,y in enumerate(bits) if y]+[m]; v=P[0].astype(complex); mass=1.;vv=v.copy()
      for a,b in zip(rel,rel[1:]):v=H[a,b]@v;mass*=np.linalg.norm(H[a,b],ord=2)
      for t in range(1,m+1):vv=(P[t] if t==m or bits[t-1] else ident-P[t])@W@vv
      delta=np.linalg.norm(vv-v);assert delta<1e-10;rword+=1;worst=max(worst,delta)
      excess=abs(np.trace(v))-len(A)*mass;wn=max(wn,excess);assert excess<1e-10;sal+=np.trace(vv);cens+=1
     assert abs(sal-np.trace(P[0]@powers[m]@P[0]))<1e-10;part+=1;total+=sal
    return total
   got=evaluate(U); assert abs(got-np.trace(np.linalg.matrix_power(U,m)))<1e-10
   if n<=4:
    got2=evaluate(np.kron(U,U.conj()));assert abs(got2-abs(got)**2)<1e-10;pair+=1
 for m in range(1,15):
  for T in (1,2,3,5,9):
   d={}
   for bits in product((0,1),repeat=m-1):
    s=(0,*[j+1 for j,y in enumerate(bits) if y],m);key=(len(s)-1,sum(v-u<=T for u,v in zip(s,s[1:])));d[key]=d.get(key,0)+1
   for k in range(1,m+1):
    for h in range(k+1):
     assert d.get((k,h),0)==count(m,k,h,T);hcoeff+=1
 for T in (8,17,32,64,100,150,300):
  for k in (3,7,10):
   m=k*(T+1);assert count(m,k,0,T)==1;assert not count(m,k+1,0,T);shift+=1
  L=log(T)/T;lh=8*T*log(2); rr=exp(-2*L);ce=exp(log(2)-.75*lh);cut=exp(-T*log(2)); sh=ce*(1-cut)+cut;assert sh<=2*cut
  yse=exp(log(2)-lh/2); lg=rr**(T+1)/(1-rr); ss=yse*rr*(1-rr**T)/(1-rr);assert lg+ss<.5;tilts+=2
 print(json.dumps(dict(root_cells=int(part),genuine_complete_records=int(rword),independent_chronological_factors=int(fact),contractivity=int(times),rank_mass=int(cens),tensor_pair_recoveries=int(pair),exact_masked_composition_coefficients=int(hcoeff),cyclic_sharp_examples=int(shift),weighted_tail_envelopes=int(tilts),worst_factor_error=worst,worst_rank_excess=wn),sort_keys=True))
if __name__=='__main__':main()
