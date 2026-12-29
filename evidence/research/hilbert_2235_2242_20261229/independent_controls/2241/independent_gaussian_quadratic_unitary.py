"""Exact shared-index Weingarten contraction and centered dense/sparse Hermitian test moments."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import permutations, product
from collections import Counter
import sympy as sp
import math,json
Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
def inv(p):return tuple(p.index(i)for i in range(len(p)))
def comp(p,q):return tuple(p[x]for x in q)
def cyc(p):
    seen=set();o=[]
    for i in range(len(p)):
        if i not in seen:
            j=i;ell=0
            while j not in seen:seen.add(j);ell+=1;j=p[j]
            o.append(ell)
    return tuple(sorted(o,reverse=True))
r=4;per=list(permutations(range(4)));unit=per[0];types=((1,1,1,1),(2,1,1),(2,2),(3,1),(4,))
parts=((4,),(3,1),(2,2),(2,1,1),(1,1,1,1))
chars=((1,1,1,1,1),(3,1,-1,0,-1),(2,0,2,-1,0),(3,-1,-1,0,1),(1,-1,1,1,-1))
N=sp.symbols('N',integer=True,positive=True)
def cha(k):
    return sp.factor(sum(row[0]*row[k]/(24*sp.prod(N+j-i for i,b in enumerate(part) for j in range(b)))for part,row in zip(parts,chars)))
W={t:cha(k)for k,t in enumerate(types)}
# Verify the full Gram inverse, independently of the contractions extracted below.
for q in per:
 v=sum(N**len(cyc(p))*W[cyc(comp(inv(p),q))]for p in per)
 ck(sp.cancel(v)==(1 if q==unit else 0),'all-permutation-symbolic-full-Gram-Weingarten-inverse')
def partitions(n):
 a=[0]
 def go(i):
    if i==n:yield tuple(a);return
    for v in range(max(a)+2):
       a.append(v);yield from go(i+1);a.pop()
 yield from go(1)
def match(a,b):return [p for p in per if all(aa==b[j]for aa,j in zip(a,p))]
c=Counter();four=None
for ind in partitions(4):
 i,j,k,l=ind
 hol=((i,j),(j,i),(k,l),(l,k));ant=((k,j),(j,k),(i,l),(l,i))
 ar,ac=zip(*hol);br,bc=zip(*ant);matches=Counter(cyc(comp(inv(p),q))for p in match(ar,br)for q in match(ac,bc))
 m=len(set(ind))
 for ty,f in matches.items():c[m,ty]+=f
 if m==4:four=matches
ck(four=={(2,2):1},'all-distinct-index-relative-permutation-length-two')
ex=sp.factor(sum(n*sp.prod(N-j for j in range(m))*W[t]for (m,t),n in c.items()))
ck(sp.limit(N*ex,N,sp.oo)>0 and sp.limit(N*ex,N,sp.oo)<sp.oo,'exact-positive-asymptotic-Schatten-fourth-constant')
for n in (4,5,7,9,17,41,169,1681):
 val=ex.subs(N,n)
 ck(0<val<10/sp.Integer(n),'entire-collision-exact-normalized-Schur-contraction')
# Independent short derivation for k=2, arbitrary complex Hermitian matrices:
# Haar E|Xi|^4=2N/(N+1), E|Xi|²|Xj|²=N²/(N²-1) i != j; phase invariance kills all charge imbalances.
for n in (4,7,11,17,41,83):
 for typ in range(5):
    A=sp.zeros(n)
    if typ==0:A=sp.eye(n)
    if typ==1:A=sp.diag(*[(-1)**i*(i+1)for i in range(n)])
    if typ==2:A=sp.ones(n)
    if typ==3:
      for i in range(n):
       for j in range(i,n):
        A[i,j]=((i+2*j+1)%5)-2+(sp.I*((j-i)%3)if i!=j else 0);A[j,i]=sp.conjugate(A[i,j])
    if typ==4:A[0,1]=sp.I;A[1,0]=-sp.I
    tr=sp.trace(A);diag=sum(A[i,i]**2 for i in range(n));fro=sp.trace(A*A);o=fro-diag
    if not fro:continue
    D=sp.Rational(2*n,n+1);C=sp.Rational(n*n,n*n-1)
    hv=D*diag+C*(tr**2-diag+o)-tr**2;gv=fro
    ck(abs(hv-gv)<=sp.Rational(4,n)*fro,'full-centered-Hermitian-variance-no-rank-or-trace-payment')
print(json.dumps(dict(sorted(Z.items()))|{'symbolic_E_tr_WWstar_square':str(ex),'leading_N_times_trace':str(sp.limit(N*ex,N,sp.oo))},indent=2))
