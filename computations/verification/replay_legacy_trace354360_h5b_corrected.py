if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from mpmath import iv
from fractions import Fraction
import math
iv.dps=50
for p,delta,w in [(1409,'7.4115e-6',112),(3307,'3.4962e-4',231)]:
 a,b=1,0
 for _ in range(p):a,b=a+2*b,a+b
 def le(x):
  v=x-a
  return v<=0 or v*v<=2*b*b
 def W(t):return (p-1)**t*math.factorial(t)
 assert le(W(w)) and not le(W(w+1))
 ll=iv.log(iv.log(4*a*a+3)); R=iv.mpf('.000623397')
 M=2*(1+R)**p*iv.exp(-p*iv.mpf(delta))-1
 room=M-iv.sqrt(iv.exp(iv.euler)*ll+iv.mpf('.6483')/ll)-iv.exp(-iv.mpf('.28')*p)
 lhs=(2**w-2)*iv.exp(-iv.mpf('.058')*p)
 assert lhs.b < room.a
 threshold=iv.log((2**w-2)/room)/p
 print(p,w,room,lhs,threshold)
# geometric count and spectral bounds
f=Fraction
s=f(36,49)+4*f(18,49)*f(1,6)+2*f(18,7**4)*f(17,96)
assert s==f(18867,19208)
# sum over d>=3 d/7^d: x/(1-x)^2-x-2x^2
x=f(1,7); t=32*(x/(1-x)**2-x-2*x*x)-44*x**3/(1-x)
q=f(8,3)-f(36,49)-f(18,49)*(12*x+28*x*x+t)-f(51,19208)
assert q==f(58663,57624)
assert f(1,2560)-f(161,40*20000)>f(1,6000)
assert f(1,2560)-f(1,4000)==f(9,64000)
print('exact fractions',s,q,'transport exponents passed')
