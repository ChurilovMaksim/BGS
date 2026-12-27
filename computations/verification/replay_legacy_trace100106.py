if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from itertools import permutations,combinations,product
from fractions import Fraction as F
from math import factorial
import json, pathlib
import sympy as s
base=pathlib.Path(__file__).resolve().parents[2]
pdir=base/'evidence/executions/20261227/legacy_batch9/trace100106'
# compare complete reenactment preserved table and polynomial coefficients
rows=[json.loads(x) for x in (pdir/'universal.jsonl').read_text().splitlines()]
ref=json.loads((base/'archive/evidence/executions/20261019/chat-research/bgs_cancellation_20261018/universal_open_second_run/result.json').read_text())
assert rows==ref['open_core_histograms']
m=s.symbols('m')
for p in (3,5,7,11,13,17,19,23,29):
 P=0
 for row in rows:
  if row['p']!=p:continue
  q=row['q']
  for e,v in enumerate(row['histogram12']):
   if e and v:P+=s.Rational(v,12*q*factorial(e-1))*m*s.prod(m-q+e-1-i for i in range(e-1))
 assert s.expand(P)==0
print('all 90 universal open-core histograms and 9 stable polynomials PASS')

# independent cumulant recursion and exhaustive phase rank moments m<=5, p3,5,7
def parts(n):
 if n==0:yield [];return
 for p in parts(n-1):
  yield p+[[n-1]]
  for i in range(len(p)):
   yield p[:i]+[p[i]+[n-1]]+p[i+1:]
def rank(A,p):
 a=[row[:] for row in A]; k=0
 for j in range(len(a[0])):
  i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
  if i is None:continue
  a[k],a[i]=a[i],a[k]; q=pow(a[k][j]%p,-1,p)
  a[k]=[int(x*q%p) for x in a[k]]
  for i in range(k+1,len(a)):
   b=a[i][j]%p
   a[i]=[(x-b*y)%p for x,y in zip(a[i],a[k])]
  k+=1
 return k
def kval(t):
 n=len(t); K=[[0]*n for _ in range(n)]
 for i in range(n):
  j=(i+1)%n; K[i][j]+=1;K[j][i]-=1
  j=t[i];K[i][j]-=1;K[j][i]+=1
 return K
h=[F(1)]
for n in range(1,8):h.append(-sum(h[i]*h[n-1-i] for i in range(n))/F(n+1))
a=[0]+[factorial(n-1)*h[n-1] for n in range(1,9)]
assert [factorial(n)*a[n] for n in range(1,9)]==[1,-1,4,-33,456,-9460,274800,-10643745]
count=0
for n in range(3,6):
 for p in (3,5,7):
  ans=[F(0)]*n
  for word in permutations(range(1,n)):
   t=[0]*n
   for i,j in zip((0,)+word,word+(0,)):t[i]=j
   K=kval(t)
   for pi in parts(n):
    c=n-len(pi)
    M=[[sum(K[i][j] for i in A for j in B) for B in pi] for A in pi]
    r=rank(M,p);assert r%2==0
    weight=F(1)
    for block in pi:weight*=a[len(block)]
    ans[c+r//2]+=n*weight
    count+=1
  assert ans[-1]==factorial(n)*a[n]
  if n==3:assert ans==[3,-6,4]
  if n==4:assert ans==[4,-4,34,-33]
  if n==5:assert ans[1]==(25 if p==3 else 0)
print('independent full permutation/partition summands',count)

# Cayley pencil direct matrix algebra rational complex on noncommuting examples; use rational parametrization e^{iθ}.
for n in range(2,6):
 u=s.Matrix(range(1,n+1)); S=s.eye(n)-2*u*u.T/(u.T*u)[0]
 T=s.diag(*[s.Rational(j+1,j+2) for j in range(n)])
 for a0 in [s.Rational(0),s.Rational(1,13),s.Rational(-1,8),s.Rational(1,5)]:
  I=s.eye(n);z=(1+s.I*a0)/(1-s.I*a0)
  V=-s.I*(T+s.I*I)*(T-s.I*I).inv()*S
  K=S-T-2*a0/(1-a0*a0)*I+2*a0*a0/(1-a0*a0)*S
  R=(T-s.I*I)*(V-z*I)*(S+s.I*I)-s.I*(1+z)*K*(I+a0*S)
  assert all(s.simplify(x)==0 for x in R)
print('16 exact noncommuting Cayley pencils PASS')
# Exact Schur recursion for all y>0 bound |alpha|<1+y.
y=s.symbols('y')
a=[s.Poly(v,y) for v in [(1+y)**5,-(1+y)**4,y*(1+y)**3,y*(1+y)**2,y*(1+y),y]]
for n in range(5,0,-1):
 for pm in (a[0]+a[-1],a[0]-a[-1]):
  coeff=pm.all_coeffs()
  assert all(x>=0 for x in coeff) and any(x>0 for x in coeff)
 a=[a[0]*a[i]-a[-1]*a[n-i] for i in range(n)]
print('all 10 Schur certificates PASS')
# Fresh catalogue same exact classes as historic. Fresh all-prime channel data exact.
hist=base/'archive/evidence/executions/20261019/chat-research/bgs_frontier_20261019'
assert (pdir/'catalogue/graph_catalogue.dat').read_bytes()==(hist/'catalogue_run/graph_catalogue.dat').read_bytes()
K=json.loads((pdir/'kernel/result.json').read_text())
R=json.loads((hist/'kernel_run/result.json').read_text())
assert K==R
x=s.symbols('x');z=s.symbols('z')
def cycle_lengths(pi):
 n=len(pi); seen=set();out=[]
 for i in range(n):
  if i in seen:continue
  v=i;k=0
  while v not in seen:seen.add(v);k+=1;v=pi[v]
  out.append(k)
 return tuple(sorted(out))
for row in K['summary']:
 classes={}
 for pi,pol in zip(row['permutations'],row['four_port_polynomials']):
  P=sum(s.Rational(c)*z**int(i) for i,c in pol.items())
  assert P.subs(z,1)==0
  ty=cycle_lengths(pi)
  if ty in classes: assert classes[ty]==P
  else:classes[ty]=P
 A=sum(-s.diff(sum(s.Rational(c)*z**int(i) for i,c in pol.items()),z).subs(z,1)*s.prod((1-x)**l-(-x)**l for l in cycle_lengths(pi)) for pi,pol in zip(row['permutations'],row['four_port_polynomials']))
 assert s.expand(A)==-(6+s.Rational(25,2)*x+s.Rational(19,2)*x*x+2*x**3)
 assert row['P32_connected_quotient_jet']=='-191/12'
print('69 graph catalogue and 240 central-channel polynomials PASS')
t=s.symbols('t',positive=True)
B2=2*t/s.sqrt(1+4*t)-(s.sqrt(1+4*t)-1)/2
B3bare=t**2/(2*s.sqrt(1+4*t))-s.Rational(7,3)*t**3/(1+4*t)**s.Rational(3,2)
B4bare=t**3/(6*s.sqrt(1+4*t))-s.Rational(17,12)*t**4/(1+4*t)**s.Rational(3,2)+s.Rational(31,10)*t**5/(1+4*t)**s.Rational(5,2)
assert s.simplify(s.diff(B2,t)-(1+4*t)**(-s.Rational(3,2)))==0
assert s.simplify(s.diff(B3bare,t)+2*t**3/(1+4*t)**s.Rational(5,2)-t/(1+4*t)**s.Rational(5,2))==0
assert s.simplify(s.diff(B4bare,t)-t**5/(1+4*t)**s.Rational(7,2)-t**2/(2*(1+4*t)**s.Rational(7,2)))==0
print('all three second-defect Gaussian derivative identities PASS')
