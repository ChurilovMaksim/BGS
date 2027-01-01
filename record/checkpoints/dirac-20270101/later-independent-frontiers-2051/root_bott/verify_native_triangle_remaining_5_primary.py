if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
import json,sympy as s
from sympy.polys.fields import field
from sympy.polys.domains import GF
K,u=field('u',GF(5));q=u**-2;r=lambda z:(z**7-1)**2*(z+1)**2/z**8
A={0:K.zero};a={0:K.one};b={j:4*r(u**(8*j)) for j in (1,2,3)}
for j in range(1,4):
 a[j]=u**(-4*j-3*j*j)
 for l in range(1,j+1):a[j]/=b[l]
 z=u**(4+8*(j-1));A[j]=A[j-1]+4*r(z)*(z-z**-1)
f=(q-1)*(-A[1]*a[1]**4*q-A[1]*a[1]**2*a[2]*q+A[2]*a[1]**2*a[2]+A[2]*a[2]**2*(q**3+q**2+q+1)-A[3]*a[1]*a[3]*(q**2+q+1))
p=f*b[1]**4*b[2]**2*b[3];assert p.numer.degree()==986 and p.denom.degree()==528 and len(p.denom.terms())==1
mult=[]
for name,phi in [('one',K.ring.gens[0]-1),('three',K.ring.gens[0]**2+K.ring.gens[0]+1)]:
 a=p.numer;m=0
 while True:
  x,y=a.div(phi)
  if y:break
  m+=1;a=x
 mult.append(m)
assert mult==[11,2]
print('cleared Laurent residue multiplicities PASS',flush=True)
# Check exact marker tail inequalities for all finite short index lengths up to 6,
# over many exponents. The written monotonicity extension handles arbitrary larger degrees.
def compositions(n,k):
 if k==1:yield (n,);return
 for v in range(n+1):
  for w in compositions(n-v,k-1):yield (v,)+w
def vp5(n):
 t=0
 while n%5==0:t+=1;n//=5
 return t
costs=0
for M,min_a in ((1,2),(3,1)):
 for a0 in range(min_a,22):
  eta=F(1,4*5**(a0-1));lead=F(13,4)-3*eta if M==1 else F(13,4)
  assert (11 if M==1 else 2)*eta<1
  for d in (5,6):
   for lengths in compositions(d,6):
    if M==1 and d==5 and max(lengths)==5:continue
    loss=sum((2*5**vp5(l//M)*eta for r0 in lengths for l in range(1,r0+1) if l%M==0),F())
    val=F(3*d,4)-loss+(F(1,4) if M==3 and d==5 else 0)
    assert val>lead;costs+=1
# Exact physical N=5 finite residue.
N=5;prime=12421;i=11190;zeta=1953;roots=[10018,9975,8528,5046,3696];h=pow(2,-1,N);xx=[(h+j)%N for j in range(N)]
assert s.isprime(prime) and i*i%prime==prime-1 and pow(zeta,N,prime)==1 and zeta!=1
inv2=pow(2,-1,prime)
def cos(k,x):return ((pow(zeta,(k*x)%N,prime)+pow(zeta,(-k*x)%N,prime))*inv2)%prime
def sin(x):return ((pow(zeta,x%N,prime)-pow(zeta,-x%N,prime))*pow(2*i%prime,-1,prime))%prime
def r5(x):return ((1-cos(7,x))*(1+cos(1,x)))%prime
d=[(1000*cos(7,x)+100*r5(x)+10*r5(x)*sin(x)-100)%prime for x in xx]
b=[(-3-4*i)*r5((x+h)%N)%prime for x in xx[:-1]];c=[(-3+4*i)*r5((x+h)%N)%prime for x in xx[:-1]]
assert d==[10412,8165,900,4557,808] and b==[8534,9979,9979,8534] and c==[10313,8422,8422,10313]
A=s.zeros(N)
for j in range(N):A[j,j]=d[j]
for j in range(N-1):A[j,j+1]=b[j];A[j+1,j]=c[j]
rs=[];ls=[];pairings=[]
for e in roots:
 rr=[1]
 for j in range(N-1):rr.append(((e-d[j])*rr[j]-(c[j-1]*rr[j-1] if j else 0))*pow(b[j],-1,prime)%prime)
 ll=[0]*N;ll[-1]=1
 for j in reversed(range(1,N)):ll[j-1]=((e-d[j])*ll[j]-(c[j]*ll[j+1] if j<N-1 else 0))*pow(b[j-1],-1,prime)%prime
 for j in range(N):
  assert (sum(int(A[j,l])*rr[l] for l in range(N))-e*rr[j])%prime==0
  assert (sum(ll[l]*int(A[l,j]) for l in range(N))-e*ll[j])%prime==0
 pairing=sum(x*y for x,y in zip(rr,ll))%prime;assert pairing;pairings.append(pairing);rs.append(rr);ls.append(ll)
assert len(set(roots))==N
Mtx=[[pow(zeta,(-(3*x*x-2*x*y+3*y*y)*pow(8,-1,N))%N,prime) for y in xx] for x in xx]
B=[[sum(ls[a][x]*Mtx[x][y]*rs[b][y] for x in range(N) for y in range(N))%prime for b in range(N)] for a in range(N)]
delta=[(B[a][b]*B[b][c]*B[c][a]-B[a][c]*B[c][b]*B[b][a])%prime for a,b,c in combinations(range(N),3)]
assert delta==[6143,6757,11966,9020,3278,1299,10507,11518,11223,11048] and all(delta)
out=dict(cleared_numerator_degree=986,cleared_monomial_denominator_degree=528,one_multiplicity=11,cube_multiplicity=2,exact_short_marker_cost_checks=costs,N5_prime=prime,N5_roots=roots,N5_pairings=pairings,N5_all_triangle_diffs=delta)
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
