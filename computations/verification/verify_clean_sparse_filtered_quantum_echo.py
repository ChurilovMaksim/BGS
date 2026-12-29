#!/usr/bin/env python3
"""Finite calibration, strip/filter, true word and spectator tests, not proofs of quantum limits."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import ceil,cos,log2,pi,sin
from cmath import exp
import json

def ceilq(z):return -((-z.numerator)//z.denominator)
def nearest(z):return (2*z.numerator+z.denominator)//(2*z.denominator)
a=44 # rational > 2*pi*7, model only for independent lattice arithmetics
cal=Counter()
for J in (9,12,17,27):
 A=64*(J+1); U=F(1,A**(8*J)); T=U*U
 for K in (A**(40*J)+1, A**(42*J)+3):
  for j0 in (3,4,7,J-1):
   low=a*U/K
   for target in (low*(1+F(1,99)),T/3,T,5*T,F(U,3),(1-F(1,17))*U):
    # choose a true odd multiple N of odd K; construct near first crossing at chosen depth.
    raw=target*K**(j0+1)/a**j0
    N=K*(2*(raw//(2*K))+1)
    assert K%2==N%2==1 and N%K==0
    lam=lambda i:F(N*a**i,K**(i+1))
    assert lam(j0-1)>U>=lam(j0) and K*lam(j0)==a*lam(j0-1)
    j=min(i for i in range(2,J+1) if lam(i)<=U); assert j==j0
    m=max(1,ceilq(T/lam(j))); delta=F(m,K); strength=m*lam(j)
    assert low<lam(j)<=U and T<=strength<=2*U and delta<=F(1,K)+U/a<1
    assert A**(4*j)*(F(1,K)+delta+F(1,N*N))<F(1,A**(3*J))
    R=ceil(64*J*log2(A)); assert 2*7<R<K
    # word-cost estimate and signed projective movement after applying true repeated powers, no compressed word trick.
    actual_budget=(F(1,strength)+R)*(2**(j+4)+2)
    assert actual_budget<=A**(18*J) and actual_budget*F(1,A**(24*J))<=F(1,A**(6*J))
    cal['integer_calibrations']+=1;cal['multiple_last_increments']+=(m>1);cal['one_last_increment']+=(m==1)

# For a noncommuting two-by-two exact representation, show final shifted right-generator formula,
# including the multiplication order and nonzero error of the wrong formula.
Z=F(0); O=F(1)
I=((O,Z),(Z,O)); X=((Z,O),(O,Z)); H=((O,O),(O,-O)); P=((O,Z),(Z,-O))
def mp(M,N):return tuple(tuple(sum(M[i][k]*N[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def tr(M):return tuple(tuple(M[j][i] for j in range(2)) for i in range(2))
def sub(M,N):return tuple(tuple(M[i][j]-N[i][j] for j in range(2)) for i in range(2))
def scale(a,M):return tuple(tuple(a*x for x in r) for r in M)
def comm(M,N):return mp(mp(mp(M,N),tr(M)),tr(N))
def rotor(t):return (((1-t*t)/(1+t*t),-2*t/(1+t*t)),(2*t/(1+t*t),(1-t*t)/(1+t*t)))
right=0;bad=0;spec=0
for t in range(1,9):
 for u in range(2,7):
  U=rotor(F(t,u+1)); B=((F(t),F(2-u)),(F(2-u),F(-t))); T=mp(rotor(F(u,t+4)),P)
  trans=lambda M:mp(mp(T,M),tr(T))
  # U'=U iB, derivative of (T.U)U* with common factor i removed
  V=mp(trans(U),tr(U)); dV=sub(mp(trans(mp(U,B)),tr(U)),mp(mp(trans(U),B),tr(U)))
  correct=mp(mp(U,sub(trans(B),B)),tr(U))
  assert mp(tr(V),dV)==correct;right+=1
  bad+=(mp(mp(tr(U),sub(trans(B),B)),U)!=correct)
assert bad>0
# Exact unitary scalar and nonscalar commutator spectators.
assert comm(P,X)==scale(-1,I) and comm(P,comm(P,X))==I
for k in range(1,19):
 T=mp(rotor(F(k,k+1)),P); Q=comm(P,T)
 assert Q!=I and Q!=scale(-1,I) and comm(P,Q)!=I
 # Maximally entangled sum is fixed by (U x U) for each orthogonal U; thus an arbitrary
 # strong spectator cannot be assumed harmless on a pure physical one-copy space.
 for U in (P,T): assert mp(U,tr(U))==I
 spec+=1

# True rounded centres need not divide K. Compare each actual root against exact Fourier selector,
# including finite-grid alias and deliberately small-grid failure. The following finite tests
# concern Fourier arithmetic/roundoff only, not the native asymptotic strip theorem.
fil=0;coll=0;rounded=0;aliased=0
for R in (15,23,29,44,63):
 K=R*81+2 # often neither multiple nor divisor
 for j in (3,4,5,6):
  for n in (-R-7,-R+7,-7,7,R-7,R+7,2,9,13,22):
   # Floating tests are only used for unit circle trig, exact modular selection counted separately.
   expected=(int((n-7)%R==0)+int((n+7)%R==0))/2
   vals=[cos(2*pi*7*l/R)*exp(2j*pi*n*l/R) for l in range(R)]
   exact=sum(vals)/R
   get=lambda l:nearest(F(l*K,R)); rv=sum(cos(2*pi*7*l/R)*exp(2j*pi*n*get(l)/K) for l in range(R))/R
   assert abs(exact-expected)<6e-13
   assert abs(rv-exact)<=pi*abs(n)/K+6e-13
   # derivative divided by (2*pi*7)^j gives exactly (+/-i)^j on the true stripes.
   if abs(n)==7: assert abs((1j*n/7)**j-((1j if n==7 else -1j)**(j%4)))<1e-14
   if expected and abs(n)!=7: assert abs(n)>=R-7;aliased+=1
   fil+=1; rounded+=int(R%2==1 and K%R!=0)
for R in (1,2,7,14):
 assert (7-R)%R==7%R and (7-(-7))%R==0;coll+=1
# Signed integer repeats: exact algebra with rational weights, including negatives and rounding ties.
rounding=0
for K0 in (41,101,275):
 for R in (15,24,37):
  for lam in (F(1,1297),F(2,55),F(1,21),F(2,15)):
   for s in (F(1,4),F(2,3)):
    costs=[];err=F()
    for l in range(R):
     b=F((3*l+2)%K0,K0)*2-1; r=s*b/(R*lam); n=nearest(r)
     assert abs(n-r)<=F(1,2);costs.append(abs(n));err+=abs(lam*n-s*b/R)
    assert lam*sum(costs)<=s+R*lam/2 and err<=R*lam/2;rounding+=1
print(json.dumps({**dict(cal),"exact_noncommuting_final_right_generators":right,"wrong_conjugation_rejected":bad,"nonscalar_spectator_countermodels":spec,"true_stripe_and_alias_cases":fil,"nondivisible_mesh_tests":rounded,"nontrivial_high_alias_modes":aliased,"two_stripes_collide_small_grid":coll,"rational_signed_power_rounding_lists":rounding},sort_keys=True,indent=2))
