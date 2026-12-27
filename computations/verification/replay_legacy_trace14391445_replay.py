if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import isqrt
import sympy as S
# Exact canonical comparator weight and radicals, independent rational interval checks
w=lambda t:16*max(F(0),1-4*abs(t-F(3,2)))**2
assert sum(w(F(l,41)) for l in range(52,72))==F(183360,1681)
assert w(F(55,41))==F(3600,1681)
assert F(184116,2825761)<F(66,1000)
def root_bracket(x,bits=10**12):
    lo=F(isqrt((x.numerator*bits*bits)//x.denominator),bits)
    return lo,lo+F(1,bits)
sq2=root_bracket(F(2));sq6=root_bracket(F(6))
c2=( (sq2[0]+sq6[0])/4,(sq2[1]+sq6[1])/4)
c1=(root_bracket((1+c2[0])/2)[0],root_bracket((1+c2[1])/2)[1])
ic2=(1/sq2[1],1/sq2[0])
c3=(root_bracket((1+ic2[0])/2)[0],root_bracket((1+ic2[1])/2)[1])
s3=(root_bracket((1-ic2[1])/2)[0],root_bracket((1-ic2[0])/2)[1])
for lo,hi,a,b in [(*c1,F(99144,100000),F(99145,100000)),(*c2,F(96592,100000),F(96594,100000)),(*c3,F(92387,100000),F(92389,100000)),(*s3,F(38268,100000),F(38269,100000))]:
    assert a<lo<=hi<b
for u,v,j in [(c1,c3,1),(c2,ic2,2),(c3,s3,3)]:
    lo=F(1,41)+F(10,41)*(3*u[0]+v[0]);hi=F(1,41)+F(10,41)*(3*u[1]+v[1])
    aa,bb={1:(F(9751,10000),F(9753,10000)),2:(F(9035,10000),F(9038,10000)),3:(F(7936,10000),F(7939,10000))}[j]
    assert aa<lo<=hi<bb
print('Pell comparison rational certificates PASS')
# Finite exact noncommuting positive damping determinant ratio and derivative
Q=S.Matrix([[F(3,5),-F(4,5)],[F(4,5),F(3,5)]]);I2=S.eye(2)
z=S.symbols('z')
for B in [S.diag(1,0),S.diag(F(1,4),F(9,16)),S.Matrix([[F(1,2),F(1,2)],[F(1,2),F(1,2)]])]:
    T=I2+B* (I2-z*Q).inv()-B
    assert S.cancel(T.det()-(I2-z*(I2-B)*Q).det()/(I2-z*Q).det())==0
    D= -z*(T.det().diff(z))/T.det()
    lhs= z*S.trace((I2-B)*Q*(I2-z*(I2-B)*Q).inv()-Q*(I2-z*Q).inv())
    assert S.cancel(lhs-D)==0
print('rank determinant and derivative exact PASS')
# Weighted Hall property for symmetric forbidden relation with row/col masses <1/2.
count=0
for n in [2,3]:
  laws=[v for v in product(range(5),repeat=n) if sum(v)==4]
  for p,q in product(laws,laws):
    for bits in range(1<<(n*n)):
      bad=lambda i,j:(bits>>(n*i+j))&1
      if any(sum(q[j]*bad(i,j) for j in range(n))>=2 for i in range(n)):continue
      if any(sum(p[i]*bad(i,j) for i in range(n))>=2 for j in range(n)):continue
      for mask in range(1<<n):
        rows=[i for i in range(n) if mask>>i&1]
        neigh=[j for j in range(n) if any(not bad(i,j) for i in rows)]
        assert sum(q[j] for j in neigh)>=sum(p[i] for i in rows)
      count+=1
print('weighted Hall exact instances',count)
# Cyclic comparison eigenangle exponents r+k*M generate full uniform list
count=0
for M,L in product(range(1,12),range(2,10)):
    N=M*L
    assert sorted(r+k*M for r in range(M) for k in range(L))==list(range(N))
    for s in range(2*L):
        assert sum((k+s)%L==k for k in range(L))==L*(s%L==0)
        count+=1
print('cyclic-block eigenphase and return guards',count)
# Bessel positivity coefficient normalized filter
for C in [1,2,3]:
 for R in [4,6,10]:
  for x in range(-20,21):
    f=max(F(0),1-F(abs(x),R))
    assert f*f<=f
    if abs(x)<=C:assert f>=1-F(C,R)
print('triangular rectangular contraction guards',3*3*41)
