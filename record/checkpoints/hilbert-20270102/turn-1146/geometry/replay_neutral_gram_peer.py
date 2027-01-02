"""Directed exchange, Gram sign, cutoffs, positivity and odd/even placement tests; not an asymptotic W6 proof."""
import itertools,random,json,cmath,math
from fractions import Fraction as F
import numpy as np
rng=random.Random(38491)
switch=phase=0.;cut=rot=wedge=odd=0
for d in range(1,32):
 for _ in range(25):
  A,B=35,42; p={j:complex(rng.random(),rng.random()) for j in range(-A,B+d+1)}
  z={j:complex(rng.random(),rng.random()) for j in range(-A,B+1)}
  pos=sum(z[j] for j in range(-A,B))-sum(p[j] for j in range(-A,B+d))
  neg=sum(p[j+d] for j in range(-A-d,B))-sum(z[j+d] for j in range(-A-d,B-d))
  switch=max(switch,abs(pos+neg));assert abs(pos+neg)<1e-12;cut+=1
  P,Q,T,Tz=[cmath.exp(2j*math.pi*rng.random()) for _ in range(4)]
  f=Q*P/T;inv=Tz/Q*(T/P/Tz) # reversed temporal, stable and unstable transports
  phase=max(phase,abs(inv*f-1));assert abs(inv*f-1)<1e-12;rot+=1
for m in (101,102,211,212):
 h=(m+1)//2;pi=2*h-m
 for R in (2,3,7):
  for d in range(1,R+1):
   for r,s in itertools.product(range(-R,R+1),repeat=2):
    kset=[]
    for k in range(1,m-d):
     l1=k+r;l2=m-k+s-d
     if l1>=h and l2>=h:
      kp=m-k-d;rp=l2-kp;sp=kp+l1-m+d
      assert kp>0 and (rp,sp)==(s,r)
      kset.append(k)
    n=max(0,r+s-d-pi+1);assert n==len(kset)
    odd+=int(pi and len(kset)!=max(0,r+s-d+1))
    wedge+=1
# Exact two toroidal clocks, including odd half-open reflected boundaries.
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def mv(A,u):return (A[0]*u[0]+A[1]*u[1],A[2]*u[0]+A[3]*u[1])
M=[I]
for j in range(35):M.append(mm(M[-1],L))
def root(m,v):
 a,b,c,d=M[m];a-=1;d-=1;det=a*d-b*c
 return (F(d*v[0]-b*v[1],det)%1,F(a*v[1]-c*v[0],det)%1)
def toral(x,m):return [mv(M[i],x) for i in range(m)]
def rr(w,inv):return tuple(-((-a+F(1,2))%1-F(1,2)) if inv else (a+F(1,2))%1-F(1,2) for a in w)
def shift(x,i):return x[i:]+x[:i]
def flags(X,Y,b,inv):
 m=len(X);wi=[rr((x-X2 for x,X2 in zip(X[i],Y[(i+b)%m])),inv) for i in range(m)]
 e=[mv(L,wi[i])==wi[(i+1)%m] for i in range(m)];fs=[]
 for i in range(m):
  if e[i] and not e[(i-1)%m]:
   t=1
   while e[(i+t)%m]:t+=1
   fs.append((i,t))
 return fs
physical=0;ti=0
for m in (5,6,9,10,15):
 for it in range(10):
  X=toral(root(m,(rng.randint(-20,20),rng.randint(-20,20))),m);Y=toral(root(m,(rng.randint(-20,20),rng.randint(-20,20))),m)
  fs=[(b,i,l) for b in range(m) for i,l in flags(X,Y,b,False)]
  for f1,f2 in itertools.combinations(fs,2):
   a,i,u=f1;b,j,v=f2;d=(b-a)%m;k=(j-i)%m
   if not (0<d<m//2 and 0<k<m-d):continue
   XX=shift(Y,(j+b)%m);YY=shift(X,j%m)
   assert (0,v) in flags(XX,YY,0,True) and (m-k-d,u) in flags(XX,YY,d,True)
   if (0,v) not in flags(XX,YY,0,False) or (m-k-d,u) not in flags(XX,YY,d,False):ti+=1
   physical+=1
# Positive calibration rescales the factors but a signed symmetry alone would allow an overall minus.
rrng=np.random.default_rng(5768);gram=ref=0;negw=0;maxer=0
for radius in (2,4,8):
 for d in range(1,radius+1):
  a=rrng.normal(size=2*radius+1)+1j*rrng.normal(size=2*radius+1)
  c=math.exp(rng.uniform(-2,2));Lplus=abs(a)+.1;Lm=c*Lplus;Iminus=c*a.conjugate()
  assert np.max(abs(a[:,None]*Lm[None,:]-Iminus.conjugate()[:,None]*Lplus[None,:]))<1e-12
  for sign in (-1,1):
   B=sign*a[:,None]*Iminus[None,:];assert np.linalg.norm(B-B.conj().T)<1e-11
   if sign<0:assert min(np.linalg.eigvalsh(B))<-.1
   else:assert min(np.linalg.eigvalsh(B))>-1e-11 and np.linalg.matrix_rank(B,1e-8)==1
   gram+=1
  for pi in (0,1):
   coords=np.arange(-radius,radius+1);kern=np.maximum(0,coords[:,None]+coords[None,:]-d-pi+1)
   den=np.vdot(a,kern@a);Fc=lambda v:sum(a[i+radius] for i in coords if i>=v)
   de=sum(Fc(-t)*Fc(d+pi+t).conjugate() for t in range(-3*radius-2,3*radius+3))
   er=abs(de-den);assert er<1e-10;maxer=max(maxer,float(er));negw+=int(min(np.linalg.eigvalsh(kern))<-.1);ref+=1
print(json.dumps(dict(complex_exact_cutoff_exchange_pairs=cut,maximum_cutoff_error=switch,deck_transport_reversals=rot,max_rotor_residual=phase,
 integral_wedge_counts=wedge,odd_clock_incorrect_if_pi_dropped=odd,actual_torus_flag_exchanges=physical,
 true_mirror_required_samples=ti,signed_only_adverse_and_true_gram=gram,cumulative_reflection_controls=ref,
 indefinite_reflection_examples=negw,max_cumulative_error=maxer),sort_keys=True,indent=2))
