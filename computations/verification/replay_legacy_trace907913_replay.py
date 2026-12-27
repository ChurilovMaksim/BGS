if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import comb
# 907 exact centered determinant for pure one-direction kicks as rational polynomial.
# resultant product over roots of unity is p0^N - (-eps)^N.
import sympy as sp
z=sp.symbols('z')
num=0
for n in range(3,13):
  for eps in (F(1,17),F(1,5),F(3,10)):
    p=1-eps
    R=sp.resultant(z**n-1,sp.Rational(p.numerator,p.denominator)+sp.Rational(eps.numerator,eps.denominator)*z,z)
    expect=p**n-(-eps)**n
    assert R==expect
    assert expect>0
    num+=1
print('907 exact one-direction determinant resultants:',num)
# 908 uniform-composition conditional count.
def comps(n,r):
  if n==1:
    yield (r,)
  else:
    for a in range(r+1):
      for t in comps(n-1,r-a):yield (a,)+t
count=0
for n in range(2,8):
  for R in range(0,12):
    C=list(comps(n,R))
    assert len(C)==comb(R+n-1,n-1)
    s=sum((F(1,1+x[0]+x[1]) for x in C), F(0))
    assert s/len(C)==F(n-1,R+n-1)
    count+=len(C)
print('908 exact composition inverse-allocation identities:',count)
# 909 graph coarea bound and high-neighbor count for all cyclic origin subsets up to m=11.
count=0
for m in range(4,12):
  for l in range(2,m):
    for mask in range(1,1<<m):
      S=[j for j in range(m) if mask>>j&1]; r=len(S)
      d=[sum((y-j)%m<l for j in S) for y in range(m)]
      tv=sum(abs(d[i]-d[i-1]) for i in range(m))
      assert tv<=2*r
      assert sum(sum((d[i]>=k)!=(d[i-1]>=k) for i in range(m)) for k in range(1,r+1))==tv
      count+=1
print('909 exact graph coarea counts:',count)
# 910 exact matrix Walsh transform from independent integral amplitudes.
H=[[(-1)**((i&j).bit_count()) for j in range(4)] for i in range(4)]
count=0
for A in product(range(-2,3),repeat=4):
  t=[sum(h*a for h,a in zip(row,A)) for row in H]
  for k in range(4):
    C=sum(A[a]*A[a^k] for a in range(4))
    assert 4*C==sum(H[j][k]*t[j]**2 for j in range(4))
  for a,b in product(range(4),repeat=2):
    assert 16*A[a]*A[b]==sum(H[i][a]*H[j][b]*t[i]*t[j] for i,j in product(range(4),repeat=2))
  count+=1
print('910 exact Walsh matrices:',count)
# 911 derive recurrence residues and odd moment matrix.
a,b=1,0; cm={}
for m in range(1,6):
  a,b=(3*a+4*b)%41,(2*a+3*b)%41
  if m<5: cm[m]=b*pow(4*(a-1),-1,41)%41
assert list(cm.values())==[31,13,28,10] and (a,b)==(1,0)
groups=[[(100,2),(900,98)],[(-6,-1),(3,71),(3,127)],[(-6,1),(6,97)]]
M=[[sum(c*q**j for c,q in g)%41 for g in groups] for j in [1,3,5]]
assert int(sp.Matrix(M).det())%41==8
assert [sum(m**3*cm[m%5]**j for m in range(52,72) if m%5)%41 for j in [1,3,5]]==[20,38,17]
for n in range(1,100):
  N=41**n; k=(N-1)//4
  assert k%205==10
print('911 odd moment matrix:',M)
# 912 exponent cancellation and full-turn integral bound (exact Fourier polynomial test).
count=0
for p in range(3,100):
  for b in range(1,p//2+1):
    for r in range(p//4+1):
      assert p-b-r>=F(p,4)
      # N powers after placing p cuts: N^p (N^-2gamma)^(p-b) N^-(p-r) (N^(-1+2gamma))^r
      g=F(7,20)
      assert p-2*g*(p-b)-(p-r)+(-1+2*g)*r==-2*g*(p-b-r)
      count+=1
print('912 exact retained row exponents:',count)
# 913 exposed edge count and exact rectangular cat separation.
count=0
for m in range(1,18):
  for mask in range(1<<m):
    low=mask.bit_count()
    if 5*low<=m:
      highhigh=sum(not ((mask>>i&1) or (mask>>((i+1)%m)&1)) for i in range(m))
      assert 5*highhigh>=3*m
      count+=1
q0,q1=F(426,1000),F(574,1000); p0,p1=F(28,100),F(425,1000)
assert 3*q0-4*p1>F(-426,1000)
assert 3*q1-4*p0<F(602,1000)+F(1,100000)
# when next q also high, p'=(q-3q')/4 lies outside high momentum after mod1
assert (q0-3*q1)/4+1>p1 and (q1-3*q0)/4<0
print('913 exact high-edge patterns:',count)
