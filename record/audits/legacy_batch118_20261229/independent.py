#!/usr/bin/env python3
"""Exact independent finite-group, coefficient, and inequality controls TRACE1899–1902."""
from fractions import Fraction as Q
from math import gcd,lcm,prod
from itertools import product,combinations
from collections import Counter,deque
import random,sys
fl=sys.argv[1] if len(sys.argv)>1 else ''; C=Counter(); rng=random.Random(19021899)
def ck(b,s):
 if not b:raise ArithmeticError(s)
 C[s]+=1
# Different finite abelian carriers Z4^d, exact finite quotient and restriction fibres
Z=(Q(0),Q(0)); E=(Q(1),Q(0)); I=(Q(0),Q(1)); roots=(E,I,(-Q(1),Q(0)),(Q(0),-Q(1)))
def plus(a,b):return(a[0]+b[0],a[1]+b[1])
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def co(a):return(a[0],-a[1])
def scl(a,b):return(a[0]*b,a[1]*b)
def norm2(a):return a[0]**2+a[1]**2
def sm(xs):
 r=Z
 for x in xs:r=plus(r,x)
 return r
def csum(a,b):return tuple((x+y)%4 for x,y in zip(a,b))
def cmul(a,m):return tuple(x*m%4 for x in a)
def ch(a,x):return roots[sum(a_i*x_i for a_i,x_i in zip(a,x))%4]
def span(gs,d):
 R={(0,)*d};
 for g in gs:R={csum(x,cmul(g,j)) for x in R for j in range(4)}
 return R
for d in (2,3):
 G=list(product(range(4),repeat=d)); root=(0,)*d
 for z in range(90):
  K=span(rng.sample(G,rng.randrange(1,4)),d); A=span(rng.sample(G,rng.randrange(1,4)),d)
  Kperp=[y for y in G if all(ch(y,x)==E for x in K)]; IKA=K&A
  restricted=Counter(tuple(ch(y,x) for x in sorted(A)) for y in Kperp)
  full=Counter(tuple(ch(y,x) for x in sorted(A)) for y in G)
  ck(len(full)==len(A) and len(restricted)*len(IKA)==len(A)*(2 if fl=='--bad-index' else 1),'quotient exact image index')
  ck(len(set(restricted.values()))==1,'uniform annihilator restriction')
  # noninjective source homomorphism, pullback of other-carrier restriction corrected preimage
  src=list(product(range(4),repeat=2)); v1,v2=rng.sample(G,2); F=lambda x:csum(cmul(v1,x[0]),cmul(v2,x[1])); image={F(x) for x in src}; ker={x for x in src if F(x)==root}; pre={x for x in src if F(x) in K}
  ck(len(pre)==len(ker)*len(image&K),'quotient pushforward kernel')
  y0=rng.choice(G); ext=[y for y in G if all(ch(y,k)==ch(y0,k) for k in K)]
  actual=Counter(tuple(ch(y,F(x)) for x in src) for y in ext)
  predicted={tuple(ch(y,x) for x in src) for y in src if all(ch(y,x)==ch(y0,F(x)) for x in pre)}
  ck(set(actual)==predicted and len(set(actual.values()))==1,'noninjective component conditional fibre')
  # exact conditional Plancherel correlation formula at nontrivial theta
  f={x:(Q(rng.randrange(-4,5),7),Q(rng.randrange(-4,5),11)) for x in src}
  ys=[y for y in src if all(ch(y,x)==ch((1,2),x) for x in pre)]
  ex=Q(1,len(ys))*sum(norm2(sm(mul(f[x],co(ch(y,x))) for x in src)) for y in ys)
  rhs=sm(mul(co(ch((1,2),a)),sm(mul(f[csum(x,a)],co(f[x])) for x in src)) for a in pre)
  ck(rhs==(ex*(2 if fl=='--bad-fibre' else 1),Q(0)),'exact conditional correlation energy')
# Actual L finite period groups. Use common denominator for each m and exact adjugate generators.
L=((3,-4),(-2,3)); J=((1,0),(0,1));
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(a,x):return tuple(sum(row[j]*x[j] for j in range(2)) for row in a)
def mod(x,D):return tuple(v%D for v in x)
def matdet(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def gp(m):
 A=J
 for _ in range(m):A=mm(L,A)
 B=tuple(tuple(A[i][j]-J[i][j] for j in range(2)) for i in range(2)); det=matdet(B);D=abs(det); sign=1 if det>0 else -1
 gens=(mod((sign*B[1][1],-sign*B[1][0]),D),mod((-sign*B[0][1],sign*B[0][0]),D));P={(0,0)}; todo=deque(P)
 while todo:
  x=todo.popleft()
  for g in gens:
   y=mod(tuple(a+b for a,b in zip(x,g)),D)
   if y not in P:P.add(y);todo.append(y)
 return D,P
Dg={m:gp(m)[0] for m in range(1,7)}
for m in range(1,7):
 D,P=gp(m); ck(len(P)==D,'literal toral kernel cardinality')
 if m>5:continue
 A=J
 for d in range(m):
  for s in (-1,1):
   B=tuple(tuple(J[i][j]+s*A[i][j] for j in range(2)) for i in range(2)); ker=sum(mod(mv(B,x),D)==(0,0) for x in P)
   if s==-1 and d==0:ck(ker==D,'collapsed doublet')
   else:
    if s==-1:ck(ker==Dg[gcd(m,d)],'minus doublet exact kernel')
    elif d==0:ck(ker<=4,'plus doubled kernel')
    elif (2*d)%m:ck(ker<=Dg[gcd(m,2*d)],'plus indirect kernel')
    else:ck(ker<=Dg[m//2]+4,'plus half-period kernel')
  A=mm(L,A)
 # full cyclic words unique, repetition support
 words={};Linv=((3,4),(2,3))
 for x in sorted(P):
  p=x; W=[]
  for _ in range(m):
   u=tuple((a+D//2)%D-D//2 for a in p);q=mod(mv(L,p),D);v=tuple((a+D//2)%D-D//2 for a in q);w=tuple((b-a)//D for a,b in zip(mv(L,u),v));W.append(w);p=q
  wt=tuple(W);ck(wt not in words,'cyclic centered word injectivity');words[wt]=x
  for d in range(1,m+1):
   if m%d==0 and wt==wt[:d]*(m//d):ck(sum(v!=(0,0) for v in wt)==(m//d)*sum(v!=(0,0) for v in wt[:d])*(2 if fl=='--bad-fold' else 1),'support folding')
# Chirp periodicity and exact autocorrelation exponent on all residues, no floating Fourier evaluation.
for q in range(2,43):
 ep=q%2
 for j in range(q):
  ck(((j+q)*(j+q+ep)-j*(j+ep))%(2*q)==0,'finite chirp periodicity')
  for t in range(1,q):
   a=(j+t)%q; diff=(a*(a+ep)-j*(j+ep))%(2*q)
   ck(diff==(t*(t+ep)+2*t*j)%(2*q),'finite chirp correlation character')
# determinant of arbitrary independently dated spanning-tree incidence blocks

def det(a):
 a=[list(map(Q,row)) for row in a];v=Q(1)
 for i in range(len(a)):
  j=next((k for k in range(i,len(a)) if a[k][i]),None)
  if j is None:return Q(0)
  if i!=j:a[i],a[j]=a[j],a[i];v=-v
  x=a[i][i];v*=x
  for j in range(i+1,len(a)):
   u=a[j][i]/x
   for k in range(i+1,len(a)):a[j][k]-=u*a[i][k]
 return v
for n in range(2,8):
 for _ in range(24):
  rows=[[0]*(2*(n-1)) for j in range(2*(n-1))];omit=rng.randrange(n); labels=[i for i in range(n) if i!=omit]
  for e in range(n-1):
   a=e+1;b=rng.randrange(a)
   for x,sg in ((a,1),(b,-1)):
    if x==omit:continue
    t=rng.randrange(-9,10); B=J
    for __ in range(abs(t)):B=mm(L if t>=0 else Linv,B)
    row=2*labels.index(x)
    for i,j in product(range(2),repeat=2):rows[row+i][2*e+j]=sg*B[i][j]
  ck(abs(det(rows))==1,'independently dated tree basis')
# Exact small forest doublet exponent inequality and cross-gcd exceptional count
for r in range(1,15):
 for s in range(2*r,4*r+2):
  for p in range(s//2+1):
   u=s-2*p;b=max(0,2*r-2*p)
   for q in range(u//2+1):ck(q-p-b<=s//2-2*r,'critical fused exponent')
for N in (30,50,80,100,200):
 for T in (1,2,4,8,16):
  actual=sum(gcd(a,b)>T for a in range(1,N+1) for b in range(1,N+1)); bound=sum((N//d)**2 for d in range(T+1,N+1));ck(actual<=bound<=N*N/T,'large gcd count')
# Exact Weyl + actual bare kernel multiplication, phase convention mod 2N
for n in (3,5,7,9,11,13,17,21,41):
 inv2=pow(2,-1,n);inv8=pow(8,-1,n); M=lambda x,y:-inv8*(3*x*x-2*x*y+3*y*y)
 def phase(a,b,x):return (n*a*b+2*b*(x+inv2*a))%(2*n)
 for _ in range(200):
  a,b,c,d,x,y=(rng.randrange(-20,21) for _ in range(6))
  lhs=(phase(a,b,x)+phase(c,d,x+a))%(2*n); rhs=(a*d-b*c+phase(a+c,b+d,x))%(2*n)
  ck(lhs==rhs,'actual Weyl cocycle')
  A,B=3*a+4*b,2*a+3*b
  lhs=(2*M(x,y-a)+phase(a,b,y-a))%(2*n); rhs=(phase(A,B,x)+2*M(x+A,y))%(2*n)
  ck(lhs==rhs if fl!='--bad-weyl' else lhs==(rhs+1)%(2*n),'actual metaplectic Weyl conjugation')
 # first-order Fourier extraction distinct within all native support b
 for s in (-1,0,1):
  if n>200:ck(len({(4*b-3*s)%n for b in range(-9,10)})==19,'Fourier selector no alias')
for n in (201,203,211,251,1001):
 for s in (-1,0,1):
  for b in range(-9,10):
   for d in range(-9,10):ck(((4*b-3*s)-(4*d-3*s))%n==0 if b==d else ((4*b-3*s)-(4*d-3*s))%n!=0,'Fourier selector no alias')
# Rational coefficient reconstruction from ordinary plane symbol r(q) etc, not raw modular T.
def conv(a,b):
 c={}
 for x,u in a.items():
  for y,v in b.items():c[x+y]=plus(c.get(x+y,Z),mul(u,v))
 return c
r=conv({0:E,7:(Q(-1,2),Q(0)),-7:(Q(-1,2),Q(0))},{0:E,1:(Q(1,2),Q(0)),-1:(Q(1,2),Q(0))})
ps={k:scl(v,Q(1,10)) for k,v in r.items()}; ps[0]=sub(ps[0],(Q(1,10),Q(0)));ps[7]=plus(ps.get(7,Z),(Q(1,2),Q(0)));ps[-7]=plus(ps.get(-7,Z),(Q(1,2),Q(0)))
for k,v in conv(r,{1:(Q(0),Q(-1,2)),-1:(Q(0),Q(1,2))}).items():ps[k]=plus(ps.get(k,Z),scl(v,Q(1,100)))
c={(0,k):v for k,v in ps.items()};a0=(Q(-3,5),Q(4,5))
for b,v in r.items():
 for a in (-1,1):c[a,b]=scl(mul(v,a0 if a==-1 else co(a0)),Q(-1 if b%2 else 1,200))
ck(c[-1,-1]==scl(a0,Q(-1,400)) and c[1,-1]==scl(co(a0),Q(-1,400)) and c[1,0]==scl(co(a0),Q(1,200)),'native shifted mixed coefficient')
ck(c[0,1]==(Q(1,20),Q(-1,200)) and c[0,2]==(Q(0),Q(-1,400)) and c[0,7]==(Q(9,20),Q(0)),'native odd position coefficient')
ck(plus(c[-1,-1],c[1,-1])==(Q(3,1000),Q(0)),'transformed mixed exact real sum')
# Position equality-block separation exact rational unit circles using dense rational parametrization
r1=(Q(99,101),Q(20,101));z0=co(r1); phases={1:r1,2:(Q(-1),Q(0)),7:E}
def power(a,n):
 x=E
 for _ in range(n):x=mul(x,a)
 return x
def unit(s):return(Q(1-s*s,1+s*s),Q(2*s,1+s*s))
pts=[unit(Q(a,b)) for a,b in product(range(-10,11),range(1,11))]+[(-Q(1),Q(0)),z0]
for _ in range(2000):
 u,z=rng.choice(pts),rng.choice(pts); vals=[]
 for j in (1,2,7):vals.append(norm2(sm(power(u,k) for k in range(j)))*norm2(sub(E,mul(phases[j],power(z,j)))))
 ck(max(vals[:1] if fl=='--bad-position' else vals)>=Q(1,10000),'equal-offset position separation')
ck(norm2(sub(E,power(z0,7)))>1,'seventh mode exact separation')
# Exact conservative analytic slack bounds (rational e>2.7, pi<22/7).
e=Q(27,10);p=Q(22,7);h=Q(1,50)
ck(Q(7,4)/(e*h)<33,'bare scaled derivation radius bound')
ck(p/(2*(e*h)**2)<600,'scaled commutator radius bound')
ck(2*p/(e*Q(1,20)**2)<1000,'first long average radius bound')
ck(2*p/(e*Q(2,100)*Q(4,100))<3000,'second long average radius bound')
for ex,k in ((108,11),(94,3),(93,2)):
 ck(Q(1,50)*Q(1,10**(2*ex))>=Q(1,10**(2*ex+2)),'coercivity to norm loss')
print(dict(sorted(C.items())),'total',sum(C.values()))
