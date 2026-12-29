"""Independent exact combinatorial local-count audit and numerical true positive
trigonometric Gram local-block test, with dense, sparse and clustered phases."""
from collections import Counter
from fractions import Fraction as Q
import math,numpy as np,random,json
rg=random.Random(8264315);ct=Counter()
for n in range(5,76):
 for L in (2,3,7,32):
  # angles on a fine integer circle, including ties and grid seams
  P=n*L*5;v=[rg.randrange(P) if i%4 else 0 for i in range(n)]
  dist=lambda x,y:min((x-y)%P,(y-x)%P)
  B=sum(dist(x,y)<=P//n for x in v for y in v)
  bc=sum(dist(x,y)<=P//(n*L) for x in v for y in v)
  bins=Counter((x*(n*L))//P for x in v);sq=sum(y*y for y in bins.values());assert sq<=bc<=B and B<=(2*L+3)*sq
  for d in range(-L-1,L+2):assert sum(z*bins[(i+d)%(n*L)] for i,z in bins.items())<=sq;ct['exact_fine_shift_contractions']+=1
  ct['full_close_counts_including_ties']+=1
for n in (41,64,83,129):
 for M0 in (0,2,7,12,17):
  K=n-M0;th=np.r_[np.arange(K)/K,np.linspace(0,1/(64*n),M0)] if M0 else np.arange(K)/K
  m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2;T=w.sum();P=np.exp(2j*np.pi*m[:,None]*th);C=((P.T*w)@P.conj()).real;A=C.sum();mu=(A+n*T)/(n*(n+1));d=T-mu;J=C-mu*np.ones((n,n))-d*np.eye(n);l=2*(C.sum(axis=1)-A/n);s2=l@l+4*n*d*d+2*np.square(J).sum()
  # fixed short arc crossing zero, no assumption all spectra satisfy mu<=T/4
  kk=np.flatnonzero((th<1/(32*n))| (th>1-1/(32*n)));k=len(kk);r=J[np.ix_(kk,kk)].sum()/k
  assert np.min(C[np.ix_(kk,kk)])>=T/2-1e-8 and r>=T*k/2-mu*k-d-1e-8
  dm=np.abs((th[:,None]-th[None,:]+.5)%1-.5); bc=(dm<=1/(32*n)+1e-13).sum();E=np.square(J).sum()
  if mu<T/4:assert 4*n*d*d+2*E>=bc*T*T/8-1e-7
  assert s2>=4*n*d*d+2*E-1e-5;ct['true_local_Rayleigh_and_variance_mass']+=1
print(json.dumps(dict(**ct,status='PASS'),sort_keys=True))
