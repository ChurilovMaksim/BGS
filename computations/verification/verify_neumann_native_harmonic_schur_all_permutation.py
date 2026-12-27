#!/usr/bin/env python3
"""Finite exact independent controls for Schur auxiliary harmonic transfer.
Synthetic finite U(N) Haar and S3 checks; not a physical spectral simulation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import permutations,product
from collections import defaultdict
from fractions import Fraction as F
from math import comb,factorial
import sympy as sp

def inv(p):return tuple(p.index(i)for i in range(len(p)))
def compose(p,q):return tuple(p[q[i]]for i in range(len(p)))
def cycles(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i in seen:continue
  k=0;j=i
  while j not in seen:seen.add(j);k+=1;j=p[j]
  out.append(k)
 return out
def leng(p):return len(p)-len(cycles(p))
def cat(k):return comb(2*k,k)//(k+1)
def p0(p):
 z=1
 for n in cycles(p):z*=cat(n-1)
 return z

def matches(a,b):
 aa=defaultdict(list);bb=defaultdict(list)
 for i,x in enumerate(a):aa[x].append(i)
 for i,x in enumerate(b):bb[x].append(i)
 if set(aa)!=set(bb)or any(len(aa[x])!=len(bb[x])for x in aa):return []
 out=[];keys=list(aa)
 for choices in product(*(permutations(bb[x])for x in keys)):
  p=[0]*len(a)
  for x,ls in zip(keys,choices):
   for i,j in zip(aa[x],ls):p[i]=j
  out.append(tuple(p))
 return out

# Exhaustive arbitrary repeated auxiliary labels, original distinct matched rows.
labelcases=valid=distancecases=0
for r in range(1,5):
 for d in range(1,min(2,r)+1):
  R=r+d
  for neg in permutations(range(r)):
   alpha=tuple(neg.index(i)for i in range(r));pad=alpha+tuple(range(r,R))
   for aux in product(range(r+1),repeat=2*d):
    a=tuple(range(r))+aux[:d];b=neg+aux[d:];ms=matches(a,b);labelcases+=1
    assert len(ms)<=R**(4*d)
    for sigma in ms:
     assert sum(sigma[i]!=pad[i]for i in range(r))<=d
     assert sum(sigma[i]!=pad[i]for i in range(R))<=2*d
     assert leng(compose(inv(pad),sigma))<=2*d
     valid+=1
     # Independently vary a fixed compatible column choice on a different
     # original permutation (reverse original label ordering).
     colneg=tuple(reversed(range(r)));zeta=tuple(colneg.index(i)for i in range(r));zhat=zeta+tuple(range(r,R));pi=compose(inv(pad),zhat)
     for theta in matches(tuple(range(r))+aux[d:],colneg+aux[:d]):
      pt=compose(inv(sigma),theta);assert leng(pt)>=leng(pi)-4*d
      assert p0(pt)<=R**(32*d)*p0(pi)
      distancecases+=1
# Exact single-transposition Catalan ratio all permutations through R=7.
catchecks=0
for R in range(2,8):
 for p in permutations(range(R)):
  a=p0(p)
  for i in range(R):
   for j in range(i+1,R):
    q=list(p);q[i],q[j]=q[j],q[i];b=p0(tuple(q))
    assert b<=16*R**4*a and a<=16*R**4*b
    assert abs(leng(p)-leng(tuple(q)))==1
    catchecks+=1
print('auxiliary label cases',labelcases,'compatible permutation checks',valid,'paired distance/Catalan checks',distancecases,'single-transposition exact checks',catchecks)

# Compact finite nonabelian Schur multiplicity guard, exact rational S3 standard
# representation in the zero-sum subspace of its 3D permutation module.
P=sp.eye(3)-sp.ones(3)/3
Ps=[sp.Matrix(3,3,lambda i,j:int(i==perm[j]))for perm in permutations(range(3))]
V=Ps[3];target=sp.diag(P,P,P,P,sp.zeros(1));actual=sp.diag(V,V,V,V,sp.ones(1))*target
for m in (1,2,5):
 B=sp.diag(*([sp.Rational(2,m)*V*P]*m));K=sp.zeros(13)
 for U in Ps:
  aux=sp.diag(*([U]*m));b=sp.trace(B*aux.T)
  K+=sp.diag(U,U,U,U,sp.ones(1))*b/6
 assert K==actual
print('S3 Schur multiplicity exact cases',3)

# Actual U(3) Haar formula at R=3: synthetic deterministic permutation V,
# r=2,d=1 harmonic image. H_1 is the traceless adjoint representation,
# dimension N²−1 with multiplicity one. Compare exact matrix of (10) in
# all 81x81 product basis entries with direct Bell image projection.
N=3;r=2;R=3
ix2=list(product(range(N),repeat=2));idx2={x:i for i,x in enumerate(ix2)}
ix4=list(product(range(N),repeat=4));idx4={x:i for i,x in enumerate(ix4)}
omega=sp.Matrix([int(a==b)for a,b in ix2]);PH=sp.eye(N*N)-omega*omega.T/N
basis=[]
for i,j in ix2:
 if i!=j:
  x=sp.zeros(N*N,1);x[idx2[(i,j)]]=1;basis.append(x)
for i in range(N-1):
 x=sp.zeros(N*N,1);x[idx2[(i,i)]]=1;x[idx2[(N-1,N-1)]]=-1;basis.append(x)
Es=[]
for i,j in product(range(2),repeat=2):
 for x in basis:
  y=sp.zeros(N**4,1)
  for a,b in ix2:
   c=x[idx2[(a,b)]]
   if not c:continue
   for z in range(N):
    L=[None,None];Rr=[None,None];L[i]=z;L[1-i]=a;Rr[j]=z;Rr[1-j]=b
    y[idx4[tuple(L+Rr)]]+=c
  Es.append(y)
E=sp.Matrix.hstack(*Es);pivs=E.rref()[1];E=E[:,list(pivs)];PW=E*(E.T*E).inv()*E.T
assert PW*PW==PW and PW.T==PW
# V is a cyclic permutation on H; its balanced real representation is the
# same simultaneous permutation of every slot.
perm=(1,2,0)
rho1=sp.Matrix(N*N,N*N,lambda i,j:int(ix2[i]==tuple(perm[k]for k in ix2[j])))
rho2=sp.Matrix(N**4,N**4,lambda i,j:int(ix4[i]==tuple(perm[k]for k in ix4[j])))
B=(N*N-1)*rho1*PH;A=rho2*PW
# Gram inverse in ordinary Haar Wg convention at degree 3.
perms=list(permutations(range(3)));peridx={p:i for i,p in enumerate(perms)}
G=sp.Matrix(len(perms),len(perms),lambda i,j:N**len(cycles(compose(inv(perms[i]),perms[j]))));WG=G.inv();identity=peridx[(0,1,2)]
wg={p:F(WG[identity,i])for i,p in enumerate(perms)}
Bterms=[(ix2[i],ix2[j],F(B[i,j]))for i in range(N*N)for j in range(N*N)if B[i,j]]
cache={}
def mlist(a,b):
 key=(a,b)
 if key not in cache:cache[key]=matches(a,b)
 return cache[key]
def haar(ra,rb,ca,cb):
 return sum((wg[compose(inv(s),t)]for s in mlist(ra,rb)for t in mlist(ca,cb)),F(0))
native=0;deep=0
for i,a in enumerate(ix4):
 for j,b in enumerate(ix4):
  h=F(0)
  for (x,y),(u,v),c in Bterms:
   # conjugate auxiliary coefficient rho_1(U)_(x,y),(u,v):
   # + row y / col v, - row x / col u.
   h+=c*haar(a[:2]+(y,),a[2:]+(x,),b[:2]+(v,),b[2:]+(u,))
  assert h==F(A[i,j]),(i,j,h,A[i,j])
  native+=1
  if len(set(a[:2]))==len(set(a[2:]))==len(set(b[:2]))==len(set(b[2:]))==2 and set(a[:2])==set(a[2:]) and set(b[:2])==set(b[2:]):deep+=1
print('exact U(3) auxiliary Haar vs Bell projection entries',native,'matched distinct',deep,'harmonic image rank',len(pivs))
# Rational raw gauge corridor exponent example.
g,u,delta=F(1,7),F(1,25),F(1,30)
assert delta<u and u+F(18,5)*g<F(3,5) and u+2*g<F(1,2) and u+3*g<F(1,2) and u+F(7,2)*g<F(5,8)
assert 43+4+2==49
print('exact exponent and mass guards PASS')
