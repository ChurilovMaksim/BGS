if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from collections import Counter
from math import gcd
# 991 conic energy exact independent small prime powers.
for p,n in [(3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(41,1)]:
 N=p**n
 z=[(a,pow(a,-1,N)) for a in range(N) if gcd(a,N)==1]
 H=Counter(((a+c)%N,(b+d)%N) for a,b in z for c,d in z)
 E=sum(x*x for x in H.values())
 assert E==3*(p-1)*(n*(p-1)-1)*p**(2*n-2)
print('991 exact conic energy dimensions:',7)
assert F(2,5)*F(35,40)-F(5,3)/40==F(37,120)
# 994 scalar/dual deficit rational guards.
f=F(280,1681)
d=F(102,10000)**2/(2*f)
assert d>F(3123,10**7)
assert F(502059,10**7)-F(5204,10**6)-F(508,10**5)-F(29712,10**6)>F(102,10000)
assert 2*F(3123,10**8)>F(79,10000)**2
print('994 exact deficit',d)
# 995 bare projected central rational.
w={s:s*(9-abs(s)) for s in range(-8,9)}
c={a:sum(w[s]*w.get(s-a,0) for s in w) for a in range(-16,17)}
assert c[0]==3936 and sum(c.values())==0
assert [sum(v for k,v in c.items() if k%5==j) for j in range(5)]==[80,20,-60,-60,20]
N=1681;T=205;q=841
def J(s):
 if not s%T:return 5512040
 return 137680 if s%5==0 else 3280
M=[sum(F(v*J(a+j*q),57600) for a,v in c.items()) for j in range(3)]
assert 2*M[1]-M[0]-M[2]==F(-5508019,15)
print('995 exact bare central contrast',2*M[1]-M[0]-M[2])
# 996 anisotropic effective bound
c=F(1,10000); tau=F(1,10**80)
cap=700*tau*8/c*(1+2/(5*c))**2
assert cap<F(9,10**66)
q0=1-F(1,80000)
tail=F(20000000)*5*10**6*tau+F(80000,2**250)
assert tail<F(1,10**65)
print('996 explicit Schur and summability guards',float(cap),float(tail))
