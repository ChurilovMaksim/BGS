"""Exact Dirichlet integer moment oracle, independent Gaussian fourth cumulants,
small genuine Haar probe tests, and finite microscopically crowded Fourier-silent teeth."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
from itertools import product
import math,operator,random,json
from functools import reduce
import numpy as np
rg=random.Random(43712942011); rng=np.random.default_rng(763413);ct=Counter()
def rising(n,k):return math.prod(range(n,n+k))
def v(t):return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def gauss(k):return 0 if k%2 else math.factorial(k)//(2**(k//2)*math.factorial(k//2))
def single_poly(l,a,k):
 c=[Q(1)]
 for _ in range(k):
  d=[Q(0)]*(len(c)+2)
  for i,t in enumerate(c):d[i]-=t*l;d[i+1]+=a*t;d[i+2]+=t*l
  c=d
 return sum(x*gauss(i) for i,x in enumerate(c))
for j in range(250):
 l=Q(rg.randrange(-8,9),rg.randrange(1,10));a=Q(rg.randrange(-15,16),rg.randrange(1,10));second=single_poly(l,a,2)
 assert single_poly(l,a,1)==0 and second==2*l*l+a*a and single_poly(l,a,4)-3*second**2==48*(l**4+l*l*a*a);ct['gaussian_noncentral_mode_cumulants']+=1
for n in range(3,11):
 for case in range(4):
  # Clear scalar phases can make literal simple-spectrum roots different; exact
  # torsion inputs include multiplicities and spectra with zero variance, so do not divide by s.
  th=[rg.randrange(4) for _ in range(n)] if case else [0]*n
  vv=[v(Q(m,n)) for m in range(2*n+1)]; T=sum(vv); C=[[sum(z*([1,0,-1,0][(m*(x-y))%4]) for m,z in enumerate(vv)) for y in th] for x in th]; A=sum(map(sum,C));mu=(A+n*T)/rising(n,2);d=T-mu
  l=[2*(sum(row)-A/n) for row in C];J=[[C[i][j]-mu if i!=j else 0 for j in range(n)] for i in range(n)]
  s2=sum(i*i for i in l)+4*n*d*d+2*sum(x*x for row in J for x in row)
  u=0
  for i,j,k,h in product(range(n),repeat=4):
    cs=Counter((i,j,k,h));u+=C[i][j]*C[k][h]*math.prod(math.factorial(m) for m in cs.values());ct['exact_simplex_four_label_moments']+=1
  assert u/rising(n,4)-mu*mu==s2/rising(n,4) and sum(l)==0;ct['exact_dirichlet_variances']+=1
  for _ in range(13):
   x=[Q(rg.randrange(-8,15),11) for _ in range(n)];e=[1+u for u in x];D=[(u*u-2*u-1)/2 for u in x]
   p=sum(C[i][j]*e[i]*e[j] for i,j in product(range(n),repeat=2))-mu*sum(e)**2
   q=sum(a*b for a,b in zip(l,x))+2*d*sum(D)+sum(J[i][j]*x[i]*x[j] for i,j in product(range(n),repeat=2));assert p==q;ct['exact_full_numerator_expansions']+=1
  if s2>0:
   x0=rng.exponential(size=(6000,n)); x0/=x0.sum(axis=1,keepdims=True)
   Z=(np.einsum('bi,ij,bj->b',x0,np.asarray(C,float),x0)-float(mu))/math.sqrt(float(s2/rising(n,4)))
   assert abs(Z.mean())<0.13 and abs((Z*Z).mean()-1)<0.18;ct['genuine_haar_dirichlet_trials']+=len(Z)
# General local row controls and actual trigonometric spectra with sqrt(N) teeth.
# Finite quadrature uses the explicit band-limited density sinc(x/2)^4 (not a
# claim of Schwartz decay); exact proof uses a Schwartz density in its place.
finite=[]
for n in (128,257,512,1024):
 M=math.isqrt(n);K=n-M;xx=np.linspace(-15,15,40001);dx=xx[1]-xx[0];rho=np.sinc(xx/2)**4;cdf=np.cumsum(rho)*dx;cdf/=cdf[-1];xs=np.interp((np.arange(M)+.5)/M,cdf,xx)
 theta=np.concatenate((np.arange(K)/K,xs/n));m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2;T=w.sum();P=np.exp(2j*np.pi*m[:,None]*theta);bulk=P[:,:K].sum(axis=1);assert abs(bulk).max()<2e-8;C=np.real((P.T*w)@P.conj());row=C.sum(axis=1);A=w@abs(P.sum(axis=1))**2;mu=(A+n*T)/(n*(n+1));d=T-mu;l=2*(row-A/n);J=C-mu*np.ones((n,n))-d*np.eye(n);s=np.sqrt(l@l+4*n*d*d+2*(J*J).sum());ii=np.flatnonzero(abs(xs)<.09)+K
 # On small finite M, retain the closest two whenever an odd grid has a singleton.
 if len(ii)<2:ii=np.argsort(abs(xs))[:2]+K
 ray=J[np.ix_(ii,ii)].sum()/len(ii);assert np.isclose(A,C.sum(),rtol=1e-8,atol=1e-8);ct['cleared_bulk_clocks']+=len(m)
 dist=np.abs((theta[:,None]-theta[None,:]+.5)%1-.5);tight=int((dist<=1/n+1e-13).sum());assert tight<=8*n
 finite.append({'N':n,'tooth':M,'pairs_per_N':round(tight/n,5),'V':round(float(A/n**2),7),'Rayleigh_over_s':round(float(ray/s),5),'linear_sup_over_s':round(float(max(abs(l))/s),5)})
print(json.dumps(dict(**ct,finite_tooth_diagnostics=finite,status='PASS'),sort_keys=True))
