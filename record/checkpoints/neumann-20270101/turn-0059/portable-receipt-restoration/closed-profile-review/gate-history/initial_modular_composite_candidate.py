import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
import sympy as sp
import mpmath as mp
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(41390)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [('closed_unmarked_one_real_bounded_profile_and_clock_rigidity.md','90e158a246a44b3cdba351bcc76ff2fa2bb452971dc5aa4ea3d57a934e3d462b'),('finite_single_height_projective_trace_inverse.md','4ed438be11bb36c1431699b74de2d567c8008383ab9d2cc5e48b6d29e159ef7e')]:
 ck('frozen_source',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)

# Exact arithmetic in F_p(i) with p=3 mod 4, valid field. This independently
# tests the algebraic identities modulo several primes, not rational interpolation
# stability or a replacement for the analytic proof.
for p in (10007,65519,1047299):
 assert p%4==3 and sp.isprime(p)
 class G:
  __slots__=('a','b')
  def __init__(self,a=0,b=0):self.a=a%p;self.b=b%p
  def __add__(self,o):
   o=o if isinstance(o,G) else G(o);return G(self.a+o.a,self.b+o.b)
  __radd__=__add__
  def __neg__(self):return G(-self.a,-self.b)
  def __sub__(self,o):return self+-o
  def __rsub__(self,o):return G(o)+-self
  def __mul__(self,o):
   o=o if isinstance(o,G) else G(o);return G(self.a*o.a-self.b*o.b,self.a*o.b+self.b*o.a)
  __rmul__=__mul__
  def conj(self):return G(self.a,-self.b)
  def inv(self):
   f=pow((self.a*self.a+self.b*self.b)%p,-1,p);return self.conj()*f
  def __truediv__(self,o):return self*(o if isinstance(o,G) else G(o)).inv()
  def __eq__(self,o):
   o=o if isinstance(o,G) else G(o);return self.a==o.a and self.b==o.b
  def __bool__(self):return (self.a!=0 or self.b!=0)
  def __pow__(self,n):
   if n<0:return self.inv()**(-n)
   z=G(1);w=self
   while n:
    if n%2:z=z*w
    w=w*w;n//=2
   return z
 I=G(0,1)
 def sc(a,k):return [x*k for x in a]
 def add(a,b):
  n=max(len(a),len(b));return [(a[j] if j<len(a) else G())+(b[j] if j<len(b) else G()) for j in range(n)]
 def mul(a,b):
  n=len(a)+len(b)-1;c=[G() for j in range(n)]
  for i,x in enumerate(a):
   for j,y in enumerate(b):c[i+j]=c[i+j]+x*y
  return c
 def val(a,x):
  y=G()
  for c in reversed(a):y=y*x+c
  return y
 def euler(a):return [j*x for j,x in enumerate(a)]
 def refl(a,N):return [(a[N-j].conj() if 0<=N-j<len(a) else G()) for j in range(N+1)]
 def unit(t):return (1+I*t)/(1-I*t)
 def nullspace(M):
  M=[row[:] for row in M];rows=len(M);cols=len(M[0]);pivot=[];r=0
  for c in range(cols):
   s=next((k for k in range(r,rows) if M[k][c]),None)
   if s is None:continue
   M[s],M[r]=M[r],M[s];z=M[r][c].inv();M[r]=[q*z for q in M[r]]
   for k in range(rows):
    if k!=r and M[k][c]:
     z=M[k][c];M[k]=[x-z*y for x,y in zip(M[k],M[r])]
   pivot.append(c);r+=1
   if r==rows:break
  NS=[]
  for j in set(range(cols))-set(pivot):
   z=[G() for _ in range(cols)];z[j]=G(1)
   for i,c in enumerate(pivot):z[c]=-M[i][j]
   NS.append(z)
  return NS
 for N in (2,3,4,5,6):
  for rep in range(3):
   lam=[unit(G(j+rep+1)/19) for j in range(N)]
   P=[G(1)]
   for l in lam:P=mul(P,[G(1),-l.inv()])
   mn=sc(add(P,sc(euler(P),G(-2)/N)),I);md0=P
   radius=G(4)/5;q0=radius*unit(G(rep+1)/89);q1=radius*unit(G(rep+2)/71)
   a=val(mn,q0)/val(P,q0)
   B=add(mn,sc(P,-a.conj()));A=add(mn,sc(P,-a));anchor=val(A,q1)/val(B,q1)
   ck('exact_modular_nonzero_anchor',bool(anchor));A=sc(A,anchor.conj())
   A=[x*radius**j for j,x in enumerate(A)];B=[x*radius**j for j,x in enumerate(B)]
   an=add(mul(A,refl(B,N)),mul(refl(A,N),B));bn=sc(mul(B,refl(B,N)),2)
   points=[unit(G(j+2)/(300+rep)) for j in range(4*N+1)]
   if len(set((x.a,x.b) for x in points))<len(points) or any(not val(bn,x) for x in points):continue
   values=[val(an,x)/val(bn,x) for x in points];ck('exact_modular_real_profile',all(y.b==0 for y in values))
   M=[[x**j for j in range(2*N+1)]+[-y*x**j for j in range(2*N+1)] for x,y in zip(points,values)]
   NS=nullspace(M);ck('exact_modular_noiseless_interpolation',len(NS)>=1)
   for z in NS:
    ca=z[:2*N+1];cb=z[2*N+1:]
    ck('exact_modular_4Nplus1_cross_difference',not any(add(mul(ca,bn),sc(mul(cb,an),-1))))
   # Nonaffine real Mobius gauge, then recenter at q=0 to get relative Schur phase.
   X=add(sc(mn,2),sc(P,3));Y=add(mn,sc(P,2));a=val(X,G())/val(Y,G())
   A=add(X,sc(Y,-a));B=add(X,sc(Y,-a.conj()));w=B[0].inv();A=sc(A,w);B=sc(B,w)
   phases=[G(j)*B[j]/(G(j-N)*A[j]) for j in range(1,N) if A[j]]
   ck('exact_modular_nonclock_intermediate_phase',len(phases)>=1)
   t=phases[0];ck('modular_phase_unimodular',t*t.conj()==1)
   for j in range(N+1):ck('exact_modular_Euler_ratio_all_coefficients',G(j)*B[j]==t*G(j-N)*A[j])
   ck('exact_modular_flat_spectral_denominator',add(B,sc(A,-t))==P)
# Genuine e^{-1/N} height and vacuum normalization on arrays whose all poles escape.
mp.mp.dps=75
for N in (9,41,401,4001):
 for theta in (.5,1.3,2.4):
  # All labels the same chosen far angle: exact stationary origin root here may see vacuum.
  def m(z):return mp.cot((N*mp.mpf(theta)-z)/(2*N))
  mm=m(1j);bm=lambda z:(m(z)-mm)/(m(z)-mp.conj(mm))
  b0=lambda z:(z-1j)/(z+1j)
  # Repeated one-site denominator m is not an automorphism globally, but normalized nearby vacuum chart.
  err=abs((m(0.7+1.5j)-mp.re(mm))/mp.im(mm)-(0.7+1.5j))
  ck('vacuum_normalized_cotangent_approaches_z',err<=40/N)
  for t in (0.,.2,.7,1.,2.,-3.):
   ob=mp.re(bm(t+1j)*mp.conj(bm(1+1j)));vac=mp.re(b0(t+1j)*mp.conj(b0(1+1j)))
   ck('vacuum_projective_profile_limit',abs(ob-vac)<=40/N)
   ck('sharp_Schwarz_Pick_profile_bound',abs(ob)<=abs(t)/(mp.sqrt(5)*mp.sqrt(t*t+4))+mp.mpf('1e-60'))
  md('scaled_raw_vacuum_chart_error',err*N)
# Infinite periodic non-clock two-site list: equal transformed residues fails,
# although strict level interlacing succeeds. Compare true clock where residue flat.
for frac in (.13,.21,.33,.41,.5):
 L=4*np.pi
 def m(t):return 2*np.pi/L*(1/np.tan(np.pi*(0-t)/L)+1/np.tan(np.pi*(L*frac-t)/L))
 def der(t):return 2*(np.pi/L)**2*(1/np.sin(np.pi*t/L)**2+1/np.sin(np.pi*(L*frac-t)/L)**2)
 from scipy.optimize import brentq
 for lev in (-3,-.4,0.,.8,2.):
  a=brentq(lambda x:m(x)-lev,1e-8,L*frac-1e-8);b=brentq(lambda x:m(x)-lev,L*frac+1e-8,L-1e-8)
  ck('nonaffine_level_strict_interlaces',0<a<L*frac<b<L)
  ra,rb=1/der(a),1/der(b)
  if frac==.5:ck('clock_level_residues_equal',abs(ra-rb)<1e-10)
  else:ck('nonclock_level_interlacing_alone_not_flat',abs(ra-rb)>1e-5)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
