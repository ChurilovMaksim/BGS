if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
import itertools
def mul(A,B,N): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
I=((1,0),(0,1));L=((3,-4),(-2,3))
def pw(k,N):
 A=I; B=L
 while k:
  if k&1:A=mul(A,B,N)
  B=mul(B,B,N);k//=2
 return A
def ker(k,N):
 A=pw(k,N); g=gcd(N,gcd(A[0][0]-1,A[0][1])); g=gcd(g,gcd(A[1][0],A[1][1]-1))
 return g*g
cnt=0
for p in [3,5,7,11,13,17,19,23,29,31,41,43]:
 b=next(k for k in range(1,p+2) if pw(k,p)==I)
 h=1
 while pw(b,p**(h+1))==I:h+=1
 for s in range(h+2,h+5):
  N=p**(2*s);T=b*p**(2*s-h);j=p**h//b+1;ds=b*p**(s-h)+1
  kp=j*T+ds;km=j*T-ds
  assert N<km<kp<2*N
  assert ker(kp,N)==ker(km,N)==1
  assert ker(kp-1,N)==N and ker(km-1,N)==1
  cnt+=1
print("671 exact modular predecessor towers",cnt)
# 672/673 independent complete integer sums at finite small tower sizes.
def W(x,a=F(1,4),b=F(3,2)):return max(F(0),1-abs(x-b)/a)
def d(m,N):
 if m%3:return 1
 q=abs(m)//3; v=1
 while q and q%7==0:q//=7;v+=1
 return min(N,7**v)
for N in [7,49,343,2401]:
 r=1 if N%4==3 else -1
 high=range(5*N//4,7*N//4+2); low=range(-N//4,N//4+2)
 H=sum((W(F(m,N))/N for m in high),F(0))
 Lw=sum((W(F(m,N),b=0)*abs(m)/N**2 for m in low),F(0))
 V=sum((16*W(F(m,N))**2/N for m in high),F(0))
 assert H==F(1,4)-F(1,4*N*N)
 assert Lw==F(1,48)-F(7,48*N*N)-F(r,8*N**3)
 assert V==F(8,3)-F(32,3*N*N)-F(8*r,N**3)
 if N>=343:
  hb=sum((W(F(m,N))*F(d(m,N)**2,N*N) for m in high),F(0))
  lb=sum((W(F(m,N),b=0)*F(d(m,N)**2,N*N) for m in low if m),F(0))
  vb=sum((16*W(F(m,N))**2*F(d(m,N)**2,N*N) for m in high),F(0))
  assert hb-lb>F(23393,86436) and vb<F(16,9)
assert F(49,100000)<F(7,300)**2
assert not F(49,1000)<F(7,300)**2
r=F(57,10000);assert 24*r+47*r*r<F(1,6)
print("672/673 complete finite CUE, shell and corrected telescope guards")
# 674 exact stationary discriminant for 6 exceptional terms.
for q,bad in [(1,11),(8,18),(6,4)]:
 assert (2*q*q+8*bad*10)%49==0
 for c in [25,32,39,46]:
  D=(2*q*q+8*c*10)%49
  assert D%7==0 and D not in {x*x%49 for x in range(49)}
assert 3 not in {x*x%7 for x in range(7)}
assert (29*F(24,343)-1)/28==F(353,9604)>F(1,28)
print("674 exact discriminants, dominant nonresidue, Fejer count")
# 675 exact quantitative inequalities, nonunit depth weights and variance.
assert sum((F(7)**(2-t) for t in range(2,12)),F(0))+F(7)**(-10)*F(7,6)==F(7,6)
variance=(2*F(".63")**2+F(".77")**2)/16
assert variance>F(".085") and F(9,196)*variance>F(1,260)>F(1,300)
# Algebraic coefficient proof rank lower: Cauchy exact examples; identity for four unit disk means.
for vals in itertools.product([0,F(1,2),F(1),F(-1,2)],repeat=4):
 bar=sum(vals)/4
 assert 1-bar**2==sum(1-x*x for x in vals)/4+sum((a-b)**2 for a,b in itertools.combinations(vals,2))/16
print("675 uniform coefficient constants, depth geometric series, 256 variance identities")
