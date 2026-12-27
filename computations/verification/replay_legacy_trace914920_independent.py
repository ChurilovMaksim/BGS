if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from math import log, sqrt, factorial
from fractions import Fraction as F
from itertools import permutations
lam=3+2*sqrt(2); B=5.829; a=5; alpha=.9
for ellscale,Dpower,deltapower in [(.7,.2,.1+.35*log(B)/log(lam)),(.6,.25,.1+.3*log(B)/log(lam))]:
 x=ellscale-2*Dpower/alpha
 phase=1-2*Dpower/alpha**2
 interaction=1-2*Dpower-ellscale*log(a)/log(lam)
 histogram=-Dpower-.5*ellscale*log(a)/log(lam)+deltapower
 assert x>0 and phase>0 and interaction<0 and histogram<0
 print('exchange scales',x,phase,interaction,histogram)
pilot=.25/alpha-.25-.3*log(5)/log(lam)+(.1+.3*log(B)/log(lam))
assert pilot<.18<.2
print('pilot mismatch exponent',pilot)
# 914 labeled matrix formula under all bijections of two three-element source cells
counts={}
for p in permutations(range(6)):
 C=tuple(sum(1 for j in range(3*i,3*i+3) if p[j]//3==k) for i in range(2) for k in range(2))
 counts[C]=counts.get(C,0)+1
for c,n in counts.items():
 assert n==factorial(3)**4//(factorial(c[0])*factorial(c[1])*factorial(c[2])*factorial(c[3]))
print('914 factorial',sum(counts.values()),'labeled matchings')
# 920 count and lower grid exponent
Kexp=.22
assert 4*Kexp<1 and .7-2*Kexp>0
assert -Kexp*log(a)/log(lam)-.35*log(a)/log(lam)+.1+.35*log(B)/log(lam)<-.065
print('920 protected-window grid exponent',-(Kexp+.35)*log(a)/log(lam)+.1+.35*log(B)/log(lam))
# 915 exact coefficient identity of Fejer sine at formal nonzero z:
# (1-z)^2 sum_{k=1}^{J-1}(1-k/J) z^k = z(1-z)−z(1-z^J)/J.
checks=0
for J in range(2,101):
 p={k:F(J-k,J) for k in range(1,J)}
 for k in range(J+3):
  actual=p.get(k,0)-2*p.get(k-1,0)+p.get(k-2,0)
  expected=(1 if k==1 else -1 if k==2 else 0)-(F(1,J) if k==1 else -F(1,J) if k==J+1 else 0)
  assert actual==expected
  checks+=1
print('915 Laurent identity independent coefficient checks',checks)
