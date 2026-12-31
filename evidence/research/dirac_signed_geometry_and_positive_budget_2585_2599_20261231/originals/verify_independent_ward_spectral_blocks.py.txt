"""Independent compression determinants -> exact supports -> connected cumulants."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from fractions import Fraction as F
from math import comb,exp,cos,cosh,pi,ceil
from cmath import exp as cexp
import json

D=7
def one():return [F(1)]+[F(0)]*D
def add(a,b,s=1):return [x+s*y for x,y in zip(a,b)]
def mul(a,b):return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(D+1)]
def ratio(a,b):
 c=[]
 for i in range(D+1):c.append(a[i]-sum(b[k]*c[i-k] for k in range(1,i+1)))
 assert b[0]==1 and mul(c,b)==a;return c

def detcoeff(W,S,t):
 p=one();
 for k in range(1,len(S)+1):
  for I in combinations(S,k):
   v=sum((-1)**sum(o[i]>o[j] for i in range(k) for j in range(i+1,k))*prod_(W[I[i]][I[o[i]]] for i in range(k)) for o in permutations(range(k)));p[k]+=(-t)**k*v
 return p

def prod_(l):
 v=1
 for z in l:v*=z
 return v

def decomp(S):
 if not S: yield ();return
 x=min(S)
 for sub in subs(S-{x}):
  I=sub|{x}
  for p in decomp(S-I):yield (I,)+p

def subs(S):return [frozenset(c) for k in range(len(S)+1) for c in combinations(sorted(S),k)]

def graph():
 count=part_count=0;z=[F(0)]*(D+1)
 for ks in ((2,2),(2,3),(2,2,2)):
  n=sum(ks); full=frozenset(range(n));bl=[];b=0
  for k in ks:bl.append(frozenset(range(b,b+k)));b+=k
  W=[[F(0) if not any(i in b and j in b for b in bl) else F((-1)**(i+2*j)*(1+(3*i+5*j)%7),13) for j in range(n)] for i in range(n)]; pieces={}; connected={};rat={}
  for S in subs(full):
   rat[S]=ratio(detcoeff(W,sorted(S),F(4,5)),detcoeff(W,sorted(S),F(2,3)));pieces[S]=rat[S][:]
   for T in subs(S):
    if T!=S: pieces[S]=add(pieces[S],pieces[T],-1)
   if not S:continue
   connected[S]=pieces[S][:]
   for partition in decomp(S):
    if len(partition)>1:
     p=one()
     for I in partition:p=mul(p,connected[I]);
     connected[S]=add(connected[S],p,-1);part_count+=1
   if not any(S<=b for b in bl):assert connected[S]==z
  direct=one()
  for b in bl:direct=mul(direct,add(one(),connected[b]))
  ie=z[:]
  for S in subs(full):
   for p in decomp(S):
    if any(I in bl for I in p):continue
    w=rat[full-S][:]
    for I in p:w=mul(w,connected[I]);
    ie=add(ie,w,(-1)**len(p))
  assert all(ie[i]==direct[i] for i in range(D+1));count+=len(rat)
 return dict(independent_compression_ratios=count,nontrivial_vertex_partitions=part_count,matched_complete_allblock_degrees=(D+1)*3)

def winding():
 closure=proper=bad=0; residual=0
 for k in (2,3,4,5):
  for m in range(1,8):
   for ds in product(range(k),repeat=m):
    if sum(ds)%k:continue
    h=sum(d!=1 for d in ds);path=[0]
    for d in ds:path.append((path[-1]+d)%k)
    closure+=1;proper+=len(set(path))<k
    if len(set(path))<k:assert h>=1 and m<=k*h
    assert abs(sum(ds)-m)<=k*h
  for h in range(1,5):
   for disc in product([i for i in range(k) if i!=1],repeat=h):
    n=sum(not ((m-h+sum(disc))%k) for m in range(h,k*h+1));assert n<=h+1;residual+=1
 return dict(actual_closed_words=closure,proper_support_words=proper,admissible_length_congruences=residual)

def pin():
 a,b=.72,1.31;cases=0
 for G,s in ((3,2),(5,3),(11,4),(5,13),(13,19)):
  N=G*s;A=exp(-(a+b)/N);C=exp(-(b-a)/N)
  for t in (0,.173,.317,.499,.813):
   z=cexp(2j*pi*t);det=exp(-2*a)*abs(prod_(((1-C*z*cexp(2j*pi*j/G))/(1-A*z*cexp(2j*pi*j/G)))**s for j in range(G)))**2;c=cos(2*pi*t*G);fold=((cosh((b-a)/s)-c)/(cosh((b+a)/s)-c))**s
   assert abs(det-fold)<8e-12;cases+=1
 return dict(repeated_clock_exact_pin_double_checks=cases)
if __name__=='__main__':print(json.dumps(dict(graph(),**winding(),**pin()),sort_keys=True))
