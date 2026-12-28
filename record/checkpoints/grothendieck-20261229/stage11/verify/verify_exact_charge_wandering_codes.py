"""Finite high-rank noncommutative repair and rational moment quadrature."""
if not __debug__: raise SystemExit('REFUSED: optimized interpreter')
import math, json, itertools as it
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(41129192);C={}
def ck(z,msg):
 if not z: raise RuntimeError(msg)
 C[msg]=C.get(msg,0)+1
def adj(a):return a.conj().T
def op(a):return np.linalg.norm(a,2)
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
for m in (1,2,3,5):
 for r in (1,2,4):
  L=2*m+3;d=r*L; V=np.zeros((d,d),complex);J0=np.eye(d,r,dtype=complex)
  for z in range(L):V[((z+1)%L)*r:((z+1)%L+1)*r,z*r:(z+1)*r]=haar(r)
  H=haar(d);g=rng.uniform(-1,1,d); Id=np.eye(r);powers={h:np.linalg.matrix_power(V,h) for h in range(-2*m,2*m+1)}
  for rel in (.00002,.0003,.001):
   J=(H*np.exp(1j*rel*g))@adj(H)@J0; ix=list(range(-m,m+1));c={h:adj(J)@powers[h]@J for h in powers};E={h:c[h]-(Id if h==0 else 0) for h in ix};e=sum(op(z) for z in E.values());l=max(op(c[h]) for h in c if h!=0);ck(2*m*l+(2*m+1)*e<.5,'finite_contraction_range')
   A={h:np.zeros((r,r),complex) for h in ix}
   for loop in range(10):
    X=sum(powers[-h]@J@A[h] for h in ix)/2;J1=J+X
    phi={h:adj(J1)@powers[h]@J1-(Id if h==0 else 0) for h in ix};w={}
    for h in ix:
     linear=sum(c[h-t]@A[t]+A[t]@c[h-t] for t in ix)/2
     ck(op(phi[h]-E[h]-linear-adj(X)@powers[h]@X)<1e-12,'noncommutative_linearization')
     w[h]=A[h]-phi[h]
    ck(sum(op(z) for z in w.values())<=2*e+1e-12,'correction_ball');A=w
   ck(op(J1-J)<=e+1e-12,'initial_true_charge_code_stability')
   S=np.hstack([powers[h]@J1 for h in range(m+1)]);ck(op(adj(S)@S-np.eye((m+1)*r))<1e-11,'full_repaired_joint_Gram')
   for uu in range(m):ck(op(V@S[:,uu*r:(uu+1)*r]-S[:,(uu+1)*r:(uu+2)*r])<1e-11,'actual_interior_time_shift')
   for _ in range(3):
    b=rng.normal(size=m+1)+1j*rng.normal(size=m+1);b/=np.linalg.norm(b);v=rng.normal(size=r)+1j*rng.normal(size=r);v/=np.linalg.norm(v);obs=adj(S)@sum(b[h]*powers[h]@J1@v for h in range(m+1));ck(np.linalg.norm(obs-np.kron(b,v))<1e-11,'coherent_syndrome_decoding')
# Full exact rational (NOT rounded complex) moments from actual rational
# unit-circle eigenvalues; rows use disjoint spectral support by construction.
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cpow(a,m):
 p=(F(1),F(0))
 for _ in range(m):p=mul(p,a)
 return p
def solve(a,y):
 a=[r[:]+[z] for r,z in zip(a,y)];n=len(a)
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]);a[i],a[j]=a[j],a[i];v=a[i][i];a[i]=[x/v for x in a[i]]
  for j in range(n):
   if j!=i:
    v=a[j][i];a[j]=[x-v*z for x,z in zip(a[j],a[i])]
 return [r[-1] for r in a]
for q in range(1,6):
 n=2*q+1
 for row in range(14):
  nodes=[]
  for j in range(n):
   theta=2*math.pi*(j+.045+row*.003+rng.uniform(-.02,.02))/n;z=F(math.tan(theta/2)).limit_denominator(47);nodes.append(((1-z*z)/(1+z*z),2*z/(1+z*z)))
  H=[[F(1)]*n]+[[cpow(x,h)[a] for x in nodes] for h in range(1,q+1) for a in range(2)];v=solve(H,[F(1)]+[F(0)]*(2*q));ck(min(v)>0 and sum(v)==1,'exact_positive_wandering_spectral_row')
  for a,h in it.product(range(2),range(1,q+1)):ck(sum(s*cpow(x,h)[a] for x,s in zip(nodes,v))==0,'exact_rational_vanishing_moment')
# Bands and windows: one full multiplied period always supplies enough points
# up to the exact 2-arc discrepancy on a non-grid-aligned cut.
for d in (233,523,769):
 phase=[F((13*i)%d,d) for i in range(d)]
 for den in (1,2,3,7):
  w=F(1,den) if den==1 else F(2,2*den-1);k=math.ceil(1/w)
  for cut in (F(0),F(1,37),F(31,35)):
   for bins in (5,8,13):
    cells=[0]*bins
    for s in phase:
     if (s-cut)%1<F(1,k):cells[math.floor((s*k%1)*bins)]+=1
    ck(min(cells)>=F(d,k*bins)-2,'wrapped_disjoint_actual_band_occupancy')
# Local moment repair really needs control of 2m (not merely m). For m=1
# and V=diag(1,-1), J=(1,1)/sqrt2, C_1=0 but C_2=1; the imaginary mode
# is missing from derivative. Also a spectrum inside a semicircle cannot
# yield any wandering code for the unscaled one-step moment.
v=np.diag([1.,-1.]);j=np.array([[1.],[1.]])/math.sqrt(2);cor=(1j*np.linalg.inv(v)@j-1j*v@j)/2;ck(op(adj(j)@v@j)<1e-14 and op(adj(j)@v@v@j)>.99 and op(cor)<1e-14,'twice_bandwidth_linearization_obstruction');ck(min(math.cos(2*math.pi*x) for x in (0,.03,.05,.1))>0,'unscaled_narrow_band_negative')
print(json.dumps(C,sort_keys=True))
