#!/usr/bin/env python3
"""Independent finite tests of the new weighted-completion F8 extension only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import Counter
from random import Random
from math import factorial,isqrt
from itertools import product
p=41
def lift_sqrt(s):
 root=17;q=41
 for _ in range(1,s):
  root=next(root+k*q for k in range(41) if ((root+k*q)**2-2)%(41*q)==0);q*=41
 return root
def val(x,p,s):
 x%=p**s
 if not x:return s
 k=0
 while x%p==0:x//=p;k+=1
 return k
def sqrt_up(x,D=10**100):
 q=x*D**2
 return F(isqrt(q.numerator//q.denominator)+1,D)
def halfsplit_exact():
 r=Random(3441);n=deg=alias=0
 for s in range(2,14):
  q=p**s;t=s//2;k=s-t;pk=p**k;pt=p**t;P=5*p**(s-1)
  mu=(3+2*lift_sqrt(s))%q
  g=pow(mu,5*p**(k-1),q);assert (g-1)%pk==0
  alpha=(g-1)//pk%pt;assert alpha%p
  for _ in range(100):
   j0=r.randrange(P);base=pow(mu,j0,q);dx=r.randrange(pt)
   u=(base+pk*dx)%q
   a=dx*pow(base,-1,pt)*pow(alpha,-1,pt)%pt
   h=r.randrange(P);A=r.randrange(q);B=r.randrange(q)
   dh=5*p**(k-1)*a
   assert pow(mu,j0+dh,q)==u
   # Compare full native additive and character phase ratio, with common denominator q:
   char=pk*h*a
   actual=(A*(u-base)+B*(pow(u,-1,q)-pow(base,-1,q))+char)%q
   ctr=h*pow(alpha,-1,pt)
   lin=pk*dx*(A-B*pow(base,-1,q)**2+ctr*pow(base,-1,q))%q
   assert actual==lin
   n+=1;alias+=(base+pk*dx)>=q
   deg+=actual==0
 return n,alias,deg
def discriminants_and_harmonic():
 rng=Random(1127); cases=counts=harm=0
 for j in [1,2,3]:
  q=p**j;d=p**((j+1)//2)
  sqs=[h*h%q for h in range(q)]
  for z in [0,1,2,p,p*p]+[(p**v*rng.randrange(1,p)**2)%q for v in range(j) for _ in range(5)]:
   D=z%q
   roots=[h for h,z0 in enumerate(sqs) if z0==D]
   assert len({h%d for h in roots})<=2
   vv=val(D,p,j)
   if vv<j and vv%2:assert not roots
   if vv==j:assert len(roots)==p**(j//2)
   cases+=1;counts+=len(roots)
 for P in [5,205,8405]:
  for L in [1,2,P//3,P+7]:
   for d in [1,5,41,205,1681]:
    C=Counter()
    for h in range(-(P-1)//2,(P-1)//2+1):
     W=F(1) if h==0 else min(F(1),F(P,2*L*abs(h)))
     C[h%d]+=W
    # In fact 2+log(2P) <= 2+bitlen(2P); use the latter as independent exact upper.
    cap=1+F(P,L*d)*(2+(2*P).bit_length())
    assert all(v<=cap for v in C.values())
    harm+=len(C)
 return cases,counts,harm
def additive_sums():
 runs=pairs=0
 for n in [1,2,3]:
  q=p**n;mu=(3+2*lift_sqrt(n))%q;P_n=5*p**(n-1)
  for L in sorted({min(P_n,3),min(P_n,5),min(P_n,17),min(P_n,75),min(P_n,250)}):
   U=[pow(mu,j,q) for j in range(L)];W={u:pow(u,-1,q) for u in U}
   C=Counter();seen={};layers=0
   for u,v in product(U,repeat=2):
    d=(u+v)%q;e=(W[u]+W[v])%q
    assert d%p
    C[d,e]+=1; pairs+=1
    r=min(val(u-v,p,n),n//2)
    layers+=p**r
    if (d,e) in seen:
     u0,v0=seen[d,e]
     r0=min(val(u0-v0,p,n),n//2)
     depth=p**(n-r0)
     assert (u-u0)%depth==0 or (u-v0)%depth==0
    else:seen[d,e]=(u,v)
   E=sum(x*x for x in C.values())
   # The directed 9n formula needs sqrt N<L; other fixtures are checked against the exact layer bound.
   layercap=L**2+L*sum(p**k for k in range(1,n//2+1))+2*L**2*F(p,5)*(n//2)
   assert layers<=layercap
   assert E<=2*L**2+F(2*p*L,5*q)*layers
   if L*L>q:
    assert layers<=9*n*L**2 and E<=2*L**2+F(148*n*L**3,q)
   runs+=1
 return runs,pairs
def final():
 L=10**42
 eta=F(943,10**6);mu=F(41,10**6)
 assert F(58,p**3)+F(17*41*5*p**20*160,L)<eta
 assert F(2*p**41,L*L)+F(148*41,L)<mu**4
 low=4-8*eta-2*F(184,100)*(1+F(2*p**22,p**34))-4*mu
 assert low>F(312,1000)
 lnlo=F(230258,100000);lnhi=F(230259,100000)
 def Taylor(x,k):return sum(x**j/factorial(j) for j in range(k+1))
 assert Taylor(lnlo,20)+lnlo**21/factorial(21)/(1-lnlo/22)<10
 assert Taylor(lnhi,18)>10
 assert Taylor(F(61,100)*lnlo,18)>4 # log10 4<.61
 ans=[]
 for n in range(34,42):
  N=p**n;beta=F(N,10**80);m0=F(5*N,4)
  c=F(46,1000) if n==34 else F(2000)/(beta**2*m0)
  assert c>0 and c<=F(46,1000) and beta<F(1,10**12)
  assert L<5*p**(n-1) and L*L>N
  part1=sqrt_up(F(200002,100000)*c/F(405,1000))
  part2=F(168,10)*L*beta**2*sqrt_up(c)
  up=(part1+part2)**2;assert up<F(228,1000)<low
  pref=F(34*10**8,c*beta**2)*N**4
  ex=c*beta**2*(m0-1)
  if n==34:
   assert pref<4*10**280
   assert ex>(516+F(28061,100))*lnhi
  else:
   assert pref==F(2125*10**3)*N**5 and pref<10**337
   assert ex>(531+337)*lnhi
  ans.append((n,float(c),float(up),516 if n==34 else 531))
 return float(low),ans
if __name__=="__main__":
 print("exact native additive/character half-split edges/wrap/zero phase:",halfsplit_exact())
 print("discriminant cases/roots/progression-weight fixtures:",discriminants_and_harmonic())
 print("restricted split additive sum-energy cases/pairs:",additive_sums())
 print("true lower and all-eight exact finite guards:",final())

