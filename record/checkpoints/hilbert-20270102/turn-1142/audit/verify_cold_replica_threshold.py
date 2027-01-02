"""Finite/adverse checks of the physical block model and of the exact decoding risk. Never infers a cold theorem from a simulation."""
import math, json, cmath, itertools
from fractions import Fraction as F
from collections import Counter
import numpy as np
from scipy.integrate import quad
from scipy.special import gammaln
from scipy.linalg import null_space
C=Counter();E={};g=np.random.default_rng(746128); pi=math.pi
def req(k,x):
 if not x:raise RuntimeError(k)
 C[k]+=1
def err(k,x,t):
 x=float(abs(x));E[k]=max(E.get(k,0.),x);req(k,x<t)
def db(d):
 # Hierholzer on successor edges of binary (d-1)-words.
 M=2**(d-1);nextedge=[0]*M;stack=[(0,None)];out=[]
 while stack:
  a,e=stack[-1]
  if nextedge[a]<2:
   v=nextedge[a];nextedge[a]+=1;stack.append(((a*2+v)%M,v))
  else:
   stack.pop()
   if e is not None:out.append(e)
 return out[::-1]
for d in range(2,10):
 v=db(d);b=v+[int(d%2)]
 for h in range(1,d+1):
  old=Counter(tuple((v+v)[j:j+h]) for j in range(len(v)));new=Counter(tuple((b+b)[j:j+h]) for j in range(len(b)))
  req('de_bruijn_uniform_words',len(old)==2**h and set(old.values())=={2**(d-h)})
  req('odd_insertion_total_variation',sum(abs(F(new[t],len(b))-F(1,2**h)) for t in old)<=F(2*h+2,len(b)))
 for bit in b:req('block_total_and_sign',sum((1+bit,2-bit))==3)
if True:
 for d in [2,3,4,8]:
  bit=np.array(db(d)+[0]);L=len(bit);N=3*L;theta=np.repeat(np.r_[6*pi*np.arange(L),6*pi*np.arange(L)+2*pi],np.r_[1+bit,2-bit])/N; labels=np.exp(1j*theta)
  for rep in range(5):
   V=g.uniform(0,6*pi);j=np.arange(L);j=np.where(j>L//2,j-L,j);dates=np.r_[V+6*pi*j,V+6*pi*j+2*pi];m=np.r_[1+bit,2-bit];G=g.gamma(m);T=G.sum();phi=np.exp(1j*dates/N)
   for z in [1.4j,.23+1.1j,3.8+2.7j,-2.4+.3j,2.1+9j]:
    K=1j/N/np.tan((z-dates)/(2*N));Hs=.5j*(1/np.tan((z-V)/6)+1/np.tan((z-V-2*pi)/6))
    err('exact_periodic_baseline',1.5*K.sum()-Hs,3e-13)
    # true unitary diagonal resolvent (Cayley) applied at the Haar port with weights G/T
    zz=np.exp(1j*z/N);true=np.sum(G/T*(phi+zz)/(phi-zz))
    rec=(Hs+np.dot(G-1.5,K))*N/T
    err('true_disk_cayley_block_field',abs(rec-true)/max(1,abs(true)),3e-12)
    H0=Hs+np.dot(m-1.5,K);err('paired_signed_unmarked_field',H0-np.dot(m,K),3e-13)
    if d<=3:
     # Actual full matrix after grouping Haar coordinates yields the same resolvent. No boundary eigenvalue is used as input.
     lab=np.repeat(phi,m);weights=np.repeat(G/m,m)/T;v=np.sqrt(weights)
     err('operator_quadratic_resolvent',v.conj()@((lab+zz)/(lab-zz)*v)-rec,1e-12)
for V in [0,.03,2,5.9,12.41]:
 j=np.arange(340);x=V+6*pi*j;y=x+2*pi;f=lambda x:x/(1+x*x);c=f(x)-f(y)
 req('eventually_one_sign_nonzero',np.min(c[3:])>0)
 for t in [1,2,3,6,9,15,28]:
  ids=[t];last=t
  for s in range(t+1,340):
   if abs(c[s])<abs(c[last])/4:ids.append(s);last=s
  for k,i in enumerate(ids):req('lacunary_prefix_invertibility',abs(c[i])>sum(abs(c[v]) for v in ids[k+1:]))
 # Finite centered-field tag sign computed two ways, respecting the shifted base term.
 bits=g.choice([-1,1],len(x));m=np.r_[1.5+bits/2,1.5-bits/2];G=g.gamma(m);t=np.r_[x,y];mu=1.5
 base=.5j*(1/np.tan((1j-V)/6)+1/np.tan((1j-V-2*pi)/6))
 h1=base+2j*np.sum((G-mu)/(1j-t));tag=h1.imag+2*np.sum((G-m)*f(t))
 err('recovered_block_tag_sign',tag-(base.imag-np.dot(bits,c)),2e-14)
# Geometric-mean Fourier formula versus *different*, un-tilted Gamma-ratio sign inversion.
rho=pi/4;vart=pi*pi-8
def ft(t):
 return (1+4*t*t)/math.cosh(pi*t)
def pscaled(k):
 return quad(lambda u:ft(u/math.sqrt(k))**k/((u*u/k)+.25),0,100,epsabs=4e-12,epsrel=4e-12)[0]/(2*pi)
def phiP(t):
 return (1+1j*t)*pi*t/math.sinh(pi*t) if t else 1
def direct(k):
 return .5-quad(lambda t:complex(phiP(t)**k).imag/t if t else k,0,20,epsabs=3e-14,epsrel=2e-13)[0]/pi
for k in range(1,24):
 q=pscaled(k)*rho**k/math.sqrt(k);err('independent_sign_fourier_inversion',q-direct(k),7e-13)
for k,p0 in [(1,.25),(2,1/6)]:
 err('exact_one_two_row_risk',pscaled(k)*rho**k/math.sqrt(k)-p0,2e-15)
for k in [10,100,1000,10000]:
 ratio=pscaled(k)/(2/math.sqrt(2*pi*vart)); corr=3*(pi**4/12-8)/(vart*vart)-4/vart
 req('sharp_bayes_prefactor',abs(ratio-1)<3/k)
 req('first_laplace_correction',abs(k*(ratio-1)-corr)<16/k)
for k in [1,2,3,4]:
 # Posterior factorization on finite rational residue observations; fixed whole-block sum of shapes makes their gamma normalizer independent of the bit.
 for trial in range(8):
  obs=[[(F(g.integers(1,40).item(),13),F(g.integers(1,40).item(),17)) for _ in range(k)] for j in range(5)]
  eff=[(math.prod(u for u,w in row),math.prod(w for u,w in row)) for row in obs]
  w=[math.prod(eff[j][bb] for j,bb in enumerate(B)) for B in itertools.product((0,1),repeat=len(eff))]
  mx=math.prod(max(a,b)/(a+b) for a,b in eff);req('joint_posterior_map',max(w)/sum(w)==mx)
  for a,b in eff:req('no_one_block_certain',0<a/(a+b)<1)
res={'scope':'finite independent-kernel/finite-evidence and analytic-law diagnostics','counts':dict(sorted(C.items())),'total':sum(C.values()),'maximum_absolute_errors':E}
print(json.dumps(res,sort_keys=True,indent=2))
