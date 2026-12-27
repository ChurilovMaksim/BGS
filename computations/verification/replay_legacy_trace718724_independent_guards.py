if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial
# exact unit count identity including repeated zero gaps, quarter-grid samples
n=0
for N in range(2,7):
 M=4*N
 for xs in combinations_with_replacement(range(M),N):
  if xs[0]!=0:continue
  X=[sum((x-u)%M<4 for x in xs) for u in range(M)]
  gaps=[xs[i+1]-xs[i] for i in range(N-1)]+[xs[0]+M-xs[-1]]
  P=sum(max(0,x-1) for x in X)
  assert P==sum(x==0 for x in X)==sum(max(0,g-4) for g in gaps)==sum(max(0,4-g) for g in gaps)
  assert sum((x-1)**2 for x in X)==2*P+sum(max(0,x-1)*max(0,x-2) for x in X)
  n+=1
print('exact unit-count identities',n)
# strict rational bounds in shallow-shell and literal finite calibration
assert F(10,4096-10)<F(1,400)
assert 2+200*F(400,399)**2<204
assert 180*(F(1,200)+F(204,21000))==F(927,350)<F(8,3)
x=F(6,7);L=sum(x**j/factorial(j) for j in range(7))
upper=L+x**7/factorial(7)/(1-x/8)
assert F(40,17)<L<upper<F(50,21)
A=F(4,7)-F(95,2*10**6)
assert F(21,50)*A*A>F(137,1000)
for h,b in [(2,F(254,1000)),(8,F(556,1000)),(64,F(57138,100000))]:
 assert A>b+(1-b)*F(17,40)**(h//2)
assert 108*A*A>1
print('shallow shell and literal finite rational guards PASS')
# polynomial O3 exact on q-clock factors including odd extra atom: symbolic rational surrogate (nonunit coefficients allowed algebraic identity)
def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
for q in range(1,51):
 for omega in (-1,F(1,2),F(3,2)):
  Q=mul([1]+[0]*(q-1)+[-1],[1]+[0]*(q-1)+[-omega])
  N=2*q
  D=[F(N-j,N)*v for j,v in enumerate(Q)]
  assert D==[1]+[0]*(q-1)+[-F(1+omega,2)]+[0]*q
  xi=F(4,5);N+=1
  Q=mul(Q,[1,-xi]);D=[F(N-j,N)*v for j,v in enumerate(Q)]
  if q>=2:assert D[:q+1]==[1,-F(N-1,N)*xi]+[0]*(q-2)+[-F(N-q,N)*(1+omega)]
print('critical compression polynomial identities 150 even, 147 odd')
