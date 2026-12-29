"""Independent finite controls for graph trace splitting and cardinal inverse cost."""
from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter
import random
def need(x):
 if not x:raise ValueError('finite algebra control failed')
cnt=Counter();rng=random.Random(20852086)
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
H=[[F(1,2)*x for x in row] for row in [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]]
B=[[x*x for x in row] for row in H]
for _ in range(240):
 m=rng.randrange(2,6);pi=[tuple(rng.sample(range(4),4)) for t in range(m)]
 S=[{i for i in range(4) if p[i]!=i} for p in pi]
 if any(len(s)==4 for s in S):continue
 e=[[[F(int(i not in s and j not in s),4-len(s)) for j in range(4)] for i in range(4)] for s in S]
 J=[[[F(i==j)-P[i][j] for j in range(4)] for i in range(4)] for P in e]
 T=[[[H[i][j]*H[pi[(t+1)%m][i]][pi[t][j]] for j in range(4)] for i in range(4)] for t in range(m)]
 direct=eye(4)
 for M in T:direct=mm(M,direct)
 total=F(0)
 for pattern in product(range(2),repeat=m):
  A=eye(4)
  for t in range(m):A=mm(T[t],mm((e[t],J[t])[pattern[t]],A))
  total+=tr(A)
 need(total==tr(direct));cnt['trace_split']+=1
 for t in range(m):
  p=F(len(S[t]),4);q=F(len(S[(t+1)%m]),4)
  w=sum(B[i][j] for i in S[(t+1)%m] for j in S[t])/4
  actual=sum(T[t][i][j] for i in range(4) if i not in S[(t+1)%m] for j in range(4) if j not in S[t])/4
  need(actual==1-p-q+w);cnt['slow']+=1
# Exact full cardinal coefficients in distinct rational unit-circle nodes.
import sympy as sp
z=sp.Symbol('z')
def node(t):return (1-t*t)/(1+t*t)+sp.I*2*t/(1+t*t)
for n in range(3,7):
 for q in range(1,7):
  roots=[node(sp.Rational(i-q,7)) for i in range(n)]
  P=sp.Poly(sp.prod(z-a for a in roots),z)
  raw=[]
  for j,a in enumerate(roots):
   D=sp.prod(a-b for i,b in enumerate(roots) if i!=j)
   raw.append(sp.simplify(1/(D*sp.conjugate(D))))
  Z=sum(raw)
  norms=[]
  for j,a in enumerate(roots):
   L=sp.Poly(sp.prod(z-b for i,b in enumerate(roots) if i!=j),z)
   norms.append(sp.simplify(sum(c*sp.conjugate(c) for c in L.all_coeffs())))
  rhs=sp.simplify(2*sum((sp.Rational(k)-sp.Rational(n,2))**2*c*sp.conjugate(c) for k,c in enumerate(reversed(P.all_coeffs()))))
  need(sp.simplify(sum(norms)-rhs)==0)
  # evaluate Hrec = Z/n * sum ||P/(z-zj)||² and exact Parseval identity
  need(sp.simplify(Z*sum(norms)/n-Z*rhs/n)==0)
  cnt['secular']+=1
# Exact CUE coefficient expectation sum.
for N in range(2,301):
 value=F(2,N)*sum((F(k)-F(N,2))**2*(1 if k in (0,N) else 2) for k in range(N+1))
 need(value==F(N*N+2,3));cnt['haar_cost']+=1
print('PASS independent exact controls',dict(cnt),'total',sum(cnt.values()))
