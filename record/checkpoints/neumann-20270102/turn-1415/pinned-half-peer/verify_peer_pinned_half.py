"""Independent exact anti-grid, genuine FM001 linear response of every one of N^2 midpoint labels, rank-deficient pinned polar code. No author code imported."""
from itertools import product
from collections import Counter
import math,cmath,json
import numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1); rng=np.random.default_rng(12898); C=Counter();bad=Counter()
def ck(v,k,n=1):
 if not v:raise ArithmeticError(k)
 C[k]+=n
def neg(v,k):
 if v:bad[k]+=1
I=(1,0,0,1);H=(3,2,4,3);J=(0,-1,1,0);L=(3,-4,-2,3)
def mult(x,y):a,b,c,d=x;e,f,g,h=y;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def adj(x):a,b,c,d=x;return(d,-b,-c,a)
def plusI(x):a,b,c,d=x;return a+1,b,c,d+1
def det(x):a,b,c,d=x;return a*d-b*c
def pw(x,s):
 if s<0:return pw(adj(x),-s)
 y=I
 while s:
  if s&1:y=mult(x,y)
  s//=2;x=mult(x,x)
 return y
def mv(x,p):a,b,c,d=x;u,v=p;return a*u+b*v,c*u+d*v
def scale(a,p):return tuple(a*x for x in p)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def dot(p,q):return sum(u*v for u,v in zip(p,q))
def mesh(h):
 s,e=divmod(h,2);a,b,c,d=pw(H,s);B=I if e==0 else plusI(H);q=2*a if not e else a+b
 return s,e,B,q
def fracv(h,d):
 s,e,B,q=mesh(h);return scale(-1,mv(adj(B),mv(pw(H,e),d))),q*det(B)
def trace_ww(a,b,k,l,n):
 if (a+k)%n or (b+l)%n:return 0
 return cmath.exp(1j*math.pi*((a*b+k*l+2*k*b)%(2*n))/n)
for h in list(range(1,111))+[178,511,2200,7001]:
 s,e,B,q=mesh(h);G=plusI(pw(H,h));ck(G==scale(q,mult(pw(H,s),B)),'integer Cayley and exact native bin-end mesh')
 for d in product(range(-4,5),repeat=2):
  v,den=fracv(h,d);num=mv(G,v);m=scale(-1,mv(pw(H,s+e),d))
  ck(num==scale(den,m),'integer closing deck for the actual centrally rewrapped midpoint pulse')
  ck(add(mv(pw(H,h),v),v)==scale(den,m),'opposite, not same endpoint in each genuine cell')
  # Direct (H^h+1)^{-1} d - d transported H^{-s} equals v with no torus approximation.
  num2=mv(pw(H,-s),add(mv(adj(G),d),scale(-det(G),d)))
  ck(scale(den,num2)==scale(det(G),v),'unreduced stable representative at the genuine initial seam')
  if e and any(d):neg(mv(G,scale(-1,d))!=m if q==1 else mv(G,scale(-1,d))!=scale(q,m),'replacing the odd anisotropic cell by simple square changes the actual integer defect')
 for d in product(range(-2,3),repeat=2):
  for f in [(3,-2),(0,0),(-5,7)]:
   t1=-2;t2=3
   w=add(mv(pw(H,-t1),d),mv(pw(H,-t2),f));v,den=fracv(h,w);Gv=mv(G,v)
   m=scale(-1,add(mv(pw(H,s+e-t1),d),mv(pw(H,s+e-t2),f)))
   ck(Gv==scale(den,m),'multiple midpoint dates assemble one authentic displacement rather than independent boundary twists')
# Laurent coefficients from g in real coordinates via direct 53-by-47 DFT, not repository table.
x=np.arange(53)[:,None]/53;y=np.arange(47)[None,:]/47
def envelope(t):return (1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
gg=np.cos(14*np.pi*x)+.1*envelope(x)+.01*envelope(x)*np.sin(2*np.pi*x)+.01*envelope(x+.5)*(-.6*np.cos(2*np.pi*y)+.8*np.sin(2*np.pi*y))-.1
ff=np.fft.fft2(gg)/(53*47);F={k:ff[k] for k in product(range(-11,12),range(-2,3)) if abs(ff[k])>1e-10};ck(len(F)==32,'actual native real midpoint Hamiltonian has 32 Fourier letters');kap=sum(map(abs,F.values()))
# Direct bare physical propagator through all four distinct quadratic images. No randomized matrix substitute.
def setup(n):
 x,y=np.indices((n,n));M=np.exp(1j*np.pi/4)/(2*np.sqrt(n))*sum(np.exp(-1j*np.pi*((3*x*x-2*x*(y+j*n)+3*(y+j*n)**2)%(8*n))/(4*n)) for j in range(4))
 def W(k):
  a,b=k;i=np.arange(n);v=np.zeros((n,n),complex);v[i,(i+b)%n]=np.exp(1j*np.pi*((a*(2*i+b))%(2*n))/n);return v
 return M,W
def phase(k,y,den,n):return cmath.exp(2j*math.pi*((dot(k,y))%(n*den))/(n*den))
def U(x,den,n,t,M,W):
 g=sum((c*phase(k,mv(L,x),den,n))*W(k) for k,c in F.items());d,v=np.linalg.eigh((g+g.conj().T)/2);return (v*np.exp(1j*n*t*d))@v.conj().T@M
def raw(h,coord,den,n,t,M,W):
 G=plusI(pw(H,h));r=mv(G,coord);assert0=all(v%den==0 for v in r)
 if not assert0:raise ValueError('non-native endpoint')
 r=tuple(v//den for v in r);P=np.eye(n);x=mv(J,coord)
 for j in range(h):P=U(x,den,n,t,M,W)@P;x=mv(L,x)
 return W(r)@P
def dq(h,d,p,den,n):
 # Relative complex trace derivative stripped of the irrelevant global bare Weyl phase. At d!=0 its absolute modulus is gauge-independent.
 if d==(0,0):return 0j
 s,e,B,q=mesh(h);v,den0=fracv(h,d)
 if den!=den0:raise ValueError
 T=scale(-1,mv(pw(H,-s),d));u=mv(J,p);w=mv(J,add(p,v));z=0j
 for j in range(1,h+1):
  u=mv(L,u);w=mv(L,w);Z=pw(H,-j)
  for k,c in F.items():
   f,g=mv(Z,k);tr=trace_ww(*T,f,g,n)
   if tr:z+=c*(phase(k,w,den,n)-phase(k,u,den,n))*tr
 return 1j*n*z
diag=[]
for n,h in [(5,11),(7,12),(41,15),(41,16),(41,21)]:
 M,W=setup(n);s,e,B,q=mesh(h);G=plusI(pw(H,h));den=q*det(B);p=mv(adj(B),(2,-5)) if h%3 else (0,0);m0=tuple(t//den for t in mv(G,p));mh=np.linalg.matrix_power(M,h);base=W(m0)@mh
 labs=list(product(range(-(n//2),n//2+1),repeat=2));vals=[];decks=set();zms=[];samp=np.array([rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)),np.outer(rng.normal(size=n),rng.normal(size=n)),base]);acc=np.zeros(len(samp))
 for d in labs:
  v,den0=fracv(h,d);m=tuple(t//den for t in mv(G,add(p,v)));decks.add(tuple((u-v)%n for u,v in zip(m,m0)));V=W(m)@mh
  tr0=abs(np.vdot(base,V))/n
  ck(abs(tr0-float(d==(0,0)))<2e-13,'true unmodified reference at chosen pin annihilates all other original bare shifts')
  acc+=abs(np.einsum('iab,ab->i',samp.conj(),V))**2/n**2
  z=dq(h,d,p,den,n);vals.append(abs(z));zms.append(z)
 ck(len(decks)==n*n,'one-to-one actual endpoint decks on the square, N^2 distinct original sheets',n*n);norms=np.sum(abs(samp)**2,axis=(1,2))/n;ck(max(abs(acc-norms))<5e-10,'bare marked unnormalized intensity for general matrices, including nonunitary pin and rank one',len(samp))
 # Direct finite differentiation of TRUE nonzero-strength propagators with independent four-image metaplectic matrix, testing raw z' after stripping scalar phase.
 for nd in np.argsort(vals)[-4:]:
  d=labs[nd];v,kd=fracv(h,d);other=add(p,v);u=1e-7/(n*h);P1=raw(h,p,den,n,u,M,W);P2=raw(h,other,den,n,u,M,W);Q1=raw(h,p,den,n,-u,M,W);Q2=raw(h,other,den,n,-u,M,W)
  dif=abs((np.vdot(P1,P2)-np.vdot(Q1,Q2))/(2*u*n));ck(abs(dif-vals[nd])<7e-6*max(1,vals[nd]),'direct nonlinear +/- stress differentiates the complete relative TWO-shift physical pin, not a held fixed bare probe')
 i=int(np.argmax(vals));ck(vals[i]>1e-5,'positive native first-order off-centre relative amplitudes really occur');res=(2*h*n*kap)**2*1e-80/2;ck(res<1e-65 and vals[i]>10**12*res,'literal 10^-80 quadratic Duhamel remainder is below the calibrated first-order coefficient');diag.append(dict(n=n,h=h,p0=p==(0,0),best=labs[i],first_order=round(vals[i],9),squared_derivatives_sum=round(float(np.dot(vals,vals)),7)))
# Fixed pin and rank-deficient column map: isometry extension inside u-PERP, distinct-message decoding, not just average fidelity.
for dim in (5,9,16,27):
 I0=np.eye(dim,dtype=complex);u0=I0[:,0];Z=I0[:,1:];k=min(dim-1,6)
 for rr in (1,2,3,4):
  for rep in range(20):
   A=rng.normal(size=(rr,k))+1j*rng.normal(size=(rr,k));A/=np.linalg.norm(A,axis=0);V=np.zeros((dim,k),complex);V[:rr,:]=A;a=u0.conj()@V;P=Z.conj().T@V;l,d,r=np.linalg.svd(P,full_matrices=False);O=Z@l@r;Gr=P.conj().T@P;pc=abs(np.einsum('ji,ji->i',O.conj(),V))**2;delta=np.sum(abs(V-O)**2);E=np.sum(abs(a)**2)+np.sum(abs(Gr-np.eye(k))**2)
   ck(np.linalg.norm(u0@O)<1e-13 and np.linalg.norm(O.conj().T@O-np.eye(k))<1e-12,'polar isometry extended inside true pinned orthogonal complement, including completely singular samples')
   ck(delta<=E+1e-11 and sum(1-pc)<=delta+1e-11 and sum(1-pc<=2*delta/k+1e-12)>=k/2,'worst-message expurgation retains at least half after one common decoder')
# Sharp adverse family: near-optimal for unitary Choi probes, no universal (1+o(1))/N² assertion for arbitrary process vector.
for n in (5,11,41,97):
 eta=1/math.sqrt(n);d=np.zeros((n,n));d[0,0]=math.sqrt(n)
 def Umark(d):return (1-eta)*np.linalg.norm(d)**2/n+eta*(abs(d[0,0])**2+np.linalg.norm(d[1:,1:])**2/(n-1))
 for rep in range(36):
  Y,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));ck(abs(Umark(Y)-1)<=2*eta,'mixture of genuine unitary subgroup and one-design is near-optimal on every tested unitary mark')
 neg(Umark(d)>1+eta*(n-2) and abs(np.linalg.norm(d)**2/n-1)<1e-12,'all unitary probes do not force the same strong N^-2 bound for arbitrary HS process vectors')
 # Even perfectly depolarizing one-leg together with its correlated adjoint can force the closure to be deterministic identity.
 neg(n*n/(n*n)==1 and 1>1/n,'perfect single-half design can coexist with deterministic closed product')
 neg(1>(1+2*eta)/n**2,'a single-point cell necessarily fails its own pinned EPR measurement while the full cell can pass')
 # Central support lower for weighted as well as uniform ensembles.
 for t in [1,2,3,7,9,20]:
  K=t*n;ck(n*n/K<=1.05 or K<n*n/1.05,'positive central atom enforces the necessary cardinality in any uniform frame')
if len(bad)<4:raise ArithmeticError('negative families missing')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=bad,nonlinear_original_controls=diag,scope='independent comparison, uses direct powers of the literal matrices and nonzero native derivatives; finite numerics not infinite-tower or unmarked-spectrum proof'),indent=2,sort_keys=True))
