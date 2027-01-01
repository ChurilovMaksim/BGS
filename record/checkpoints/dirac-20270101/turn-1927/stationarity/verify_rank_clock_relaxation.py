if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, pi
import json
import numpy as np
from scipy.stats import poisson, binom
EXPECT='4f944f709ddc309f576f57348e006d44d7770eb81e049fc90f1a47676d00338f'

def kern(x,N,R):
 return np.sin(2*pi*x/N)/(N*(2*np.sinh(pi*R/N)**2+2*np.sin(pi*x/N)**2))

def main():
 p=Path(__file__).parent/'general_fixed_phase_reflection_arbitrary_growing_rank_clock_relaxation.md';assert sha256(p.read_bytes()).hexdigest()==EXPECT
 r=np.random.default_rng(20270101);c=Counter();errors=Counter()
 for n in (3,7,13,29):
  for trial in range(12):
   x=np.sort(r.uniform(0,n,n));
   if trial%3==0:x[:n//2+1]=x[0]
   if trial%4==0:x[:]=x[0]
   u=np.diag(np.exp(2j*pi*x/n));v=r.normal(size=n)+1j*r.normal(size=n);v/=np.linalg.norm(v);phase=np.exp(1j*r.uniform(.001,2*pi-.001));Y=(np.eye(n)+(phase-1)*np.outer(v,v.conj()))@u;y=np.angle(np.linalg.eigvals(Y))*n/(2*pi)
   XX=r.uniform(-n,n,13)
   for R in (.01,.08,.42,1.,2.,4.,.88*n):
    g1=kern(x[None,:]-XX[:,None],n,R).sum(1);g2=kern(y[None,:]-XX[:,None],n,R).sum(1);z=max(abs(g1-g2))*n*np.sinh(2*pi*R/n)/4;assert z<=1+1e-10;errors['max_exact_TV_fraction']=max(errors['max_exact_TV_fraction'],z);c['actual_reflection_gauge_controls']+=len(XX)
    t=np.linspace(0,n,10001);maxth=1/(n*np.sinh(2*pi*R/n));maxexact=n*np.arccos(1/np.cosh(2*pi*R/n))/(2*pi);assert abs(kern(maxexact,n,R)-maxth)<1e-9;assert np.sum(abs(np.diff(kern(t,n,R))))<=4*maxth+1e-10;c['kernel_max_and_variation']+=1
 # Exact deterministic Abel summation and bound over non-unimodal clocks.
 for K in range(2,20):
  for z in range(14):
   xi=[int(k) for k in r.integers(0,10,K)];w=[F(k,sum(xi)) for k in xi] if sum(xi)>0 else [F(1,K)]*K;f=[F(int(k),10) for k in r.integers(-10,11,K+1)];d=[w[0]]+[w[j]-w[j-1] for j in range(1,K)]+[-w[-1]]
   delta=sum(map(abs,d));value=sum(w[j]*(f[j+1]-f[j]) for j in range(K));assert value==-sum(d[j]*f[j] for j in range(K+1));assert abs(value)<=delta and delta>=2*max(w) and sum(x*x for x in w)<=max(w);c['exact_arbitrary_time_summation']+=1
 # Exact finite martingale drift identity on Markov chain whose update is random sign or stay, and exact weighted quadratic variation.
 for K in range(1,8):
  xi=[j+1 for j in range(K)];w=[F(j,sum(xi)) for j in xi];Dtot=[];vsum=0;endpoint=[]
  for bits in product((False,True),repeat=K):
   state=0;Ds=[];f=[F(state*state)]
   for bit in bits:
    nex=state+(1 if bit else -1);mean=F((state+1)**2+(state-1)**2,2);Ds.append(F(nex*nex)-mean);state=nex;f.append(F(state*state))
   drift=sum(wj*(F(1)) for wj in w);mart=sum(wj*d for wj,d in zip(w,Ds));actual=sum(wj*(f[k+1]-f[k]) for k,wj in enumerate(w));assert actual-mart==drift;vsum+=sum(wj*wj*d*d for wj,d in zip(w,Ds));Dtot.append(mart);c['weighted_martingale_path']+=1
  assert sum(Dtot)==0 and sum(x*x for x in Dtot)==vsum;c['exact_martingale_orthogonality']+=1
 for K in (4,20,91,337,1337):
  for prob in (.13,.37,.71):
   w=binom.pmf(np.arange(K+1),K,prob);delta=sum(abs(np.diff(np.r_[0.,w,0.])));assert abs(delta-2*max(w))<1e-12 and max(w)*np.sqrt(K)<2.5;c['binomial_variation']+=1
  xmax=int(K+15*np.sqrt(K)+40);w=poisson.pmf(np.arange(xmax),K);delta=sum(abs(np.diff(np.r_[0.,w,0.])));assert abs(delta-2*max(w))<1e-12 and max(w)*np.sqrt(K)<.5;c['poisson_variation']+=1
 # Actual rank obstruction, products of j different nontrivial random reflectors starting at identity retain N-j dimensions.
 for N in (11,23,41):
  D=np.eye(N,dtype=complex);cols=[]
  for j in range(1,8):
    v=r.normal(size=N)+1j*r.normal(size=N);v/=np.linalg.norm(v);cols.append(v);D=(np.eye(N)-2*np.outer(v,v.conj()))@D;assert np.linalg.matrix_rank(D-np.eye(N),tol=1e-10)<=j;assert sum(abs(np.linalg.eigvals(D)-1)<1e-9)>=N-j;c['rank_density_adverse']+=1
 print(json.dumps({'status':'PASS','source':EXPECT,'counts':dict(c),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
