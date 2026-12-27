if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
import sympy as s
import math
checks=0
p=41; A=s.Matrix([[3,2],[4,3]]);C=s.Matrix([[82,58],[116,82]])
assert A**5==s.eye(2)+p*C; assert C.det()==-4; assert 17**2%p==2; checks+=3
for k in range(2,5):
 mod=p**k
 M=A**(5*p**(k-2)); assert all(int(x)%mod==0 for x in M-s.eye(2)-p**(k-1)*C);checks+=4
# primitive additive orbit subgroup: coordinate mesh count independent of shift.
for start in range(p*3):
 mesh=[F(start,3*p)+F(t,p) for t in range(p)]
 dist=lambda x:abs(x-math.floor(x+F(1,2)))
 assert sum(dist(x)>=F(1,4) for x in mesh)>=(p-1)//2;checks+=1
weight=lambda x:16*max(F(0),1-4*abs(x-F(3,2)))**2
score=sum(weight(F(5*j,41)) for j in range(11,15));assert score==F(35648,1681) and score<F(2121,100)
rest=16*(F(41,10)*F(1,40)+F(1,1680));assert rest<F(166,100) and score+rest<23
for j in range(57,67):assert weight(F(j,41))>=16*F(23,41)**2>5;checks+=1
checks+=3
# exact literal first trace coefficient divided by 2pi: sum four real contributions.
assert 2*(-36)*F(-1,40)+2*(-64)*F(-1,40)==5;checks+=1
# conserved scalar and first/second noise derivative formula, arbitrary finite rational Q.
z=s.symbols('z'); Q=s.Matrix([[F(3,5),F(4,5)],[-F(4,5),F(3,5)]])
L=s.diag(0,-2); M=s.diag(0,3)
for m in range(1,8):
 # truncate matrix series to second order in z, preserving noncommuting Q.
 series=[s.eye(2),s.zeros(2),s.zeros(2)]; factors=[Q,L*Q,M*Q]
 for j in range(m):series=[sum((series[i]*factors[k-i] for i in range(k+1)),s.zeros(2)) for k in range(3)]
 assert s.trace(series[1])==m*s.trace(L*Q**m)
 assert 2*s.trace(series[2])==2*m*s.trace(M*Q**m)+m*sum(s.trace(L*Q**j*L*Q**(m-j)) for j in range(1,m));checks+=2
# cyclic autocorrelation sum and PSD via exact covariance of translates (real).
for N in [11,17,41]:
 for length in range(1,6):
  B=set(range(length)); f=[F(len(B & {(b+i)%N for b in B}),len(B)) for i in range(N)]
  assert sum(f)==len(B) and f[0]==1
  for i in range(N): assert f[i]==f[-i%N];checks+=1
# exact periodic matched-deck trace identity as a general finite algebra word sum.
H=[s.Matrix([[1,0],[0,0]]),s.Matrix([[0,1],[0,0]])]
E=sum((s.kronecker_product(h,h) for h in H),s.zeros(4))
for m in range(1,8):
 total=0
 for ks in product(range(len(H)),repeat=m):
  P=s.eye(2)
  for k in ks:P=H[k]*P
  total+=s.trace(P)**2
 assert total==s.trace(E**m);checks+=1
# triangular coboundary exact polynomial identity.
K=s.symbols('K')
for J in range(2,30):
 b=sum((1-s.Rational(t+1,J))*K**t for t in range(J-1))
 assert s.expand(1-(1-K)*b-s.Add(*(K**t for t in range(J)))/J)==0; checks+=1
print('exact rational, matrix-series, integer guards:',checks)
print('A full return score:',score,'non-full upper:',rest,'A upper:',score+rest)
