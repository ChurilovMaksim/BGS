"""Exact finite controls: 41-adic valuations, center kernel, cyclic-swap trace, repeat-block and half-lag fibers."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from random import Random
import json
rng=Random(892111)
I=(1,0,0,1);T=(3,2,4,3);Z=(0,0,0,0)
def mm(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def mod(a,n):return tuple(x%n for x in a)
def pw(a,k,n=None):
    s=I
    while k:
      if k%2:s=mm(s,a);s=s if n is None else mod(s,n)
      a=mm(a,a);a=a if n is None else mod(a,n);k//=2
    return s
def pol(a,k,n):
    s=Z;v=I
    for _ in range(k):
      s=mod(plus(s,v),n);v=mod(mm(v,a),n)
    return s
def det(a):return a[0]*a[3]-a[1]*a[2]
def mv(a,v):return (a[0]*v[0]+a[1]*v[1],a[2]*v[0]+a[3]*v[1])
def val(x):
    j=0
    while x%41==0:x//=41;j+=1
    return j
def pred(k,h):return val(k) if h%5==0 else (1+val(h)+val(k) if k%5==0 else 0)
assert tuple(x-y for x,y in zip(pw(T,5),I))==(3362,2378,4756,3362)
assert det((82,58,116,82))==-4
count={'matrix_valuation':0,'center_kernel':0,'random_kernel':0,'swap_trace':0,'repeat_block':0,'half_lag':0}
for _ in range(600):
    n=rng.randint(1,7); N=41**n
    k=rng.choice([2,3,4,5,6,10,15,41,82,205,410]);h=rng.randint(1,201)*41**rng.randint(0,4)
    if _%3==0:h*=5
    p=pol(pw(T,h,N*41),k,N*41);s=min(n,pred(k,h))
    if s<n:
      assert all(x%41**s==0 for x in p)
      assert det(tuple(x//41**s for x in p))%41!=0
    else:assert all(x%N==0 for x in p)
    count['matrix_valuation']+=1
    for z in [(rng.randrange(N),rng.randrange(N)),(41**(n-s)*rng.randrange(41**s),41**(n-s)*rng.randrange(41**s))]:
      assert all(x%N==0 for x in mv(p,z))==all(x%41**(n-s)==0 for x in z)
      count['random_kernel']+=1
for k in [2,3,4,5,6,10,41,82,205]:
  for h in [1,2,5,41,205]:
    p=pol(pw(T,h,41),k,41)
    z=[z for z in product(range(41),repeat=2) if all(x%41==0 for x in mv(p,z))]
    assert len(z)==41**(2*min(1,pred(k,h)));count['center_kernel']+=1
# Exact swap trace on a finite cyclic label analogue; arbitrary integer Q,
# same Q both sides, symmetric hard difference aperture.
def mult(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def ident(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def tr(A):return sum(A[i][i] for i in range(len(A)))
for _ in range(45):
    D=rng.choice([3,5,7]);G=rng.choice([{0},{0,1,D-1},set(range(D))]);basis=[x for x in product(range(D),repeat=2) if (x[1]-x[0])%D in G]
    ix={x:i for i,x in enumerate(basis)}
    Q=[[rng.randint(-2,2) for _ in range(D)] for i in range(D)]
    C=[[Q[a][x]*Q[b][y] for x,y in basis] for a,b in basis]
    p=[ix[(b,a)] for a,b in basis]
    plus_basis=[x for x in basis if x[0]<=x[1]];minus_basis=[x for x in basis if x[0]<x[1]]
    assert len(plus_basis)==D*(len(G)+1)//2 and len(minus_basis)==D*(len(G)-1)//2
    def restrict(bb,sign):
      out=[]
      for a,b in bb:
        row=[]
        for x,y in bb:
          v=C[ix[(a,b)]][ix[(x,y)]]
          if x!=y:v+=sign*C[ix[(a,b)]][ix[(y,x)]]
          row.append(v)
        out.append(row)
      return out
    cp,cm=restrict(plus_basis,1),restrict(minus_basis,-1)
    U=ident(len(C));UP=ident(len(cp));UM=ident(len(cm))
    for h in range(1,5):
      U=mult(U,C);UP=mult(UP,cp);UM=mult(UM,cm)
      assert sum(U[p[i]][i] for i in range(len(p)))==tr(UP)-tr(UM); count['swap_trace']+=1
# Finite fixed groups in ordinary modular model: same-geometric exceptional
# half lag has 2-torsion displacement, and repeated G_h block sums exactly.
for N in range(3,30):
  for h in range(1,5):
    m=2*h;Lh=pw(T,h,N);Lm=pw(T,m,N)
    G=[x for x in product(range(N),repeat=2) if mod(mv(Lm,x),N)==x]
    Gh={x for x in G if mod(mv(Lh,x),N)==x}
    w={x:rng.randint(-5,5) for x in Gh}
    assert sum(w[x]*w[y] for x in Gh for y in Gh if x!=y)==sum(w.values())**2-sum(x*x for x in w.values());count['repeat_block']+=1
    for x in G:
      y=mod(mv(Lh,x),N);v=mod(tuple(a-b for a,b in zip(y,x)),N)
      if v in Gh:
        assert all((2*u)%N==0 for u in v);count['half_lag']+=1
print(json.dumps(count,sort_keys=True));print('PASS: exact finite matrix/center and signed seam controls; no broad-gap claim.')
