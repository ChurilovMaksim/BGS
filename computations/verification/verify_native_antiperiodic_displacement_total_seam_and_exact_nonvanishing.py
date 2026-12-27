"""Finite exact anti-subgroup total fold, bare chirp pairing and retained-sector controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
import cmath, math, json
rng=Random(892917)
I=(1,0,0,1);T=(3,2,4,3);L=(3,-4,-2,3);Z=(0,0)
def va(a,b):return tuple(x+y for x,y in zip(a,b))
def vs(a,b):return tuple(x-y for x,y in zip(a,b))
def mm(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def ma(a,b):return tuple(x+y for x,y in zip(a,b))
def ms(a,b):return tuple(x-y for x,y in zip(a,b))
def mv(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def pw(A,n):
    p=I
    for _ in range(n):p=mm(A,p)
    return p
def invact(A,x):
    d=A[0]*A[3]-A[1]*A[2]
    return (Q(A[3]*x[0]-A[1]*x[1],d),Q(-A[2]*x[0]+A[0]*x[1],d))
def integral(x):return all(Q(y).denominator==1 for y in x)
def advance(x,seq):
    out=[x]
    for v in seq:x=va(mv(T,x),v);out.append(x)
    return out
def fold(seq,h):
    A=pw(T,h);w=advance(Z,seq)[-1]
    sel=integral(invact(ms(A,I),w))
    sm=[va(seq[j],seq[h+j]) for j in range(h)]
    r0=invact(ms(I,A),advance(Z,sm)[-1])
    rr=advance(r0,sm);assert rr[-1]==rr[0]
    assert integral(r0)==sel
    return sel,rr[:-1],ms(A,I)
ct={'integer_equivalence':0,'modular_sum_fold':0,'valid_lifts':0,'bare_pairing':0,'gauss_orthogonality':0,'exact_retained_sum':0,'center_math':0}
for _ in range(500):
  h=rng.randint(1,12)
  seq=[(rng.randint(-2,2),rng.randint(-2,2)) for j in range(2*h)]
  if _%3==0:seq=seq[:h]+[(-a,-b) for a,b in seq[:h]]
  select,r,P=fold(seq,h)
  assert max(abs(x) for y in r for x in y)<10
  ct['integer_equivalence']+=1
# Exact cyclic-two-sum fold on finite modular cut toy words.
for N,h in [(29,1),(29,2),(29,3),(41,5),(53,3)]:
  m=2*h;direct=via=0
  for bits in product(range(2),repeat=m):
    seq=[(i,0) for i in bits]
    sel,rr,P=fold(seq,h)
    assert max(abs(t) for v in rr for t in v)<=2
    w=advance(Z,seq)[-1];D=ms(I,pw(T,m))
    for d0 in product(range(N),repeat=2):
      if any((u-v)%N for u,v in zip(mv(D,d0),w)):continue
      path=[tuple(int(t)%N for t in x) for x in advance(d0,seq)[:-1]]
      s=[tuple(t%N for t in va(path[j],path[h+j])) for j in range(h)]
      zcount=0
      for r0 in product(range(-2,3),repeat=2):
        z=tuple(t%N for t in vs(s[0],r0))
        if any(t%N for t in mv(P,z)):continue
        ok=True;rb=[]
        for j in range(h):
          cc=mv(pw(T,j),z)
          r=tuple((a-b+N//2)%N-N//2 for a,b in zip(s[j],cc))
          if max(map(abs,r))>2:ok=False;break
          rb.append(r)
        if ok:
          zcount+=1;assert rb==rr;ct['valid_lifts']+=1
      assert zcount==int(sel)
      weight=math.prod((-1 if ((a+2*b+j)%3==0) else 2) for j,(a,b) in enumerate(path))
      direct+=int(sel)*weight;via+=zcount*weight
      ct['modular_sum_fold']+=1
  assert direct==via
# Exact finite torus fixed groups via integer column HNF.
def tor(x):return tuple(t%1 for t in x)
def fam(B):
  A=sp.Matrix([[B[0],B[1]],[B[2],B[3]]]);H=hermite_normal_form(A);a,d=map(int,[H[0,0],H[1,1]])
  out={tor(invact(B,n)) for n in product(range(a),range(d))}
  assert len(out)==abs(B[0]*B[3]-B[1]*B[2]);return out
def wedge(a,b):return a[0]*b[1]-a[1]*b[0]
def phase(x,D,N):
    n=mv(D,x);assert integral(n)
    return (N*(n[0]*n[1]+wedge(n,x))/2)%1
for h in [1,2,3]:
  m=2*h;A=pw(L,h);D=ms(pw(L,m),I);hp=fam(ms(A,I));hm=fam(ma(A,I))
  assert len(hp)*len(hm)==abs(D[0]*D[3]-D[1]*D[2])
  assert all(tor(mv(A,v))==tor(tuple(-a for a in v)) for v in hm)
  assert all(tor(mv(A,x))==x for x in hp)
  assert all(tor(tuple(41*a for a in v))!=Z for v in hm if v!=Z)
  for N in [41,41**2]:
    rad={u for u in hm if all((N*wedge(mv(D,v),u))%1==0 for v in hm)}
    assert rad==hp&hm and len(rad)<=4;ct['gauss_orthogonality']+=len(hm)**2
    for x in hp:
      for v in hm:
        assert wedge(mv(D,x),v)%1==0
        assert (phase(tor(va(x,v)),D,N)-phase(x,D,N)-phase(v,D,N))%1==0
        ct['bare_pairing']+=1
    gs=sum(cmath.exp(2j*math.pi*float(phase(v,D,N))) for v in hm)
    assert abs(gs)**2<=4*len(hm)+1e-8
  if h<=2:
    G=fam(D);o={}
    for x in G:
      cy=[x];y=tor(mv(L,x))
      while y!=x:cy.append(y);y=tor(mv(L,y))
      if len(cy)==m:o[x]=set(cy)
    c=Counter();N=41;den=2*len(G)
    for x in o:
      for v in hm:
        y=tor(va(x,v))
        if y in o and y not in o[x]:
          exp=(phase(y,D,N)-phase(x,D,N))%1
          k=exp*den;assert integral((k,0));c[int(k)]+=1
    X=sp.symbols('X')
    poly=sp.Poly.from_dict({(j,):a for j,a in c.items()},X,domain=sp.QQ)
    red=poly.rem(sp.Poly(sp.cyclotomic_poly(den,X),X,domain=sp.QQ))
    # Small exact witness: algebraic expression reduction plus direct real value.
    val=sum(a*cmath.exp(2j*math.pi*j/den) for j,a in c.items())/len(G)
    assert abs(val.imag)<1e-10
    assert red!=0;ct['exact_retained_sum']+=1
    print('small bare retained witness',h,len(G),len(c),str(red.as_expr())[:160],val.real)
for h in range(1,160):
    p=ms(pw(T,h),I)
    # Simultaneous scalar valuation elementary exact matrix check, integers.
    if h%5:assert (p[0]*p[3]-p[1]*p[2])%41!=0
    else:
      k=h;v=1
      while k%41==0:k//=41;v+=1
      div=41**v;assert all(a%div==0 for a in p)
      a=tuple(a//div for a in p);assert (a[0]*a[3]-a[1]*a[2])%41!=0
    ct['center_math']+=1
print(json.dumps(ct,sort_keys=True));print('PASS: exact finite anti-fold, pairing and retained bare witness controls; no native broad-gap claim.')
