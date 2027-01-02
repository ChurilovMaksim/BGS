"""Independent checks of the positive two-mesh testing proof, rather than the author's code."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
import numpy as np, math,json
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(108893);C=Counter();adv=set()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
def q(a,b):return F(a,b)
# Positive frame from literal odd torus Heisenberg translates of a periodized Gaussian (no orthogonality/projection replacement).
for n in [5,7,9,13,17,41]:
 coords=np.arange(n);v=sum(np.exp(-np.pi*(coords+j*n)**2/n) for j in range(-4,5));v=v/np.linalg.norm(v);f=np.array([np.roll(v,s)*np.exp(2j*np.pi*k*coords/n) for s,k in product(range(n),repeat=2)]).T
 ck(np.max(abs(f@f.conj().T-n*np.eye(n)))<2e-12,'actual shifted Gaussian comb frame of N² vectors resolves N times identity')
 a0=np.array(list(product(range(n),repeat=2)))/n;a1=((a0+[.19/n,-.39/n])%1);a2=((a0+[-.36/n,.27/n])%1)
 # Different moving support points on the two meshes. An arbitrary non-Haar smooth structural mask is diagnostic, not the physical conjugacy at a different coupling.
 def s(Z):return (Z+np.stack([.09*np.sin(2*np.pi*Z[:,0]),.043*np.cos(2*np.pi*Z[:,0])],axis=1))%1
 a,b=s(a1),s(a2);U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];J=abs(f.conj().T@U@f)**2/n**3
 for z in range(n*n):
  ck(abs(J[z].sum()-1/n**2)<2e-14 and abs(J[:,z].sum()-1/n**2)<2e-14,'per-packet true coupling marginals for two different mesh placements')
 def T(c,t,k):return (c*np.exp(2j*np.pi*t@k))@c.conj().T/n
 for k in ((1,3),(2,-3),(-1,4),(0,0)):
  arr=np.exp(2j*np.pi*a@k)[:,None]*np.exp(-2j*np.pi*b@k)[None,:];t=np.trace(T(f,a,k)@U@T(f,b,tuple(-u for u in k))@U.conj().T)/n
  ck(abs(np.sum(J*arr)-t)<3e-13,'true signed two-packet Fourier trace exactly a positive coherent joining coefficient')
  f1=T(f,a,k);k2=np.array([-3,1]);f2=T(f,a,k2);err=np.linalg.norm(f1@f2-T(f,a,k+k2),ord='fro')**2/n
  ck(err<=1-np.linalg.norm(f2,'fro')**2/n+2e-13,'actual unital coherent multiplicative-domain estimate for normalized HS error')
 if n<=13:
  # Twirl in the native Weyl basis, not independent Gaussian draws in a high dimension.
  B=np.zeros((n*n,n*n));E=np.eye(n)
  for i,j in product(range(n),repeat=2):
   W=np.roll(E,i,axis=0)*np.exp(2j*np.pi*j*coords/n);B+=abs(f.conj().T@W@f)**2/n**5
  ck(np.max(abs(B-1/n**4))<3e-15,'full finite native Weyl one-design barycentre vs exact product of mesh distributions')
  eye=abs(f.conj().T@f)**2/n**3;tv=np.sum(abs(eye-1/n**4));ck(tv>.01,'an individual true frame joining is not its product barycentre');adv.add('mistaking product barycentre for product conditional on an arc')
  for w in (.01,.035,.23,.7):
   B1=w*eye+(1-w)*B;ck(abs(np.sum(abs(B1-1/n**4))-w*tv)<1e-12 and w*tv<=n*w,'physical depolarizing error→coherent total variation, including dimension prefactor')
# Exact integer combinatorics: two different nonuniform eigenphase marginals, positive 1-design barycentric ensemble of cyclic permutations, all red-cell sets on Z/7.
q0=7
for n in [8,11,15,20]:
 aa=np.array(rng.integers(0,q0,n));bb=np.array(rng.integers(0,q0,n));idx=np.arange(n);ETA=np.array([np.bincount((aa-bb[(idx+s)%n])%q0,minlength=q0) for s in range(n)]);pa=np.bincount(aa,minlength=q0);pb=np.bincount(bb,minlength=q0)
 xi=np.array([sum(int(pa[(i+t)%q0])*int(pb[i]) for i in range(q0)) for t in range(q0)]);ck(np.array_equal(ETA.sum(axis=0),xi),'exact displacement barycentre for nonidentical physical label meshes')
 for rad in (0,1,2):
  close=np.fromfunction(lambda i,j:np.minimum((i-j)%q0,(j-i)%q0)<=rad,(q0,q0),dtype=int).astype(int);lhs=sum(a@close@a for a in ETA)
  for mask in range(1,2**q0-1):
   S=np.array([(mask>>i)&1 for i in range(q0)]);th=(close@S>0).astype(int);lcom=pa@(1-S);Q=np.array([sum(int(pb[i])*int(th[(i+t)%q0]) for i in range(q0)) for t in range(q0)]);Qwrong=np.array([sum(int(pb[i])*int(S[(i+t)%q0]) for i in range(q0)) for t in range(q0)])
   for law in ETA:
    for t in range(q0):ck(law@close[t]<=lcom+Q[t],'exact every-shift common-joining near-collision classical upper bound')
   ck(lhs<=n*n*lcom+xi@Q,'linear barycentric triple convolution bounds the TRUE two-draw same-joining collision')
   if np.any(ETA@close>lcom+Qwrong):adv.add('omitting the physical neighborhood enlargement from the discriminator')
 for t in range(1,q0):
  if int(xi[t])!=int(xi[-t]):adv.add('reversing the orientation of the difference when the two shifted meshes differ')
# Bernoulli mixing product as exact symmetric-sign digit pressure; use difference of the one-vs-three structural means, no assertion a finite cyclic state is ergodic.
p=F(1,4);p3=(1-(1-2*p)**3)/2
for T in range(4,170):
 E=[j for j in range(T+1) if 2*j<=T*(p+p3)];a=sum(F(math.comb(T,j))*p**j*(1-p)**(T-j) for j in range(T+1) if j not in E);b=sum(F(math.comb(T,j))*p3**j*(1-p3)**(T-j) for j in E)
 ck(0<a+b<2 and float(a+b)<=2*math.exp(-T*float(p3-p)**2/2)+1e-12,'finite exact positive testing errors versus exponential Birkhoff tail')
 if T==5 and a+b>0:adv.add('different Fourier coefficients do not make finite tests exactly disjoint')
# The raw conclusion does not sum O(N) terms: q=41^j clock hierarchy with |f_h|=N^-δ constant as a scaling adverse.
for N in (41,41**2,41**3):
 ff=N**(-1/8);ck(round(N)*ff>1 and ff<1,'inverse-power raw estimate below exponent one cannot settle the full unsigned tally');adv.add('arbitrary small exponent does not remove all proportional clocks')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=sorted(adv),scope='independent finite controls for 901271cb; not a numerical proof of a tower limit'),indent=2,sort_keys=True))
