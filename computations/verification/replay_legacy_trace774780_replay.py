if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial
from itertools import product
# 774 exact squared-tent timing moment and exponent balance
def M(n):
 return 32*sum(F((-1)**k*comb(n,k))*F(3,2)**(n-k)*(F(1,4)**(k+1)/(k+1)-8*F(1,4)**(k+2)/(k+2)+16*F(1,4)**(k+3)/(k+3)) for k in range(n+1) if k%2==0)
from math import comb
assert M(4)==F(46117,3360)
assert 2*M(4)/2500==F(46117,4200000)
g=F(8,17);assert 2*g==4-F(13,2)*g==F(16,17) and 3-4*g==F(19,17)
print("774 exact timing and exponent balance")
# 775 independent rational cosine integral 50 terms and uniform certificate.
def H(n):return sum((F(1,j) for j in range(1,n+1)),F(0))
def approx(L):return 4*sum(((-1)**(n+1)*H(2*n)*25**(2*n-2)*(1-L**(2*n))/(2*n*factorial(2*n)) for n in range(1,51)),F(0))
values=[approx(F(100+i,600)) for i in range(21)]
assert max(values)==values[-1]<-F(284465,10**8)
tail=F(4*25**100,factorial(102))/(1-F(625,103*104))
assert tail<F(3,10**22)
assert max(values)+tail+F(3,5*1200)<-F(23,10000)
print("775 exact independent 21-node fixed-radius certificate")
# 776 normalized jet coefficient sum, fixed exponent.
horiz={1:F(".11"),2:F(".005"),5:F(".0025"),6:F(".055"),8:F(".055"),9:F(".0025")}
vert={0:F(".01"),1:F(".01"),6:F(".005"),7:F(".01"),8:F(".005")}
S=sum(v*F(q,7)**(3 if q<=7 else 4) for q,v in horiz.items())+sum(v*F(q+1,7)**(3 if q+1<=7 else 4) for q,v in vert.items())
assert S==F(165792,960400)<F(".174")
assert 4+F(13,2)*(F(1,100)-F(1,2))==F(163,200)
print("776 exact first-jet remainder and wall exponent")
# 777 last-date slide invariance and shell set cases on rational grids.
cnt=0
for lam in (5,6):
 for u,v,s,t in product(range(-3,4),repeat=4):
  if not 0<v<u:continue
  p=(u-v)*s+v*t
  assert (lam*u-lam*v)*F(s,lam)+lam*v*F(t,lam)==p
  cnt+=1
print("777 exact flat phase invariance",cnt)
# 778 Fejer normalized second moment
for K in range(1,100):
 c={l:F(K-abs(l),K*K) for l in range(1-K,K)}
 assert sum(c.values())==1 and sum(l*l*x for l,x in c.items())==F(K*K-1,6)
print("778 exact Fejer moments 99 widths")
# 779 Laurent constant of centered cubic via exact coefficient polynomial.
def add(A,B):
 C=A.copy()
 for k,v in B.items():C[k]=C.get(k,F(0))+v
 return C
def mul(A,B):
 C={}
 for k,v in A.items():
  for j,w in B.items():C[k+j]=C.get(k+j,F(0))+v*w
 return C
def sc(A,c):return {k:v*c for k,v in A.items()}
c7={-7:F(1,2),7:F(1,2)}
r=mul(add({0:F(1)},sc(c7,-1)),{0:F(1),-1:F(1,2),1:F(1,2)})
ve=add(add(c7,{0:-F(1,10)}),sc(r,F(1,10)))
se=mul(r,{-1:F(1,200),1:-F(1,200)})
assert mul(mul(ve,ve),ve)[0]==-F(27,2000)
assert add(mul(mul(ve,ve),ve),sc(mul(ve,mul(se,se)),-3))[0]==-F(273,20000)
assert F(273,20000)>F(33,12500)
print("779 independent rational Laurent cubic")
# 780 exact stable-run telescope for flat density and affine reciprocal branch.
cnt=0
for up,um,k in product(range(-4,5),range(-4,5),(2,3,5)):
 for vp in range(-4,5):
  assert F(up-um)+F(k*um-vp,k)==F(up)-F(vp,k)
  cnt+=1
print("780 exact reciprocal branch row contraction",cnt)
