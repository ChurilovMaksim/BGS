"""Referee: independently enumerate sine Fourier projection cumulants and integrate splines."""
from fractions import Fraction as F
import itertools as I, math, cmath, json
import sympy as sp
def allparts(x):
 if not x:yield ();return
 for a in allparts(x[1:]):
  yield ((x[0],),)+a
  for i,s in enumerate(a):yield a[:i]+((x[0],)+s,)+a[i+1:]
def cumul(n,sh):
 ans=F(0)
 for p in allparts(tuple(range(4))):
  l=len(p)
  for order in I.permutations(p):
   inc=[sum(sh[ix] for ix in b) for b in order]
   v=[0]+list(I.accumulate(inc))
   amt=max(0,n-max(v)+min(v)) if v[-1]==0 else 0
   ans+=F((-1)**(l-1)*amt,l)
 return ans
count=balance=0
for n in [2,3,7,10]:
 for a,b,c,d in I.product(range(n,n+4),repeat=4):
  chk=cumul(n,(a,-b,c,-d))
  rhs=(n-max(n-abs(a-b),0)-max(n-abs(a-d),0)) if a+c==b+d else 0
  assert chk==rhs;count+=1;balance+=int(a+c==b+d)
z=sp.symbols('z');x=sp.symbols('x')
q=lambda s:sp.Piecewise((1-abs(s),abs(s)<=1),(0,True))
def overlap(t):
 nodes=sorted(set([-1,0,1,-1-t,-t,1-t]))
 acc=0
 for a,b in zip(nodes,nodes[1:]):
  mid=(a+b)/2
  if abs(mid)>=1 or abs(mid+t)>=1:continue
  p=(1-(x if mid>0 else -x))*(1-((x+t) if mid+t>0 else -(x+t)))
  acc+=sp.integrate(p,(x,a,b))
 return acc
for j in range(25):
 zz=sp.Rational(j,12); ans=sp.Rational(2,3)-zz**2+zz**3/2 if zz<=1 else (2-zz)**3/6
 assert sp.simplify(overlap(zz)-ans)==0
p=sp.Rational(2,3)-z**2+z**3/2;v=(2-z)**3/6
cu=8*(sp.integrate((z/2-1)*p**2,(z,0,1))+sp.integrate((z/2-1)*v**2,(z,1,2)))
assert cu==sp.Rational(-167,105)
fourth=2*sp.Rational(8,3)**2+cu
assert fourth==sp.Rational(3979,315)
weights=[F(60,41),F(140,41),F(108,41),F(28,41)]
p0=F(5,41)
anglehell=8*p0*sum(weights)*(1-F(1,2)*(F(3,10)*F(22,7))**2)
assert anglehell>4
bounds=[]
for delta in (F(1,10**20),F(6,10**12),F(965,10**7),F(1,10**4)):
 lb=F(256,5)-F(1024,41)-256*14*F(22,7)*F(41,5)*delta
 assert lb>16;bounds.append(float(lb))
onecut=0
for T in (41,41**2,41**4,41**7):
 for a in (F(1,2),F(61,100),F(2,3),F(7,10),F(4,5),F(1),F(3,2)):
  s=T**-float(a); L=max(1,math.ceil(s*T))
  lhs=s*math.sqrt(T*L)+s*s*T**1.5/math.sqrt(L)+s*s*T
  rhs=s*math.sqrt(T)+s**1.5*T+s*s*T
  assert lhs<=3*rhs+1e-12;onecut+=1
print(json.dumps(dict(independent_ordered_partition_spectral_cumulants=count,balanced_including_ties=balance,
 independent_piecewise_tent_convolutions=25,reference_cumulant=str(cu),fourth=str(fourth),
 exact_bare_angle_lower=float(anglehell),certified_bounded_test_lower=bounds,
 finite_cut_scale_checks=onecut),indent=2))
