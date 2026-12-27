if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, combinations, permutations
from collections import Counter, defaultdict
from math import factorial, comb
import sympy as S
# exact rational compressed Abel identities for a real orthogonal Q with nontrivial D
Q=S.Matrix([[F(3,5),F(-4,5),0],[F(4,5),F(3,5),0],[0,0,1]])
D=S.diag(1,0,0); I=S.eye(3); E=I-D
Q=Q[:2,:2]; D=D[:2,:2]; I=I[:2,:2]; E=I-D
a=S.Matrix([1,0]); count=0
for w in [F(0),F(1,8),F(1,2),F(9,10),F(99,100)]:
 for z in [-1,1,S.I,-S.I]:
    f=(D+w*E)*Q; r=(I-w*z*Q).inv(); h=(I-z*f).inv()*a
    H=2*S.re((a.H*h)[0])-1
    loss=(1-w*w)*(E*Q*h).norm()**2
    assert S.simplify(H-loss)==0 and H>0
    K=(1-w)*z*(D*Q*r*D)[0,0]
    G=((I-z*f).inv())[0,0]
    assert S.simplify((1-w)*G+w-1/(1-K))==0
    C=1+w/(1-w)*(K+S.conjugate(K))
    assert S.simplify(C-(1-w*w)*(r.H*r)[0,0])==0
    count+=1
print('exact Abel, loss, readout',count)
# Hamming occupancy endpoints, with arbitrary cyclic-invariant signed weights
count=0; rows=0
for N,m in [(2,2),(2,4),(3,3),(3,4),(3,5)]:
 classes=defaultdict(list)
 for w in product(range(N),repeat=m): classes[tuple(w.count(j) for j in range(N))].append(w)
 for C,words in classes.items():
    W={w:sum((w[i]+1)*(w[(i+1)%m]+2)*(w[(i+2)%m]+3) for i in range(m))%7-3 for w in words}
    A=sum(W.values()); p=[0]*(m+1); hist=Counter()
    for x in words:
      local=Counter()
      for y in words:
        matches=sum(i==j for i,j in zip(x,y)); p[matches]+=W[x]*W[y];local[matches]+=1
      assert sum(local.values())==len(words)
      if hist: assert hist==local
      else:hist=local
      rows+=1
    g1=sum(k*v for k,v in enumerate(p));g2=sum(k*(k-1)*v for k,v in enumerate(p))
    f1=sum((m-k)*v for k,v in enumerate(p))
    assert g1==F(sum(c*c for c in C),m)*A*A
    assert f1==(m-F(sum(c*c for c in C),m))*A*A
    lag=defaultdict(int)
    for w in words:
      for h in range(1,m): lag[h,w[0],w[h]]+=W[w]
    pred=F(A*A,m*(m-1))*sum(C[a]**2*(C[b]-(a==b))**2 for a in range(N) for b in range(N))
    pred+=m*sum((lag[h,a,b]-F(C[a]*(C[b]-(a==b))*A,m*(m-1)))**2 for h in range(1,m) for a in range(N) for b in range(N))
    assert pred==g2
    for j in range(m+1):
        fact=sum(comb(k,j)*v for k,v in enumerate(p))
        avg=F(sum(comb(k,j)*v for k,v in hist.items()),len(words))
        assert fact-A*A*avg>=0
        aug=sum(comb(k,j)*factorial(j)*v for k,v in hist.items())
        assert F(aug,len(words))<=F(sum(c*c for c in C)**j, factorial(m)//factorial(m-j))
    for w in [F(1,3),F(1),F(3,2)]:
        f=sum(w**(m-k)*v for k,v in enumerate(p))
        g=A*A*F(sum(w**(m-k)*v for k,v in hist.items()),len(words))
        if w<=1:assert f>=g
    count+=1
print('occupation endpoint exact classes and row histograms',count,rows)
assert 2-2*F(3,2)**2<0
# spectral coefficients and exact support inclusion ratios
count=0
for N in range(2,9):
 for m in range(1,8):
  for A in [F(0),F(N-1,2),F(N-1)]:
   coeff=[F(comb(m,j),N**m)*((N-1)**j+A*(-1)**j) for j in range(m+1)]
   assert min(coeff)>=0 and sum(coeff)==1
   for w in [F(0),F(1,3),F(1)]:
    assert sum(coeff[j]*(1+(N-1)*w)**(m-j)*(1-w)**j for j in range(m+1))==1+A*w**m
    count+=1
 for r in range(1,N+1):
  for k in range(N+1):
   s=set(range(r)); actual=F(sum(s.issubset(t) for t in combinations(range(N),k)),comb(N,k))
   assert actual==(F(comb(N-r,k-r),comb(N,k)) if k>=r else 0)
   assert actual<=F(k,N)**r
   count+=1
print('spectral and support-inclusion guards',count)
# exact Poisson arc domination ratio for cos θ rational
count=0
for i in range(1,10):
 for j in range(i,11):
  e=F(i,20);e0=F(j,20)
  for c in [F(k,10) for k in range(-10,11)]:
   P=lambda d:d*(2-d)/(d*d+2*(1-d)*(1-c))
   assert P(e)>=F(1,2)*e/e0*P(e0)
   count+=1
print('positive all-width Poisson ratio',count)
