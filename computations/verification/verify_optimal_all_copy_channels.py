"""Finite stable Gaussian-central grammar, exact extremal Laguerre dual
pairings, rigorous two-threshold brackets, native norm-room and Laurent tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools, math, collections, json, random
import numpy as np
from sympy import Matrix
ct=collections.Counter();rg=random.Random(2869)
def parts(n,k,prefix):
 if k==1:yield (n,)+prefix
 else:
    for t in range(n//k+1):yield from parts(n-k*t,k-1,(t,)+prefix)
def vals(s):
 out=[]
 for w in range(s+1):
    v=list(parts(w,s,()))
    out+=list(itertools.product(v,repeat=2))
 return out
def gm(a,b):
 if a!=b:return 0
 return math.prod((j+1)**e*math.factorial(e) for j,e in enumerate(a))
def inner(u,v):
 a,b=u;c,d=v
 return gm(tuple(x+y for x,y in zip(b,c)),tuple(x+y for x,y in zip(a,d)))
for s in range(1,10):
 k=list(range(s+1));co=[(-1)**(s-j)*math.factorial(s)*math.comb(s,j)//math.factorial(j) for j in k]
 assert co[-1]==1 and all(sum(co[j]*math.factorial(j+h) for j in k)==0 for h in range(s))
 assert sum(co[j]*co[h]*math.factorial(j+h) for j in k for h in k)==math.factorial(s)**2
 v=vals(s);lead=0;blocks=collections.defaultdict(list)
 for a,b in v:
    pure=(sum(a)+sum(b)==2*s)
    assert pure==(a[0]==b[0]==s)
    lead+=pure
    p=0 if a!=b else sum(co[j]*math.factorial(j+a[0]) for j in k)*math.prod((h+1)**t*math.factorial(t) for h,t in enumerate(a) if h)
    assert p==(math.factorial(s)**2 if pure else 0)
    blocks[tuple(x-y for x,y in zip(a,b))].append((a,b)); ct['exact_Gaussian_central_signature_pairings']+=1
 assert lead==1
 if s<=6:
    for b in blocks.values():
      if len(b)>9:b=rg.sample(b,9)
      assert Matrix([[inner(x,y) for y in b] for x in b]).det()>0;ct['exact_stable_Gram_block_minors']+=1
# Exact interval bounds for log x (x in (0,1)); atanh odd power remainder.
def logs(x):
 z=(x-1)/(x+1);n=130
 if not -1<z<0:raise ValueError(x)
 h=2*sum(z**(2*k+1)/(2*k+1) for k in range(n))
 tail=2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z))
 return h-tail,h
v0=Q('0.14690768667020');v1=Q('0.14690768667021')
def check(v):
 u=v+Q(1,2);ul,uh=logs(u);vl,vh=logs(v)
 return u*ul-v*vh,u*uh-v*vl
assert check(v0)[1]<0<check(v1)[0]
u0=v0+Q(1,2);u1=v1+Q(1,2)
al,ah=-logs(u1)[1],-logs(u0)[0];bl,bh=-logs(v1)[1],-logs(v0)[0]
lo=2*al*u0*(bl-ah);hi=2*ah*u1*(bh-al)
assert Q('1.19707906190')<1/hi<1/lo<Q('1.19707906191')
assert Q('.43555167368')<al<=ah<Q('.43555167370') and Q('1.91795087129')<bl<=bh<Q('1.91795087132')
# Inclusion-exclusion reduction of symmetric Laurent monomials with repeated-
# index zero powers. Formally compare integer coefficients in Z[C_17].
def setparts(n):
 if n==0:yield ()
 else:
    for b in setparts(n-1):
     yield b+((n-1,),)
     for j in range(len(b)):yield b[:j]+(b[j]+(n-1,),)+b[j+1:]
def conv(a,b,M):
 c=collections.Counter()
 for i,x in a.items():
  for j,y in b.items():c[(i+j)%M]+=x*y
 return c
for ex in ((1,-1),(2,-2),(1,1,-2),(1,1,-1,-1),(3,-1,-2),(1,2,-1,-2),(1,1,1,-1,-2)):
 for rep in range(6):
    M=17;z=[rg.randrange(M) for i in range(7)];h=len(ex)
    raw=collections.Counter(sum(ex[j]*z[i] for j,i in enumerate(t))%M for t in itertools.permutations(range(7),h))
    red=collections.Counter()
    for b in setparts(h):
     cur=collections.Counter({0:1});fac=1
     for B in b:
      k=sum(ex[j] for j in B);fac*=(-1)**(len(B)-1)*math.factorial(len(B)-1)
      cur=conv(cur,collections.Counter(k*x%M for x in z),M)
     for i,v in cur.items():red[i]+=v*fac
    assert raw==red;ct['exact_cyclic_Laurent_reductions']+=1
# Numerical Casimir energy C <= h^2 N on actual tensor insertions.
rr=np.random.default_rng(21654)
for N,s in ((2,1),(3,1),(4,1),(2,2),(3,2),(2,3),(3,3),(2,4)):
 basis=[]
 for j in range(N):
    x=np.zeros((N,N),complex);x[j,j]=1j;basis.append(x)
    for k in range(j+1,N):
      x=np.zeros((N,N),complex);x[j,k]=1/math.sqrt(2);x[k,j]=-x[j,k];basis.append(x)
      x=np.zeros((N,N),complex);x[j,k]=x[k,j]=1j/math.sqrt(2);basis.append(x)
 assert np.linalg.norm(sum(x.conj().T@x for x in basis)-N*np.eye(N))<1e-14
 h=2*s;sh=(N,)*h
 for _ in range(8):
    z=rr.normal(size=sh)+1j*rr.normal(size=sh);z/=np.linalg.norm(z)
    energy=0.
    for x in basis:
     y=sum(np.moveaxis(np.tensordot(x if i<s else x.conj(),z,axes=(1,i)),0,i) for i in range(h))
     energy+=np.linalg.norm(y)**2
    assert 0<energy<=h*h*N+1e-13;ct['tensor_Casimir_energy_controls']+=1
print(json.dumps(dict(status='PASS',certified_degree_two_cap='1.19707906190 < 1/m_2,1 < 1.19707906191',**ct),sort_keys=True))
