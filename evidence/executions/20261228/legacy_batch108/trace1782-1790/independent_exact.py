"""Independent exact finite controls, not full native asymptotic formalization."""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import comb,factorial
import random
def ck(x):
 if not x:raise ArithmeticError("exact guard failed")
def mm(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def plus(a,b):return [[x+y for x,y in zip(r,s)]for r,s in zip(a,b)]
def sub(a,b):return [[x-y for x,y in zip(r,s)]for r,s in zip(a,b)]
def comm(a,b):return sub(mm(a,b),mm(b,a))
rng=random.Random(1790)
# Four-term product commutator, arbitrary rational matrices (not commuting).
comm_cases=0
for n in (2,3,4):
 for _ in range(60):
  A,B,C,D=[[[F(rng.randint(-4,4),rng.randint(1,5)) for _ in range(n)] for _ in range(n)] for _ in range(4)]
  L=comm(mm(A,B),mm(C,D));R=plus(plus(mm(mm(A,comm(B,C)),D),mm(mm(A,C),comm(B,D))),plus(mm(mm(comm(A,C),D),B),mm(mm(C,comm(A,D)),B)))
  ck(L==R);comm_cases+=1
# First-clock radicals/derivative and Chebyshev oscillation constants
l,h,a,b=F(499,1000),F(501,1000),F(10,161),F(10,159)
ck(l*l*(4+F(1,1000))<1<h*h*(4-F(1,1000)))
ck(4*(4+F(1,1000))**3<F(161,10)**2 and 4*(4-F(1,1000))**3>F(159,10)**2)
ck(4*l*a*176800>21918);ck(4*h*b*1200<152);ck(2*l*a*176800-4*h*b*24>10956)
ck(41*41*(41*41-1)//3==941360 and 41-F(941360,50000)>20 and 96*l*a/50000>F(1,20000))
# Positive monomial coefficient of common vs independent I0; for total order 2j
# compare fixed split a^k b^(2j-k) coefficient.
coherent=0
for j in range(1,16):
 for k in range(2*j+1):
  common=F(comb(2*j,k),4**j*factorial(j)**2)
  if k%2:ind=F(0)
  else:ind=F(1,4**j*factorial(k//2)**2*factorial(j-k//2)**2)
  ck(common>=ind);coherent+=1
# Partial insertion count and alternating graph deficit bound (exact integer)
def matchings(r,d):
 b=r-d
 return [frozenset(zip(L,Q)) for L in combinations(range(r),b) for R in combinations(range(r),b) for Q in permutations(R)]
def classify(r,P,Q,d,e):
 adj=[[] for _ in range(2*r)]
 for label,M in enumerate((P,Q)):
  for x,y in M:adj[x].append((r+y,label));adj[r+y].append((x,label))
 visit=set();c=0;kill=False
 for u in range(2*r):
  if u in visit:continue
  stack=[u];comp=set()
  while stack:
   v=stack.pop()
   if v in comp:continue
   comp.add(v);stack += [w for w,_ in adj[v]]
  visit|=comp
  ends=[v for v in comp if len(adj[v])==1]
  if not ends and len(adj[u])==2:c+=1
  if ends:
   ck(len(ends)==2)
   if adj[ends[0]][0][1]==adj[ends[1]][0][1]:kill=True
 if kill:return None
 ck(d==e);return r-d-c
graph_cases=0
for r in range(1,5):
 Ms=[matchings(r,d) for d in range(r+1)]
 for d in range(r+1):ck(len(Ms[d])==comb(r,d)**2*factorial(r-d))
 for d in range(r+1):
  for e in range(r+1):
   for P in Ms[d]:
    for Q in Ms[e]:
     ell=classify(r,P,Q,d,e)
     if ell is not None:
      ck((P==Q)==(ell==0));ck(len(P-Q)<=2*ell)
     graph_cases+=1
# Independent exact moment/Laguerre triangular sums.
def polyL(j):return [F((-1)**i*comb(j,i),factorial(i)) for i in range(j+1)]
def exp_inner(a,b):return sum(x*y*factorial(i+j) for i,x in enumerate(a) for j,y in enumerate(b))
def exp_weight(a,b):return sum(x*y*factorial(i+j+1) for i,x in enumerate(a) for j,y in enumerate(b))
lg=0
for k in range(1,25):
 P=[polyL(j) for j in range(k+1)]
 ck(exp_inner(P[k],P[k])==1)
 for j in range(k):ck(exp_inner(P[j],P[k])==0);lg+=1
 a=[F(k+1-j,k+1) for j in range(k+1)];S=sum(a)
 u=[sum(a[j]*P[j][i] for j in range(i,k+1))/S for i in range(k+1)]
 ck(exp_inner(u,u)==F(2*(2*k+3),3*(k+1)*(k+2)))
 ck(exp_weight(u,u)==F(2,(k+1)*(k+2)))
 for d in range(k+1):ck(F(comb(k,d)**2*factorial(k-d),factorial(k))==F(comb(k,d),factorial(d)))
# Example exponent choices exact, no decimal inference.
gamma,u=F(2,17),F(1,8)
ck(gamma<u and u+F(18,5)*gamma<F(3,5) and u+2*gamma<F(1,2) and u+3*gamma<F(1,2) and u+F(7,2)*gamma<F(5,8))
ck(F(1,10)+4*F(1,11)==F(51,110)<F(1,2))
print(dict(commutator_cases=comm_cases,I0_coefficient_guards=coherent,partial_matching_graph_cases=graph_cases,Laguerre_orthogonality=lg,radical_guards="PASS",exponent_guards="PASS"))
