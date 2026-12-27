if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
def series(z):
 return Q(56,9)/(1-7*z)-Q(32,7)/(1-z/7)+(-80/(1-z/49)-360/(1+z/49))/441
assert (Q(48,49)**2*(Q(343,48)*series(Q(1,49))-Q(14,3)*series(Q(1,343))))==Q(80600387828744,10071566693925)
assert (1-Q(1,7**4))*series(Q(1,7**4))/2==Q(48755638960,145385420427)
assert 16*(1-4*(Q(12,7)-Q(3,2)))**2*Q(12,7)==Q(192,343)
assert (1-Q(1,49))*(Q(56,9)/(1-Q(1,7))-Q(32,7)/(1-Q(1,343))+(-440+Q(280,7**4))/(441*(1-Q(1,7**8))))==Q(187432,114095)
assert Q(42,10)-(Q(4,10)*8+Q(4,100)*9+Q(4,100)*8)==Q(32,100)
assert Q(392,10)-(Q(4,10)*8**2+Q(4,100)*9**2+Q(4,100)*8**2)==Q(78,10)
print('6 exact rational closed form identities PASS')
