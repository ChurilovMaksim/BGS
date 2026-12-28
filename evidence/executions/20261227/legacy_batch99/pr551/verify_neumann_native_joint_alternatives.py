"""Exact rational cubic trace and prime-41 q-half base tile leading jet guard.
Finite checks only; toric comparison/exact all-level gluing proved separately."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import gcd
import sympy as sp
p=41; x=sp.Symbol('x');F=lambda t:sp.Poly(t,x,modulus=p)
# Diagonal Laurent cubic constant, no trigonometric floating point.
z=sp.Symbol('z');I=sp.I
c=lambda k:(z**k+z**(-k))/2
sn=(z-z**-1)/(2*I)
r=(1-c(7))*(1+c(1));d=c(7)+r/10+r*sn/100-sp.Rational(1,10)
mean=sp.expand(d**3).coeff(z,0);assert mean==-sp.Rational(273,20000)
assert 6*Q(1,50)**2*Q(77,50)<Q(273,20000)
assert max(abs(int(term.as_powers_dict().get(z,0))) for term in sp.expand(d**3).as_ordered_terms())==27
# q-half J=(L+220I)/(-49 eta^2) at eta^0 and eta^1.
# q half substitutes C7->-C7, C1->-C1, S1->-S1.
# diag0=(4900+20)/49*x^2=0 mod41; diag1=-2/(49*i)*x^3.
a=pow(49,-1,p);c=-2*pow(49*9,-1,p)%p;h=pow(2,-1,p)
assert (4900+20)%p==0 and a==36 and c==33
# Continuant over F41[eta]/eta^2 plus derivative in translation u at u=0.
P0=[F(1),F(0)];P1=[F(x),F(-c*h**3)];U0=[F(0),F(0)];U1=[F(0),F(-3*c*h*h)]
for j in range(1,41):
 t=(j+h)%p;d=c*t**3%p;du=3*c*t*t%p;b=a*j*j%p;bu=2*a*j%p
 P2=[F(x)*P1[0]-b*b*P0[0],F(x)*P1[1]-d*P1[0]-b*b*P0[1]]
 U2=[F(x)*U1[0]-b*b*U0[0]-2*b*bu*P0[0],F(x)*U1[1]-d*U1[0]-du*P1[0]-b*b*U0[1]-2*b*bu*P0[1]]
 P0,P1,U0,U1=P1,P2,U1,U2
assert U1[0].is_zero and U1[1]==F(-2)
assert sp.gcd(P1[0],P1[0].diff()).degree()==0
factors=[F(x),F(x+15),F(x-15),F(x**4+15*x**3+5*x**2+14*x+4),F(x**4-15*x**3+5*x**2-14*x+4),F(x**5+9*x**4+14*x**3-13*x**2-4*x+19),F(x**5+16*x**4-9*x**3-11*x**2-4*x-5),F(x**5-16*x**4-9*x**3+11*x**2-4*x+5),F(x**5-9*x**4+14*x**3+13*x**2-4*x-19),F(x**10-12*x**8-2*x**6-17*x**4+14*x**2-7)]
prod=F(1)
for v in factors:prod*=v
assert prod==P1[0]
assert sorted(v.degree() for v in factors)==[1,1,1,4,4,5,5,5,5,10]
# Irreducibility by Frobenius criterion, not a factorization oracle.
def powmod(a,n,f):
 out=F(1)
 while n:
  if n&1:out=(out*a).rem(f)
  a=(a*a).rem(f);n//=2
 return out
for v in factors:
 deg=v.degree();xt=F(x).rem(v);y=xt;check={deg//q for q in sp.factorint(deg)}
 for j in range(1,deg+1):
  y=powmod(y,p,v)
  if j in check:assert sp.gcd(v,y-xt).degree()==0
 assert y==xt
# Selected 4/5 branches, no third residue degree among factors divisible by 20.
assert not any(v.degree()%20==0 for v in factors)
# Same-base gluing arithmetic E0=2Q-2, G=Q, shift>=3Q-4, first divided diff correction >=2Q-3>1.
for Q0 in (41,41**2,41**3,41**4):
 assert 2*Q0-2>Q0 and 3*Q0-4>Q0 and 2*Q0-3>1
 assert Q0<40*Q0
print('PASS exact cubic mean / hopping margin, q-half chi_u=-2eta+O(eta^2), squarefree factor degrees 1,1,1,4,4,5,5,5,5,10 and selected 4/5 wall arithmetic')
