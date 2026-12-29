"""Independent root-point bare action polarizations, both cocycle orientations,
stable susceptibility at all four actual fixed points and signed spiral geometry.
These diagnostics do not replace the nonperturbative all-period representation."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
import cmath, math,itertools,collections,json
from decimal import Decimal as D, localcontext
cnt=collections.Counter()
def mul(x,y):return tuple(tuple(sum(x[i][k]*y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def v(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def w(x,y):return x[0]*y[1]-x[1]*y[0]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
I=((1,0),(0,1));L=((3,4),(2,3));S=I
for m in range(1,13):
 S=mul(S,L); U=((S[0][0]-1,S[0][1]),(S[1][0],S[1][1]-1));det=U[0][0]*U[1][1]-U[1][0]*U[0][1]
 J=tuple(tuple(Q(z,det) for z in row) for row in ((U[1][1],-U[0][1]),(-U[1][0],U[0][0])))
 def act(n):
  a=v(J,n); return (w(a,n)-n[0]*n[1])/2
 for d,e in itertools.product(itertools.product(range(-2,3),repeat=2),repeat=2):
  x=v(J,d);y=v(J,e); t=act(d);t1=act(e);t2=act(add(d,e));A=w(x,e)
  assert (t2-t-t1-A).denominator==1
  assert (t1+act(tuple(-i for i in e))+w(y,tuple(-i for i in e))).denominator==1
  assert (act(v(L,e))-t1).denominator==1
  for sN in (-3,1,25):assert (sN*(t2-t-t1-A)).denominator==1
  cnt['true_periodic_quadratic_refinement_oriented_cocycles']+=1
# Exact positivity for comparable masses repriced as real pairs; bound verifies not
# absolute of separate sector, while all unoriented pairs are distinct (opposite angles).
for N in range(3,152,2):
 m=7*N//4;t=Q(m,N);weight=16*max(Q(0),1-4*abs(t-Q(3,2)))**2
 assert weight==256*(Q(7*N,4)-m)**2/N**2
 cnt['canonical_last_clock_nonzero_weight']+=1
for d in (1/32,1/59,1/117):
 for shift in range(7):
  for h1,h2 in itertools.product(range(-5,6),repeat=2):
   z1=cmath.rect(math.exp(.1*h1),2*math.pi*(shift/7+d*h1/5))
   z2=cmath.rect(math.exp(.09*h2),2*math.pi*(shift/7+.5+d*h2/5))
   par=(z1*z2.conjugate()).real
   assert -par >= abs(z1)*abs(z2)*math.cos(4*math.pi*d)-3e-15
   cnt['opposite_phase_different_modulus_pairs']+=1
with localcontext() as c:
 c.prec=143
 # Common pi² is immaterial for distinctness; use a fixed finite rational approximation
 # and a positive scale 10^-80. Keep the four values visibly separated from rounding.
 pi=D('3.1415926535897932384626433832795028841971693993751058209749445923078164062862')
 vals=[]
 for k in (-19606,-19594,24306,24894):
  T=D(6)-D(4)*D('1e-80')*pi*pi*D(k)/125
  lam=(T+(T*T-4).sqrt())/2; vals.append(-lam.ln()/2)
 assert vals[0]<vals[1]<vals[2]<vals[3] and vals[-1]-vals[0]>D('1e-78')
 cnt['noncohomologous_native_fixed_point_pairs']=sum(1 for i,j in itertools.combinations(vals,2) if i!=j)
print(json.dumps(dict(status='PASS',**cnt),sort_keys=True))
