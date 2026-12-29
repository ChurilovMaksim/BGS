#!/usr/bin/env python3
"""Exact independent finite TRACE1933–1936 controls over Q and Q(i), no native asymptotics."""
from fractions import Fraction as F
from itertools import product
import random,sys
rng=random.Random(19331936);count=0
def ck(ok,name):
 global count
 if not ok:raise ArithmeticError(name)
 count+=1
def r():return F(rng.randrange(-5,6),rng.randrange(1,8))
def z():return (r(),r())
Z=(F(0),F(0));O=(F(1),F(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cj(a):return a[0],-a[1]
def sq(a):return a[0]**2+a[1]**2
def cs(xs):
 a=Z
 for x in xs:a=add(a,x)
 return a
def ma(a,b):return [[add(x,y)for x,y in zip(s,t)]for s,t in zip(a,b)]
def mm(a,b):return [[cs(mul(a[i][k],b[k][j])for k in range(len(b))) for j in range(len(b[0]))]for i in range(len(a))]
def E(n):return [[O if i==j else Z for j in range(n)]for i in range(n)]
def cz(n):return [[Z]*n for _ in range(n)]
def prodm(xs,n):
 a=E(n)
 for x in xs:a=mm(a,x)
 return a
def sumM(xs,n):
 a=cz(n)
 for x in xs:a=ma(a,x)
 return a
def tr(a):return cs(a[i][i]for i in range(len(a)))
def cm(n,m):return [[z()for _ in range(m)]for _ in range(n)]
def kron(a,b):return [[mul(a[i][j],b[k][l])for j in range(len(a[0]))for l in range(len(b[0]))]for i in range(len(a))for k in range(len(b))]
def adj(a):return [[cj(a[j][i])for j in range(len(a))]for i in range(len(a[0]))]
def conj(a):return [[cj(x)for x in row]for row in a]
def qm(a,b):return [[sum(a[i][k]*b[k][j]for k in range(len(b)))for j in range(len(b[0]))]for i in range(len(a))]
def qs(a,b):return [[x-y for x,y in zip(s,t)]for s,t in zip(a,b)]
def qa(a,b):return [[x+y for x,y in zip(s,t)]for s,t in zip(a,b)]
def qe(n):return [[F(int(i==j))for j in range(n)]for i in range(n)]
def qp(a,n):
 x=qe(len(a))
 for k in range(n):x=qm(x,a)
 return x
def rank(a):
 a=[x.copy()for x in a];n=len(a);m=len(a[0]);ridx=0
 for j in range(m):
  piv=next((i for i in range(ridx,n)if a[i][j]),None)
  if piv is None:continue
  a[ridx],a[piv]=a[piv],a[ridx]
  s=a[ridx][j];a[ridx]=[x/s for x in a[ridx]]
  for i in range(ridx+1,n):
   s=a[i][j];a[i]=[x-s*y for x,y in zip(a[i],a[ridx])]
  ridx+=1
  if ridx==n:break
 return ridx
def run():
 # Character phases exact C4 and Q(zeta_3) separately.
 for N in range(1,65):
  for h in range(4):
   if N*h%4==0:
    s=cs([(O,(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))[(h*k)%4]for k in range(N)])
    ck(s==((F(N),F(0))if h==0 else Z),'exact C4 character cancellation')
  for h in range(3):
   if N*h%3==0:
    s=cs([(O,(F(0),F(1)),(F(-1),F(-1)))[(h*k)%3]for k in range(N)])
    ck(s==((F(N),F(0))if h==0 else Z),'Q(zeta3) character cancellation')
 for _ in range(80):
  n=rng.randrange(1,4);m=rng.randrange(1,4)
  A=cm(n,n);B=cm(m,m)
  ck(tr(kron(A,conj(B)))==mul(tr(A),cj(tr(B))),'actual mixed trace')
  ck(tr(kron(A,A))==mul(tr(A),tr(A)),'signed square trace')
  ck(tr(kron(A,conj(A)))==(sq(tr(A)),F(0)),'positive square trace')
  # Noncommuting independently summed choices, not a scalar binomial.
  ls=[[cm(2,2)for _ in range(rng.randrange(1,4))]for _ in range(rng.randrange(0,5))]
  ck(sumM([prodm(xs,2)for xs in product(*ls)],2)==prodm([sumM(x,2)for x in ls],2),'exact date choice sum')
  # Rectangular physical fold, with boundary and chronological factors separate.
  J=cm(n,m);Jstar=cm(m,n);T=cm(m,m);V=cm(n,n)
  ck(tr(mm(mm(mm(V,J),T),Jstar))==tr(mm(mm(mm(T,Jstar),V),J)),'rectangular fold trace')
  K,F0,Q=cm(n,n),cm(n,n),cm(n,n)
  ck(tr(mm(mm(K,Q),F0))==tr(mm(mm(F0,K),Q)),'cyclic boundary mark')
  # Exact raw array positive vs signed square including zero record.
  zs=[z()for _ in range(5)];zs=zs+[cj(a)for a in zs]
  M=sum(sq(a)for a in zs);S=cs(mul(a,a)for a in zs)
  ck(sum(a[0]*a[1]for a in zs)==0,'conjugate reversal')
  ck(S[1]==0,'real signed square mass')
  ck(sum(a[0]**2 for a in zs)==(M+S[0])/2 and sum(a[1]**2 for a in zs)==(M-S[0])/2,'real imag mass')
  i=rng.randrange(len(zs));ck(cs(mul(a,a)for j,a in enumerate(zs)if j!=i)==sub(S,mul(zs[i],zs[i])),'full record removal')
  # Signed finite pushforward and convolution (exact l1 for rational real coefficients).
  a=[r()for _ in range(8)];b=[r()for _ in range(7)];p=[rng.randrange(5)for _ in a]
  out=[sum(x for i,x in enumerate(a)if p[i]==k)for k in range(5)]
  ck(sum(map(abs,out))<=sum(map(abs,a)),'signed pushforward')
  h=[[rng.randrange(9)for _ in b]for _ in a]
  c=[sum(x*y for i,x in enumerate(a)for j,y in enumerate(b) if h[i][j]==k)for k in range(9)]
  ck(sum(map(abs,c))<=sum(map(abs,a))*sum(map(abs,b)),'signed convolution')
  t=abs(r()) or F(1);x,y=r(),r();ck(abs(x/t-y)==abs(x-t*y)/t,'normalized absolute error')
 for _ in range(180):
  n=rng.randrange(1,5);A=[[r()for _ in range(n)]for _ in range(n)];B=[[r()for _ in range(n)]for _ in range(n)]
  D=qs(A,B)
  ck(rank(qa(A,B))<=rank(A)+rank(B),'actual rank subadditivity')
  for k in range(6):
   L=qs(qp(A,k+1),qp(B,k+1))
   R=qa(qm(qs(qp(A,k),qp(B,k)),A),qm(qp(B,k),D))
   ck(L==R,'noncommuting power recurrence')
   ck(rank(qs(qp(A,k),qp(B,k)))<=k*rank(D),'actual rank telescoping')
 # Rational complex unitary powers, including negative seam differences.
 U=[[(F(3,5),F(0)),(F(0),F(4,5))],[(F(4,5),F(0)),(F(0),F(-3,5))]]
 ck(mm(U,adj(U))==E(2),'unitary seam fixture')
 def up(k):return prodm([U if k>=0 else adj(U)]*abs(k),2)
 for a in range(-7,8):
  for b in range(-7,8):ck(tr(mm(up(a),adj(up(b))))==tr(up(a-b)),'oriented seam difference')
def negative(n):
 if n=='wrong-sign':
  a=(F(0),F(1));ck(mul(a,a)==mul(a,cj(a)),'complex square is not positive square')
 elif n=='wrong-chronology':
  A=[[Z,O],[Z,Z]];B=[[Z,Z],[O,Z]]
  ck(mm(A,B)==mm(B,A),'false commuting factors')
 elif n=='unsafe-cancellation':
  ck(abs(F(5))+abs(F(-5))==abs(F(0)),'signed microscopic mass is not abs calendar mass')
 elif n=='rank-no-growth':
  A=[[F(0),F(1)],[F(1),F(0)]]; B=[[F(-1),F(1)],[F(1),F(0)]]
  ck(rank(qs(qp(A,2),qp(B,2)))<=rank(qs(A,B)),'rank can grow under powering')
 else:raise RuntimeError(n)
if __name__=='__main__':
 if len(sys.argv)>1:negative(sys.argv[1]);raise RuntimeError('negative not rejected')
 run()
 for n in ('wrong-sign','wrong-chronology','unsafe-cancellation','rank-no-growth'):
  try:negative(n)
  except ArithmeticError:count+=1
  else:raise RuntimeError(n+' not rejected')
 print('PASS',count,'exact independent Q(i)/rational finite controls, including four negatives; no native asymptotic.')
