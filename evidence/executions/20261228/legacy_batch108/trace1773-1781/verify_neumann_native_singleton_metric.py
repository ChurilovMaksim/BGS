#!/usr/bin/env python3
"""Independent exact triangular-covariance, finite Weyl extraction and sign guards.
No import from the author's source, no network/checkout writes or native asymptotic inference.
Gaussian rationals are represented by pairs; projection identities checked as Laurent
polynomial identities before root-of-unity specialization.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product, permutations
from collections import defaultdict
from random import Random
Z=(Q(0),Q(0)); ONE=(Q(1),Q(0))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def neg(a):return(-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def norm2(a):return a[0]*a[0]+a[1]*a[1]
def sc(t,a):return(t*a[0],t*a[1])
def div(a,b):return sc(1/norm2(b),mul(a,conj(b)))
def plus(*fs):
 c=defaultdict(lambda:Z)
 for f in fs:
  for k,v in f.items():c[k]=add(c[k],v)
 return{k:v for k,v in c.items() if v!=Z}
def conv(a,b):
 c=defaultdict(lambda:Z)
 for k,x in a.items():
  for l,y in b.items():
   t=tuple(u+v for u,v in zip(k,l));c[t]=add(c[t],mul(x,y))
 return{k:v for k,v in c.items() if v!=Z}
def scale(f,c):return{k:mul(v,c) for k,v in f.items()}
def cos(k,l=0):return{(k,l):(Q(1,2),0),(-k,-l):(Q(1,2),0)}
def sin(k,l=0):return{(k,l):(0,Q(-1,2)),(-k,-l):(0,Q(1,2))}
def native():
 one={(0,0):ONE}
 r=conv(plus(one,scale(cos(7),(-1,0))),plus(one,cos(1)))
 phase=plus(scale(cos(0,1),(Q(-3,5),0)),scale(sin(0,1),(Q(4,5),0)))
 raw=plus(cos(7),scale(r,(Q(1,10),0)),scale(conv(r,sin(1)),(Q(1,100),0)),scale(conv(r,phase),(Q(1,100),0)),scale(one,(Q(-1,10),0)))
 return{v:sc((-1)**((v[0]*v[1])%2),a) for v,a in raw.items()}
def parity(v):return(v[0]%2,v[1]%2)
def det(v,w):return v[0]*w[1]-v[1]*w[0]
def negv(v):return(-v[0],-v[1])
def get(f,k):return f.get(k,Z)
def nl(p):return sum(norm2(x) for x in p.values())
def dist2(g,h):return sum(norm2(sub(g[k],h[k])) for k in g)
def features(g):
 j={('E',*v):a for v,a in g.items() if parity(v)==(0,0)}
 for v,w in product(g,repeat=2):
  if parity(v)!=parity(w):continue
  k,l=v[0]+w[0],v[1]+w[1]
  p=mul(g[v],g[w])
  if l==2:
   for z,c in [('R',v[1]*w[1]),('S',v[0]*w[0])]:
    key=(z,k);j[key]=add(get(j,key),sc(c,p))
  if l==0:
   key=('Q',k);j[key]=add(get(j,key),sc(v[0]*w[0],p))
 return j
def independent_signed(g,signs):
 m={(0,0):1,(1,0):signs[0],(0,1):signs[1],(1,1):signs[2]}
 return{v:sc(m[parity(v)],a) for v,a in g.items()}
def poly_add(a,b):
 r=defaultdict(int,a)
 for k,v in b.items():r[k]+=v
 return {k:v for k,v in r.items() if v}
def poly_mul(a,b):
 r=defaultdict(int)
 for k,v in a.items():
  for l,w in b.items():r[k+l]+=v*w
 return{k:v for k,v in r.items() if v}
def S(a):return {a:1,-a:-1} if a else {}
def C(a):return {a:1,-a:1} if a else {0:2}
def verify_gauge():
 nchecks=0
 # Verify mod-N ordinary gauge against raw phase as integer exponents of exp(pi i/N).
 for N in (41,101,1681):
  H=(N+1)//2
  for v,w in product(((-3*N-1,2*N+3),(5,7),(-4,-7),(N+8,-N-1),(0,0),(1,0),(0,1)),repeat=2):
   sig=det(v,w);u=(v[0]+w[0],v[1]+w[1])
   ex=-2*H*sig+N*(v[0]*v[1]+w[0]*w[1]-u[0]*u[1])
   assert (ex+sig)%(2*N)==0
   nchecks+=1
 return nchecks
def verify_probe(g):
 nchecks=0
 for v,w in product(g,repeat=2):
  for d in ((1,0),(0,1)):
   a,b,c=det(w,d),det(v,d),det(v,w)
   # Identity for the sum of two ordered products before specialization,
   # S(k) = 2i sin(k theta), C(k) = 2 cos(k theta).
   lhs=poly_add(poly_mul(S(a),S(b+c)),poly_mul(S(-a),S(-b+c)))
   rhs=poly_mul(poly_mul(S(a),S(b)),C(c))
   assert lhs==rhs
   nchecks+=1
 for v in g:
  for d in ((1,0),(0,1)):
   assert poly_add(S(det(v,d)),S(det(v,negv(d))))=={}
 return nchecks
def hopping(j,f,l=1):
 return {v[0]:a for v,a in j.items() if v[1]==l and v[0]%2==f}
def reconstruct(h,J):
 f=hopping(h,0);q=hopping(h,1)
 # Once leading signs selected, exact triangular recovery from ideal covariance coefficients.
 u={8:f[8]};v={7:q[7]}
 assert mul(u[8],u[8])==J['R',16]
 assert mul(v[7],v[7])==sub(J['S',14],sc(48,J['R',14]))
 u[6]=div(sub(J['R',14],mul(v[7],v[7])),sc(2,u[8]))
 assert u[6]==get(f,6)
 for k in (12,10,8,6,4,2,0):
  knownR=Z;knownS=Z
  for a in (u,v):
   for j,l in product(a,repeat=2):
    if j+l==k:
     b=mul(a[j],a[l]);knownR=add(knownR,b);knownS=add(knownS,sc(j*l,b))
  U=sub(get(J,('R',k)),knownR);V=sub(get(J,('S',k)),knownS)
  A=8*(k-8);B=7*(k-7)
  u[k-8]=div(sub(V,sc(B,U)),sc(2*(A-B),u[8]))
  v[k-7]=div(sub(sc(A,U),V),sc(2*(A-B),v[7]))
  assert u[k-8]==get(f,k-8)
  assert v[k-7]==get(q,k-7)
 assert all(get(u,k)==x for k,x in f.items()) and all(get(v,k)==x for k,x in q.items())
 return 7
def verify_covariance(g):
 rng=Random(91803);J=features(g);nrec=0;fixtures=0
 for signs in product((-1,1),repeat=3):
  target=independent_signed(g,signs)
  assert features(target)==J
  for _ in range(10):
   h=dict(target)
   # Both real and imaginary perturbations, exact Hermitian constraint.
   eps=Q(1,10**50)
   for v in g:
    if v<negv(v):
     delta=(rng.randint(-10,10)*eps,rng.randint(-10,10)*eps)
     h[v]=add(h[v],delta);h[negv(v)]=conj(h[v])
   jh=features(h)
   eta2=max(norm2(sub(get(jh,k),get(J,k))) for k in set(jh)|set(J))
   assert eta2<Q(1,10**82)
   assert min(dist2(h,independent_signed(g,s)) for s in product((-1,1),repeat=3))<=10**102*eta2
   assert dist2(h,target)==min(dist2(h,independent_signed(g,s)) for s in product((-1,1),repeat=3))
   nrec+=reconstruct(h,jh);fixtures+=1
 return fixtures,nrec
def verify_mahler():
 rng=Random(7136)
 n=0
 for _ in range(75):
  a={(k,):(Q(rng.randint(-5,5)),Q(rng.randint(-5,5))) for k in range(rng.randint(1,19))}
  b={(k,):(Q(rng.randint(-5,5)),Q(rng.randint(-5,5))) for k in range(rng.randint(1,19))}
  assert nl(conv(a,b))*2**72>=nl(a)*nl(b)
  n+=1
 return n
def guards(g):
 assert len(g)==32 and all(g[negv(v)]==conj(a) for v,a in g.items())
 assert all(norm2(c)<=Q(1,200)**2 for v,c in g.items() if v[1]==1)
 assert norm2(g[(8,1)])==Q(1,800)**2 and norm2(g[(7,1)])==Q(1,400)**2
 assert g[(7,0)][0]==Q(9,20)
 words={t for t in product(g,repeat=3) if tuple(map(sum,zip(*t)))==(24,2) and all(t%2==0 for t in map(sum,zip(*(parity(v) for v in t))))}
 cross=set(permutations(((9,0),(8,1),(7,1))))
 even=set(permutations(((8,0),(8,1),(8,1))))
 assert words==cross|even and len(words)==9
 for r in (1,2):
  assert not any(tuple(map(sum,zip(*t)))==(24,2) for t in product(g,repeat=r))
 ds=[]
 for t in words:
  p=(0,4)
  for v in t:
   ds.append(det(v,p));p=(p[0]+v[0],p[1]+v[1])
   assert 0<ds[-1]<=54
 assert all(norm2(g[v])<=Q(1,20)**2 for t in words for v in t)
 C=700;L=M=10;tau=Q(1,10**80)
 E=Q(57,10)*(C**3*M*M*tau+20*M*L**6*Q(1,10**80))
 assert E<Q(2,10**69)
 assert Q(1,10**86)+20*E<Q(5,10**68)
 assert 50000*40000**7<10**37
 assert Q(50)+Q(31075,1000)<20000*Q(3,800)*2
 assert Q(65)+Q(352,10)<20000*Q(3,400)*2
 assert 64001+48*10**37<5*10**38
 assert 7*(5*10**38)<4*10**39
 assert Q(2**36,3)*4*10**39<10**50
 assert Q(9,6)*(7*54)**3*3*Q(51,1000)**2<10**6
 assert 4*(C*M)**4*tau<Q(1,80000)
 return len(words),min(ds),max(ds)
if __name__=='__main__':
 g=native()
 print('raw/ordinary gauge exponent checks:',verify_gauge())
 print('symbolic second-order Weyl sine Laurent identities:',verify_probe(g))
 print('exact Hermitian perturbation/sign fixtures, triangular inversion steps:',verify_covariance(g))
 print('exact complex polynomial product controls:',verify_mahler())
 print('unique cubic words, determinant extrema, exact rational constant guards:',guards(g))
