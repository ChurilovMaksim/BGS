if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from hashlib import sha256
from pathlib import Path
from itertools import product
from fractions import Fraction
from math import factorial, comb
import json
import numpy as np
FROZEN='426b12eb0f16435533fac52a3ef3789111fc8814a89b4258afebb22d5675f236'

def steps(xs):
 return abs(xs[0])**2

def main():
 p=Path(__file__).parent/'native_binary_fourier_frame_subfraction_tomography.md';assert sha256(p.read_bytes()).hexdigest()==FROZEN
 r=np.random.default_rng(20270101);c=Counter();errors=Counter()
 for n in (3,5,7,9,11):
   s=np.array(list(product((-1,1),repeat=n)),dtype=float);F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n);v=r.normal(size=(n,n))+1j*r.normal(size=(n,n));Q=np.linalg.qr(v)[0].T;alpha=np.max(abs(Q));
   for a in range(min(n,4)):
    for b in range(min(n,4)):
     for conj in (True,False):
      w=Q[a]*(np.conj(Q[b]) if conj else Q[b]);C=w@F;power=np.sum(abs(w)**2);assert abs(np.mean(abs(C)**2)-power)<2e-15 and power<=alpha**2+1e-14;c['parseval_exact_covariance']+=1
      t=np.arange(n);cross=C[(t[:,None]-t[None,:] if conj else t[:,None]+t[None,:])%n];assert abs(np.mean(abs(cross)**2)-power)<2e-15;c['two_index_exact_uniform']+=1
      if not conj: assert abs(np.mean(abs(C[(2*t)%n])**2)-power)<2e-15;c['within_pseudo_uniform']+=1
   Z=np.array([Q@(z[:,None]*F) for z in s]);W=abs(Z)**2
   assert max(abs(W.sum(1).ravel()-n))<1e-11 and max(abs(W.sum(2).ravel()-n))<1e-11;c['exact_frame_completion']+=len(s)
   for _ in range(9):
    m=int(r.integers(1,5));labels=r.integers(0,n,m);js=r.integers(0,n,m);factors=[]
    for j,k in zip(labels,js):factors.append(Q[j]*F[:,k]);
    # Fourth cumulant explicitly: E of selected four products minus all three pairings, including anomalous pairs.
    a,b,d,e=[factors[i%len(factors)] for i in range(4)];v0=np.mean((s@a)*(s@b)*(s@d)*(s@e));pairs=(a@b)*(d@e)+(a@d)*(b@e)+(a@e)*(b@d);err=abs(v0-pairs+2*np.sum(a*b*d*e));errors['fourth_cumulant']=max(errors['fourth_cumulant'],err);assert err<7e-14;c['fourth_cumulant']+=1
    for a0,b0 in zip(labels,js):
     za=Z[:,a0,b0];assert abs(np.mean(abs(za)**2)-1)<1e-13;c['same_column_covariance']+=1
    for kind in (1,2,3):
     # Uniform actual mark-tuple moment, compare to exact singleton/independent target via a generous elementary fixed-degree constant.
     A=np.mean(np.prod(W[:,labels,:]**kind,axis=1),axis=1);deg=2*kind*m;lim=prod_factorials(labels,kind);mu=A.mean();var=np.mean((A-lim)**2);bound=7.**(4*deg)*(var**4);m8=np.mean((A-lim)**8);assert m8<=bound+1e-15;c['cube_poly_hypercontractivity']+=1
   # Finite average shared-window mark errors on a single frame: no false independent-column postulate.
   a,b=0,1;Av=np.mean(W[:,a,:]*W[:,b,:],axis=1);assert abs(Av.mean()-1)<=8*alpha;assert np.any(abs(Av-Av.mean())>1e-4);c['shared_sign_dependent_histogram']+=1
 for n in (5,7,11,41):
   F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n);W=abs(F.conj().T@F/np.sqrt(n))**2;assert max(abs(W.ravel()-np.eye(n).ravel()*n))<1e-11;assert abs(np.mean(W[0]**2)-n)<1e-11;c['all_ones_mask_blind']+=1
   # For concentrated position row, signs do not create an Exp mark, exactly W=1.
   assert np.max(abs(abs(F[0])**2-1))<2e-15;c['concentrated_row_blind']+=1
 # Exact integer 2-point coefficient domination, then rational sign-cube checks.
 for j in range(5):assert comb(8,2*j)<=comb(4,j)*7**j;c['exact_two_point_hyper_coeff']+=1
 for a in map(Fraction,range(-4,5)):
  for b in map(Fraction,range(-4,5)):
   assert ((a+b)**8+(a-b)**8)/2<=(a*a+7*b*b)**4;c['exact_two_point_hyper']+=1
 print(json.dumps({'status':'PASS','source':FROZEN,'counts':dict(c),'max_errors':dict(errors)},sort_keys=True))

def prod_factorials(labels,k):
 from math import prod
 return prod(factorial(k*a) for a in Counter(labels).values())
if __name__=='__main__':main()
