"""Independent exact scalar/rank-table consistency audit TRACE100–103."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import permutations
from math import factorial, comb
from pathlib import Path
import json
import sympy as S
z,x,t,y=S.symbols('z x t y')
repo=Path(__file__).resolve().parents[2]
root=repo/'archive/evidence/executions/20261019/chat-research'
receipts=repo/'evidence/executions/20261227/legacy_batch11'
# Fresh rank table outputs when available.
A=[(0,0,8,0),(44,0,0,9),(-65,-40,0,0),(-72,-174,-16,0),(168,0,-140,0),(288,120,0,-36),(54,270,18,0),(0,150,90,0),(66,0,99,0),(0,0,0,27)]
delta={6:-180,7:-84,8:240,9:108}
for p in [3,5,7,11,13,17,19,23,29]:
 path=receipts/f'hist{p}.log'
 assert path.is_file(), path
 rows=[list(map(int,l.split())) for l in path.read_text().splitlines()]
 assert len(rows)==10, (p,len(rows))
 for q,row in enumerate(rows,3):
  H=list(A[q-3])
  if p==3:H[0]+=delta.get(q,0)
  assert row==[p,q,*H],(row,q,H)
 print('fresh full rank table p',p)
for p in [3,29]:
 assert S.expand(sum(S.Rational(a+(delta.get(q,0) if p==3 and e==1 else 0),12*q)*t*S.prod(t-q+i for i in range(1,e))/factorial(e-1) for q,H in enumerate(A,3) for e,a in enumerate(H,1)))==0
# All 24 channels and p-fields from archived finite counts: independently check polynomials, centrality, zero, norms.
K=json.load(open(root/'bgs_frontier_20261019/kernel_run/result.json'))['summary']
def cyc(P):
 seen=set();lens=[]
 for j in range(len(P)):
  if j in seen:continue
  n=0
  while j not in seen:seen.add(j);j=P[j];n+=1
  lens.append(n)
 return sorted(lens)
def cycleweight(P):
 return S.prod((1-x)**l-(-x)**l for l in cyc(P))
def poly(d):
 return sum(S.Rational(v)*z**int(k) for k,v in d.items())
def l1(p):return sum(abs(c) for c in S.Poly(p,z).all_coeffs())
assert [a['p'] for a in K]==[3,5,7,11,13,17,19,23,29,31]
for a in K:
 pp=[poly(v) for v in a['four_port_polynomials']]
 assert all(P.subs(z,1)==0 for P in pp)
 qq=[S.div(P,1-z,z) for P in pp]; assert all(R==0 for P,R in qq)
 assert sum(l1(P) for P,R in qq)==S.Rational(1349,16)
 assert S.expand(sum(P.subs(z,1)*cycleweight(pi) for (P,_),pi in zip(qq,a['permutations'])))==-6-S.Rational(25,2)*x-S.Rational(19,2)*x*x-2*x**3
 # physical second cycle = rho o pi
 physical=sum(P for P,pi in zip(pp,a['permutations']) if len(cyc([(v+1)%4 for v in pi]))==1)
 assert S.expand(physical-poly(a['P32_connected']))==0
 assert S.diff(physical,z).subs(z,1)==S.Rational(191,12)
 for pi,p in zip(a['permutations'],pp):
  assert all(S.expand(p-q)==0 for psi,q in zip(a['permutations'],pp) if cyc(pi)==cyc(psi))
print('10 archived exact channels recombined and checked')
# calculate exact 6-port gluing count independently.
P3=[(0,1,2),(1,2,0),(2,0,1),(1,0,2),(2,1,0),(0,2,1)]
def makecyc(order):
 P=[0]*len(order)
 for a,b in zip(order,order[1:]+order[:1]):P[a]=b
 return P
G=[]
for tail in permutations(range(1,6)):
 order=(0,*tail)
 if [i for i in order if i<3]!=[0,1,2]:continue
 rest=[i for i in order if i>=3]
 if tuple(rest) not in [(3,4,5),(4,5,3),(5,3,4)]:continue
 G.append(makecyc(order))
assert len(G)==30
M=[]
for a in P3:
 row=[]
 for b in P3:
  pi=list(a)+[j+3 for j in b]
  row.append(sum(len(cyc([g[pi[j]] for j in range(6)]))==1 for g in G))
 M.append(row)
assert M==[[30,30,0,0,0,0],[30,27,3,0,0,0],[0,3,3,0,0,0],[0,0,0,10,10,10],[0,0,0,10,10,10],[0,0,0,10,10,10]]
print('six-port gluing exact PASS')
# general long-cycle character/Beta formula by exhaustive all permutation types through E<=7.
for n in range(1,8):
 reps={}
 for p in permutations(range(n)):reps.setdefault(tuple(cyc(p)),p)
 gs=[makecyc((0,*tail)) for tail in permutations(range(1,n))]
 for lens,p in reps.items():
  v=sum(len(cyc([g[p[j]] for j in range(n)]))==1 for g in gs)
  expect=factorial(n-1)*S.integrate(cycleweight(p),(x,0,1))
  assert expect==v,(n,p,v,expect)
print('character-beta count all types E<=7 PASS')
# Schur recursion for companion roots global bound, integer coefficients.
a=[(1+y)**5,-(1+y)**4,y*(1+y)**3,y*(1+y)**2,y*(1+y),y]
for n in range(5,0,-1):
 for b in (a[0]+a[-1],a[0]-a[-1]):
  cs=S.Poly(b,y).all_coeffs()
  assert all(c>=0 for c in cs) and any(c>0 for c in cs)
 a=[S.expand(a[0]*a[i]-a[-1]*a[n-i]) for i in range(n)]
print('companion Schur exact positivity PASS')
# fixed-defect-two analytic convolution: Gaussian-averaged integrated local derivative.
G=lambda a,j:S.rf(S.Rational(1,2),j)*4**j/(1+4*a)**(j+S.Rational(1,2))
# (1-z) factors combine Q−a; verify rational expression for e=2j-2, cancellation j−2.
Q,A0=S.symbols('Q A')
expected={
 2:{(2,0,0):1,(2,1,1):-1},
 3:{(3,0,0):1,(4,1,0):-7,(4,2,1):1},
 4:{(4,0,0):1,(5,1,0):-17,(6,2,0):31,(6,3,1):-1}}
for j,E in expected.items():
 e=2*j-2
 expr=sum(S.binomial(e,2*k)*(-A0)**k*(Q-A0)**(j-2-k)/Q**e for k in range(e//2+1))
 form=sum(v*A0**l/(Q**k*(Q-A0)**pole) for (k,l,pole),v in E.items())
 assert S.cancel(expr-form)==0
 direct=0
 tail=0
 for (k,l,pole),v in E.items():
  if pole:tail+=v*t**(k-1)*G(t,l)/factorial(k-1)
  else:direct+=v*t**(k-1)*G(t,l)/factorial(k-1)
 # derivative of integrated tail is tail.
 target=t**(j-2)/(factorial(j-2)*(1+4*t)**(S.Rational(j)-S.Rational(1,2)))
 assert S.simplify(S.diff(direct,t)+tail-target)==0
 assert direct.subs(t,0)==0
print('fixed defect-two Gaussian convolution derivative PASS')
# Fresh direct four-port prefix all fields 3,5,31.
for p in [3,5,31]:
 a=next(a for a in K if a['p']==p)
 path=receipts/f'four{p}.log'
 rows=[list(map(int,l.split())) for l in path.read_text().splitlines()]
 assert len(rows)==6
 for q,row in enumerate(rows,4):
  assert row[:2]==[p,q]
  assert [F(v,24*q*4) for v in row[2:]]==[F(d.get(str(q),'0')) for d in a['four_port_polynomials']]
 print('fresh independent four-port prefix p',p,'q4..9 all 144 coefficients PASS')
# 103 analytic radius and rigorous finite coefficient comparison,
# independent substitution formula expansion through h=5.
v=S.Rational(7,12)+S.Rational(5,3)*x
q3=2+S.Rational(3,2)*x+x*x/2
q4=6+S.Rational(25,2)*x+S.Rational(19,2)*x*x+2*x**3
P=1+z+q3*z*z/2+q4*z**3/6
leading=[]
for h in range(1,6):
 poly0=S.expand(S.series(S.exp(z+v*z*z)*P**(-h),z,0,h+1).removeO()).coeff(z,h)
 pol=0
 for r in range(h+1):
  for s in range(h//2+1):
   for b in range(h//2+1):
    for k in range(h//3+1):
     n=h-r-2*s-2*b-3*k
     if n<0:continue
     E=r+2*s+3*b+4*k
     pol+=S.Rational((-1)**(n+b+k)*factorial(E+2*n-1),factorial(r)*factorial(s)*factorial(b)*factorial(k)*factorial(n)*factorial(h-1))*v**s*(q3/2)**b*(q4/6)**k
 assert S.expand(pol-poly0)==0
 leading.append(S.integrate(poly0,(x,0,1)))
assert leading==[0,0,-3,S.Rational(20893,864),-S.Rational(164887,2160)]
for T,R,C in [(F(1,9),F(1,6),11),(F(3,26),F(7,40),24)]:
 P=lambda r:r*r+F(53,18)*r**3+F(1349,96)*r**4
 der=lambda r:2*r+F(53,6)*r*r+F(1349,24)*r**3
 assert T+P(R)<R and der(R)<1
 assert 1/((1-R-F(121,12)*R*R)*(1-der(R)))-1<C
print('103 exact leading series and radii PASS')
