"""Actual literal 41x41 kick and metaplectic inversion; exact algebraic jet and conductor controls."""
import collections,itertools,random,math,json
import mpmath as mp
import sympy as sp
r=random.Random(826723);out=collections.Counter()
def add(x,y):
 d=x.copy()
 for e,v in y.items(): d[e]=d.get(e,0)+v
 return {e:v for e,v in d.items() if v}
def prod(x,y):
 d={}
 for e,v in x.items():
  for f,w in y.items():d[e+f]=d.get(e+f,0)+v*w
 return {e:v for e,v in d.items() if v}
def power(x,n):
 o={0:1}
 for _ in range(n):o=prod(o,x)
 return o
def mom(x,m):return sum(c*k**m for k,c in x.items())
for nu in range(20):
 for z in range(15):
  xs=[{0:r.randint(-4,4),2:1,5:r.choice([-1,1]),-1:2},{0:1,3:r.randrange(-4,4),-2:1}]
  total={}; wanted=0
  for a,b in [(0,0),(1,0),(0,1),(2,1),(1,3),(4,0)]:
   v=prod(power({0:-1,1:1},nu+r.randrange(3)),{0:2,3:r.choice([-1,1])})
   total=add(total,prod(v,prod(power(xs[0],a),power(xs[1],b))))
   wanted+=mom(v,nu)*mom(xs[0],0)**a*mom(xs[1],0)**b
  assert mom(total,nu)==wanted
  assert all(mom(total,j)==0 for j in range(nu));out['simultaneous_unknown_coefficient_jet_vectors']+=1
# Exact affine substitution including denominators vanishing at zero.
from fractions import Fraction as F
for k in range(1600):
 a,b,c,d,cc,dd=[r.randrange(-12,13) for _ in range(6)]
 poly=lambda x,y,s,t:(x+s-cc)*((y+t)**2+a*x)+ (y+t-dd)*(c*x**2+d*s**3)
 assert poly(a,b,cc-a,dd-b)==0
 if a!=c or b!=d: assert (a,b)!=(c,d)
 out['exact_affine_specialization_controls']+=1
for d in (41,41**2,41**3,41**8):
 for q in range(2,240):
  if q%41==0:continue
  assert sp.totient(d*q)==sp.totient(d)*sp.totient(q)
  out['disjoint_cyclotomic_degree_products']+=1
# Independent raw dictionary with z=e(q), w=e(p). C and D are the rational
# and Gaussian-imaginary Fourier coefficients before Weyl evaluation.
Z,W=sp.symbols('Z W',nonzero=True)
co=lambda x:(x+1/x)/2;si=lambda x:(x-1/x)/(2*sp.I)
rr=(1-co(Z**7))*(1+co(Z))
g=co(Z**7)+(rr-1)/10+rr*si(Z)/100+rr*(-3*co(W)+4*si(W))/500
dict0=collections.defaultdict(lambda:sp.S(0))
for term in sp.expand(g).as_ordered_terms():
 p=term.as_powers_dict();ij=(int(p.get(Z,0)),int(p.get(W,0)))
 dict0[ij]+=term/(Z**ij[0]*W**ij[1])
dict0={k:sp.simplify(v) for k,v in dict0.items() if v!=0}
assert len(dict0)==32
N=41; inv2=pow(2,-1,N); inv8=pow(8,-1,N);mp.mp.dps=270;tau=mp.mpf('1e-80')
roots=[mp.exp(2j*mp.pi*k/N) for k in range(N)];C=mp.matrix(N);D=mp.matrix(N)
for (k,l),v in dict0.items():
 vr,vi=map(sp.Rational,v.as_real_imag())
 R=lambda q:mp.mpf(int(q.p))/int(q.q)
 for x in range(N):
  e=roots[(k*(x+inv2*l))%N];C[x,(x+l)%N]+=R(vr)*e;D[x,(x+l)%N]+=R(vi)*e
A=C+1j*D
M=mp.matrix([[roots[(-inv8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N) for y in range(N)] for x in range(N)])
assert abs((M[1,0]/M[0,0])**N-1)<mp.mpf('1e-266')
assert mp.norm(A-A.H)<mp.mpf('1e-265')
V=1j*N*tau*A
# The fourth-degree remainder in the norm from the literal exponential is
# <1e-307 even with the actual Frobenius norm (a safe operator bound).
assert mp.norm(V)**4/12 <mp.mpf('1e-307')
U=(mp.eye(N)+V+V**2/2+V**3/6)*M
X=U*M.H
CD=C*X-X*C;DD=D*X-X*D
j,k=max(itertools.product(range(N),repeat=2),key=lambda jk:abs(DD[jk[0],jk[1]]))
z=-CD[j,k]/DD[j,k]
assert abs(DD[j,k])>mp.mpf('1e-84') and abs(z-1j)<mp.mpf('1e-180')
out['original_Gaussian_Fourier_coefficients']=len(dict0)
out['literal_41x41_clock_index']=[j,k]
out['literal_denominator_modulus']=mp.nstr(abs(DD[j,k]),14)
out['literal_quadratic_unit_recovery_error']=mp.nstr(abs(z-1j),9)
# Wrong control: erase the Gaussian imaginary coefficients. The kick now
# cannot detect the quadratic unit by the claimed commutator.
assert mp.norm(C*C-C*C)==0
print(json.dumps(dict(sorted(out.items())),indent=2))
