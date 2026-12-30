from fractions import Fraction as F
import random, math
import scipy.integrate as si
random.seed(2333811)
# Exact discrete G_d(t)^2 coefficients and light monomial angular shifts.
checks=0
for N in [3,5,11,41,101]:
  for _ in range(120):
    d=random.randint(1,2*N); k=random.randint(0,N); L=random.randint(0,N-2)
    brute=sum(1 for r in range(d) for s in range(d) if r+s+k==L)
    b=lambda ell:max(0,min(ell+1,2*d-1-ell))
    assert brute==b(L-k)
    assert abs(b(L-k)-b(L))<=k
    checks+=1
print('exact angular multiplicity and shift checks',checks,'PASS')
# Rational sign certificates.
Cminus=F(5,2704); Cplus=F(11,10368); Pconst=F(7,185856); Qconst=F(16,49)
assert F(1,8)*F(40,169)*F(1,16)==Cminus
assert F(11,16)*F(1,16)*4*F(8,81)*F(1,16)==Cplus
assert F(1,32)*F(1,16)*F(21,32)*F(32,1089)==Pconst
assert F(8,3)*F(12,49)*F(1,2)==Qconst
assert F(25,16)-F(187,128)==F(13,128)
assert 4*9*3*F(13,128)>10
assert F(5,2)**10>Qconst/Pconst
print('rational persistent-sign and crossover certificates PASS')
# Independent numerical sign checks of continuous A_s (no reliance in proof).
w=lambda t:16*(4*t-5)**2 if 1.25<=t<=1.5 else (16*(7-4*t)**2 if 1.5<t<=1.75 else 0)
g=lambda t:(t-1)/t**2
for s in [0,.025,.05,.1,.25,.5,1,2,3]:
 c=4*math.pi**2*s
 P=si.quad(lambda q:w(q)*si.quad(lambda v:(1-v)*g(q-v)*math.exp(-c*(q-v)*q),0,q-1,epsabs=1e-180)[0],1.25,1.75,points=[1.5],epsabs=1e-160)[0]
 Q=si.quad(lambda q:w(q)*g(q)*si.quad(lambda v:(1-v)*math.exp(-c*q*(q+v)),0,1,epsabs=1e-180)[0],1.25,1.75,points=[1.5],epsabs=1e-160)[0]
 if s==0: assert P<Q
 if s==3: assert P>Q
 print('s',s,'A_s',P-Q)
