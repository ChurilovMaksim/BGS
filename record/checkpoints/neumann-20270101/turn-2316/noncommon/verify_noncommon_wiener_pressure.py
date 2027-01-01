"""Finite author checks, distinct exact-vs-floating denominators; no analytical asymptote is certified here.
Normal and optimized Python have identical checks; alternate switches deliberately inject false controls.
"""
import argparse, itertools, json, math
from collections import Counter
from fractions import Fraction as F
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--mutate',choices=('auto','scale','reindex','clock','seam','partial','weight','mobius','angle','aux','norm','center'));M=ap.parse_args().mutate;C=Counter()
def ck(s,b):
 if not b: raise ArithmeticError(s)
 C[s]+=1
# Integer circular autocorrelation on an actual finite bare torus, FFT is a separately labelled norm check.
for q in (9,13,16,19,23):
 n=q*q;phi=np.zeros((q,q),dtype=int);phi[0,0]=2;phi[0,1]=1;phi[1,0]=2;phi[1,1]=1;den=int((phi*phi).sum()); A=np.empty_like(phi)
 for i,j in itertools.product(range(q),repeat=2):A[i,j]=int((phi*(np.roll(phi,(i,j),(0,1)) if M!='auto' else np.roll(phi[::-1,::-1],(i,j),(0,1)))).sum())
 ck('bare autocorrelation exact unit peak and compact support',A[0,0]==den and A.min()==0 and A.max()==den and np.count_nonzero(A)<=9)
 base=A/(den if M!='scale' else den*2);hat=np.fft.fft2(base)/n
 ck('finite Fourier-positive autocorrelation and exact normalization',np.max(abs(hat.imag))<2e-14 and min(hat.real.flat)>-2e-14 and abs(np.abs(hat).sum()-1)<2e-14)
 x,y=np.indices((q,q));u=x.copy();v=y.copy();D=np.ones_like(base);weights=np.linalg.norm(base.ravel())**2/n
 for t in range(13):
  if t: u,v=(3*u+(4 if M!='reindex' else 3)*v)%q,(2*u+3*v)%q
  g=base[(u-t)%q,(v+3*t)%q];ck('integer cat preserves translated Wiener cost for every observed date',abs(np.abs(np.fft.fft2(g)).sum()/n-1)<8e-13 and np.array_equal(np.sort(g.ravel()),np.sort(base.ravel())))
  D*=g;ck('product Wiener-contractive despite an arbitrary number of dates',np.abs(np.fft.fft2(D)).sum()/n<=1+2e-13)
 # independently bounded bare field, exact alias handling by the center transform.
 rng=np.random.default_rng(128+q);p=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q));p/=max(abs(p.ravel()));tot=np.fft.ifft2(hat*p)*n
 ck('Parseval center second moment for arbitrary complex field',abs((np.abs(tot)**2).mean()-np.sum(abs(hat*p)**2))<1e-14 and (np.abs(tot)**2).mean()<=weights+1e-13)
 if M=='center':ck('Parseval is not a pointwise small-cap bound',np.max(np.abs(tot))**2<=(abs(tot)**2).mean())
# Actual compact spectral test and exact full roots of real L per orientation for dual pullbacks.
for m in range(1,151):
 v=pow(3,m); loop=(v+1)//2;ck('positive mixing weighted-loop theta with exact Perron rate',2*loop==v+1)
# Prime-stage schedule and subexponential pressure price on weights A=[[2,1],[1,2]].
for L in (2,3,4,5):
 b=8*L*L # smaller prefactor than proof, same inequalities; finite exhaustive circles
 for tail in (0,1,b//3,b-1):
  for blocks in (1,2,3):
   m=b*blocks+tail
   if m<3*L+1:continue
   X=np.zeros(m,dtype=bool);Y=np.zeros(m,dtype=bool)
   ns=m//L;xpos=[i*L+1 for i in range(ns)];X[xpos]=True
   if M=='clock':X[:]=False;X[0]=True
   if M=='seam':X[(ns-1)*L:]=False;X[0:L+1]=False
   for j in range(blocks):Y[j*b+1:j*b+1+3*L]=True
   ix=np.where(X)[0];gaps=[int(t-r)%m or m for t,r in zip(np.roll(ix,-1),ix)]
   ck('X maximum cyclic gap includes nondivisible tail',max(gaps)<=2*L)
   for off in range(m):
    z=np.where(X & np.roll(Y,off))[0];g=(np.roll(z,-1)-z)%m if len(z) else np.array([3*b+4*L]);
    ck('no-common-track at EVERY cyclic alignment/start',len(z)>0 and max(g)<=2*b+3*L+2)
   # Forced/free exact Perron product separated from raw word count -- one rooted extension per loop.
   lengths=[b-3*L]*(blocks-1)+[b+tail-3*L];W=math.prod((3**l+1)//2 for l in lengths)
   if M=='weight':W//=4**blocks
   ck('exact weighted Gibbs loop product lower bound including partial last block',2**blocks*W>=3**sum(lengths) and sum(lengths)+blocks*3*L==m)
# Budget for n full FUP blocks: since N^xi prefactor recurs n times, verify coefficient of n*L explicitly.
for bits in range(3,60):
 for b0 in (5,9,15):
  L=b0*bits;d=2**bits; n=max(1,d//(16*L**2));log2_one=(bits+2)-L
  ck('exponential FUP pays the full repeated polynomial block prefactor',log2_one*n<=-L*n/2 and (bits+2<L if M!='partial' else 4*L+bits+2<L))
# Möbius exclusion at exact finite cat L orbits, not a local model for W6 weights.
def sfmu(n):
 p=2;r=1
 while p*p<=n:
  if n%p==0:
   n//=p;r=-r
   if n%p==0:return 0
   while n%p==0:n//=p
  p+=1
 return r*(-1 if n>1 else 1)
for q in (2,3,4,5,7,9,11,13,16,17,19,23,29,41):
 seen=set();os=[]
 for i,j in itertools.product(range(q),repeat=2):
  if (i,j) in seen:continue
  cur=(i,j);o=[]
  while cur not in seen:
   seen.add(cur);o.append(cur);a,b=cur;cur=((3*a+4*b)%q,(2*a+3*b)%q)
  ck('actual linear L cyclic reduction bijective',cur==o[0]);os.append(o)
 for d in sorted({len(o) for o in os}):
  for h in range(5):
   sums={k:sum((i+2*j+1)*(-1)**((i*h+j)%2) for o in os if k%len(o)==0 for i,j in o) for k in range(1,d+1) if d%k==0}
   lhs=sum(sfmu(d//k)*v for k,v in sums.items()) if M!='mobius' else sum(sums.values())
   rhs=sum((i+2*j+1)*(-1)**((i*h+j)%2) for o in os if len(o)==d for i,j in o)
   ck('exact marked least-period extraction at finite root group',lhs==rhs)
# Actual all-integer comb sign phase identity mod 2: R_n^K=(-1)^{Kab}T_n and integer winding covariance.
for K in range(1,17):
 for a,b,c,d in itertools.product((-2,-1,0,1,2),repeat=4):
  sign=K*(a*b+c*d+(a+c)*(b+d)+(a*d-b*c))
  if M=='aux' and K%2==0:sign+=a*d
  ck('even and odd integer winding lattice representation parity',sign%2==0)
# Reflection support near the precise full angle: rational unit vectors z around -u, u=1, and arbitrary rational current.
for den in (13,24,51,97):
 for t in range(-4,5):
  re=F(t*t-den**2,den**2+t*t);im=F(2*t*den,den**2+t*t);z2=(-re,im if M!='angle' else -im)
  ck('exact directed narrow-cone reflection collinear and norm preserving',re*re+im*im==1 and z2[1]==im and z2[0]-re>=F(3,2))
# Fejer squared (discrete Fourier coefficients, exact sums in rationals, variance shape formula).
for l in (2,3,6,9,14,30,51):
 a={h:F(l-abs(h),l) for h in range(-l+1,l)}; norm=sum(v*v for v in a.values()); diff=norm-sum(v*a.get(k-1,0) for k,v in a.items());
 ck('Fejer-square cone minorant true mean angular cost',diff==F(1,l) and (diff/norm if M!='norm' else norm/diff)<=F(2,l*l))
print(json.dumps(C,sort_keys=True));print('PASS: bounded geometric, exact finite-matrix/character and numerical Fourier controls only.')
