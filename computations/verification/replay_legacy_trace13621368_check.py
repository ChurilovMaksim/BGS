if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import sympy as s
from fractions import Fraction as F
from itertools import product
from math import comb
n=0
def ck(b):
 global n
 assert b
 n+=1
# Exact derivative cross-coupling sign from chain.
a,b,c,d=s.symbols('a b c d')
L=s.Matrix([[3,-4],[-2,3]])
ck(s.expand(-(s.Matrix([[c,d]])*L*s.Matrix([b,-a]))[0])==-4*a*c-3*b*c+2*b*d+3*a*d)
ck(63-(6*F(742,100)*F(4,100)+2*F(4,100)**2)>61)
# Nonreversible stationary variance and exact tilted path expansions.
P=s.Matrix([[F(1,2),F(1,2),0],[0,F(1,2),F(1,2)],[F(1,2),0,F(1,2)]])
Pi=s.ones(3)/3
for a0 in product(range(-2,3),repeat=3):
 A=s.Matrix(a0); A=A-Pi*A; H=(s.eye(3)-P+Pi).inv()*A
 var=(A.dot(A)+2*A.dot(P*H))/3
 ck(var==(H.dot(H)-(P*H).dot(P*H))/3)
 ck(var>=0)
Z=s.diag(1,s.I,-1); T=Z*P
for m in range(1,7):
 vals=s.zeros(3)
 for word in product(range(3),repeat=m+1):
  v=s.prod(T[word[j],word[j+1]] for j in range(m))
  vals[word[0],word[-1]]+=v
 ck(all(s.expand(v)==0 for v in vals-T**m))
# determinant compression via exact block identity.
Q=s.Matrix([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1]])
D=s.diag(1,1,0,0); w=s.Rational(3,5); z=s.Rational(2,7)
F0=(D+w*(s.eye(4)-D))*Q
K=(1-w)*z*D*Q*(s.eye(4)-w*z*Q).inv()*D
ck((s.eye(4)-z*F0).det()==(s.eye(4)-K).det()*(s.eye(4)-w*z*Q).det())
# all small cyclic constraint graphs exhaustive.
for m in range(2,10):
 for r in range(1,m):
  for mask in range(1<<m):
   par=list(range(m))
   def root(x):
    while par[x]!=x:x=par[x]
    return x
   for j in range(m):
    if not(mask>>j&1):par[root(j)]=root((j+r)%m)
   ck(len(set(root(j) for j in range(m)))<=m//2+mask.bit_count())
# Galois group permutation guards.
ds=[[3,222,250,444,762],[1,1,3,3,14,17,35,292,1315],[1,3,3,14,15,25,37,1583]]
common=set(range(1682))
for p,omega,degs in zip([20173,161377,181549],[8,80498,144437],ds):
 ck(s.isprime(p) and (p-1)%(4*1681)==0)
 ck(pow(omega,4*1681,p)==1 and all(pow(omega,4*1681//q,p)!=1 for q in [2,41]))
 subset={0}
 for d in degs:subset |= {x+d for x in subset}
 ck(sum(degs)==1681);common &= subset
ck(common=={0,3,1678,1681})
ck(s.isprime(1583) and 1583>41 and 1583<=1678 and (1681-len(ds[2]))%2==1)
ck(s.isprime(262237) and pow(69192,4*1681,262237)==1 and all(pow(69192,4*1681//q,262237)!=1 for q in [2,41]))
print('exact checks:',n)
