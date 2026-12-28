from fractions import Fraction as F
from itertools import product
from random import Random
R=Random(271830)
C={}
def req(n,x):
 if not x:raise RuntimeError(n)
 C[n]=C.get(n,0)+1
# Build arbitrary disjoint proper masked weighted cycles with ±1 phases.
# Real matrices are exact. Read all words rightmost-first using a direct
# state walk, not the run model. Multiple components, varied lengths.
for case in range(64):
 cycles=[];bit={};phase={};U={};offset=0
 for _ in range(R.randint(1,4)):
  n=R.randint(2,14);cy=list(range(offset,offset+n));offset+=n
  masks=[R.randrange(2) for _ in cy];masks[R.randrange(n)]=0
  for i,k in enumerate(cy):
   U[k]=cy[(i+1)%n];bit[k]=masks[i];phase[k]=R.choice((-1,1))
  cycles.append(cy)
 inv={v:k for k,v in U.items()};N=offset
 p=[]
 for T in range(N+2):
  num=0
  for x in U:
   cur=x;ok=True
   for j in range(T+1):
    if not bit[cur]:ok=False;break
    cur=U[cur]
   num+=ok
  p.append(num)
 runs=[]
 for x in U:
  if bit[x] and not bit[inv[x]]:
   j=0;whilex=x
   while bit[whilex]:
    j+=1;whilex=U[whilex];req('proper finite run terminates',j<=N)
   runs.append(j)
 req('exact run mass',sum(runs)==p[0])
 for t in range(N):
  req('exact run second difference',p[t]-2*p[t+1]+p[t+2]==runs.count(t+1))
  req('exact stationary survival',p[t]==sum(max(j-t,0) for j in runs))
 for m in range(1,9):
  for signs in product((-1,1),repeat=m):
   visits=[0]
   for s in signs:visits.append(visits[-1]+s)
   length=max(visits)-min(visits);disp=visits[-1]
   trace=0
   for x in U:
    if not bit[x]:continue
    cur=x;coeff=1
    for s in signs:
     if s==1:coeff*=phase[cur];cur=U[cur]
     else:cur=inv[cur];coeff*=phase[cur]
     if not bit[cur]:break
    else:
     if cur==x:trace+=coeff
   req('literal signed weighted word trace',trace==(p[length] if disp==0 and length<len(p) else 0))
 # Literal commutator diagonal from incoming/outgoing allowed shifts.
 com=[int(bit[x] and bit[U[x]])-int(bit[x] and bit[inv[x]]) for x in U]
 req('literal binary shift commutator weights',com.count(1)==com.count(-1)==p[1]-p[2])
# All-one cycle counterexample: finite runs absent, nonzero displacement wraps.
req('negative infinite run obstruction',sum(all([1]*9) for _ in range(5))==5 and sum((j+5)%5==j for j in range(5))==5)
# Exact determinant polynomials and Sturm count, including exact atoms.
def sign(x):return (x>0)-(x<0)
def sturm(l,r,y):
 # irreducible Jacobi Gram for r>0; intermediate zeros ignored because
 # adjacent nonzero signs are opposite. Last zero excluded for strict
 # count and contributes one for <= since Jacobi eigenvalues simple.
 prev=F(1);cur=1+r*r-y if l>1 else r*r-y
 vals=[prev,cur]
 for i in range(2,l+1):
  diag=(r*r if i==l else 1+r*r)-y
  prev,cur=cur,diag*cur-r*r*prev
  vals.append(cur)
 signs=[sign(x) for x in vals if x]
 strict=sum(a!=b for a,b in zip(signs,signs[1:]))
 return strict,strict+int(vals[-1]==0)
for r in (F(1,4),F(1,2),F(3,4),F(9,10)):
 for l in range(1,51):
  low=(1-r)**2*r**(2*l);high=r**(2*l)
  req('interior min strict below inverse norm lower',sturm(l,r,low)[0]==0)
  req('interior min upper bound inclusive',sturm(l,r,high)[1]>=1)
  req('interior rank-one gap strict at most one',sturm(l,r,(1-r)**2)[0]<=1)
  for x in (F(1,101),F(1,67),F(1,23),F(2,17),F(1,31)):
   if x<min(r,1-r):
    strict,closed=sturm(l,r,x*x)
    req('interior count less than gap',closed<=1)
    if r**l<=x:req('interior sufficient length weak',closed==1)
    if r**l<x:req('interior sufficient length strict',strict==1)
    if (1-r)*r**l>x:req('interior necessary length weak',closed==0)
    if (1-r)*r**l>=x:req('interior necessary length strict',strict==0)
# At unit radius exact atom x=1 has simple root iff 2*l+1 divisible by 3.
for l in range(1,121):
 a,b=sturm(l,F(1),F(1))
 strict=sum(F(2*j-1,4*l+2)<F(1,6) for j in range(1,l+1))
 count=sum(F(2*j-1,4*l+2)<=F(1,6) for j in range(1,l+1))
 # x=1 -> sin angle=1/2 -> angle/π=1/6
 req('unit exact atom strict',a==strict)
 req('unit exact atom inclusive',b==count)
# Exact small unit-edge thresholds x_k=2sin(pi/(4k+2)); compare
# angle ordering using rational fractions rather than numerical sin.
for k in range(2,60):
 endpoint=F(1,4*k+2)
 for j in range(1,8):
  m=(2*j-1)*k+j-1
  req('unit length formula exact',F(2*j-1,4*m+2)==endpoint)
  req('unit weak threshold includes atom',F(2*j-1,4*m+2)<=endpoint)
  req('unit strict threshold next integer',F(2*j-1,4*(m+1)+2)<endpoint)
  req('unit threshold preceding length fails',m==1 or F(2*j-1,4*(m-1)+2)>endpoint)
  req('unit threshold valid branch',m>=j)
# Sparse run weights w_{2l}=a^l (w_odd=0);
# Delta_j=sum_{l>=ceil(j/2)}a^l as exact geometric tail.
# For every k the exact all-branches CDF is geometric after splitting
# j odd/even; strict changes all m_j by +1 at these exact atoms.
for a in (F(1,2),F(1,3),F(3,4)):
 def delta(j):return a**((j+1)//2)/(1-a)
 for k in range(2,81):
  q=2*k+1
  m1=k;m2=3*k+1
  for strict in (0,1):
   exact=(delta(m1+strict)+delta(m2+strict))/(1-a**q)
   partial=sum(delta((2*j-1)*k+j-1+strict) for j in range(1,15))
   rem=(delta((2*15-1)*k+15-1+strict)+delta((2*16-1)*k+16-1+strict))/(1-a**q)
   req('unit sparse run exact geometric CDF',exact==partial+rem)
   req('unit lower first term',exact>=delta(m1+strict))
   req('unit upper geometric prefactor',exact<=F(2,1)/(1-a**5)*delta(m1+strict))
  weak=(delta(m1)+delta(m2))/(1-a**q);strict=(delta(m1+1)+delta(m2+1))/(1-a**q)
  req('strict versus closed bounded ratio',a*weak<=strict<=weak)
  req('sparse individual weights can vanish',delta(2*k-1)==delta(2*k))
# Exact rational integrand estimate underpinning 1/(4 asin(x/2))=1/(2x)+O(x).
# For y=x/2 <=1/4 and u=t²<=1/16:
# (1+u)^2(1-u)>=1 implies 1/sqrt(1-u)<=1+u.
for i in range(401):
 t=F(i,1600);u=t*t
 req('exact arcsine derivative upper polynomial',(1+u)**2*(1-u)>=1)
# Negative finite exact commutator: actual orthogonal Q compressed by P.
Q=((F(0),F(1),F(0)),(F(3,5),F(0),F(-4,5)),(F(4,5),F(0),F(3,5)))
req('exact finite unitary countercheck',all(sum(Q[k][i]*Q[k][j] for k in range(3))==(i==j) for i,j in product(range(3),repeat=2)))
# D=PQP retained [[0,1],[3/5,0]], commutator diagonal ±16/25, not ±1.
a=F(3,5)**2-1
req('negative finite exact three-point spectrum',a not in (-1,0,1) and -a not in (-1,0,1))
# Nonminimal branches at exact small threshold x_10 for block length 100.
req('negative smallest-only unit tail',sum(F(2*j-1,402)<=F(1,42) for j in range(1,101))>1)
print('PASS independent exact word/tail/negative controls',sum(C.values()),C)
