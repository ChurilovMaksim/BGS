"""Finite exact general k-block sum fold, collective seam trace, subgroup fibers and bare chirp radicals."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random
from collections import Counter
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
import cmath, math, json
rng=Random(892218)
I=(1,0,0,1);T=(3,2,4,3);L=(3,-4,-2,3);Z=(0,0);ZM=(0,0,0,0)
def va(a,b):return tuple(x+y for x,y in zip(a,b))
def vs(a,b):return tuple(x-y for x,y in zip(a,b))
def mm(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def ma(a,b):return tuple(x+y for x,y in zip(a,b))
def ms(a,b):return tuple(x-y for x,y in zip(a,b))
def mv(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def pw(A,n):
    p=I
    while n:
      if n%2:p=mm(p,A)
      A=mm(A,A);n//=2
    return p
def pol(A,k):
    s=ZM;p=I
    for _ in range(k):s=ma(s,p);p=mm(A,p)
    return s
def det(A):return A[0]*A[3]-A[1]*A[2]
def invact(A,x):
    d=det(A);return (Q(A[3]*x[0]-A[1]*x[1],d),Q(-A[2]*x[0]+A[0]*x[1],d))
def integral(x):return all(Q(y).denominator==1 for y in x)
def advance(x,seq):
    out=[x]
    for v in seq:x=va(mv(T,x),v);out.append(x)
    return out
def fold(seq,k,h):
    A=pw(T,h);w=advance(Z,seq)[-1]
    sel=integral(invact(ms(A,I),w))
    sm=[tuple(sum(seq[a*h+j][i] for a in range(k)) for i in [0,1]) for j in range(h)]
    r0=invact(ms(I,A),advance(Z,sm)[-1]);rr=advance(r0,sm)
    assert rr[-1]==rr[0] and integral(r0)==sel
    return sel,rr[:-1],ms(A,I)
ct={'integer_equivalence':0,'modular_sum_fold':0,'unique_lifts':0,'permutation_centralizer':0,'subgroup_fiber':0,'radical':0,'mixed_pairing':0,'repeat_intersection':0,'bare_retained':0,'nonattainment':0}
for t in range(500):
  k=rng.randint(2,7);h=rng.randint(1,8)
  seq=[(rng.randint(-2,2),rng.randint(-2,2)) for j in range(k*h)]
  if t%3==0:
    seq=seq[:(k-1)*h]+[tuple(-sum(seq[a*h+j][i] for a in range(k-1)) for i in range(2)) for j in range(h)]
  sel,rr,P=fold(seq,k,h)
  assert max(abs(x) for r in rr for x in r)<=10*k
  ct['integer_equivalence']+=1
# Exact cyclic k-sum modular toy with unique small lifts.
for N,k,h in [(53,2,2),(53,3,1),(53,3,2),(53,4,1),(53,5,1),(61,3,2),(41,3,5),(41,4,5),(41,5,5)]:
  m=k*h;direct=via=0
  for bits in ([(0,)*m] if h==5 else product(range(2),repeat=m)):
    seq=[(i,0) for i in bits];sel,rr,P=fold(seq,k,h)
    assert max(abs(t) for v in rr for t in v)<=k
    w=advance(Z,seq)[-1];D=ms(I,pw(T,m))
    for d0 in product(range(N),repeat=2):
      if any((u-v)%N for u,v in zip(mv(D,d0),w)):continue
      path=[tuple(int(t)%N for t in x) for x in advance(d0,seq)[:-1]]
      s=[tuple(sum(path[a*h+j][i] for a in range(k))%N for i in range(2)) for j in range(h)]
      zcount=0
      for r0 in ([(0,0)] if h==5 else product(range(-k,k+1),repeat=2)):
        z=tuple(t%N for t in vs(s[0],r0))
        if any(t%N for t in mv(P,z)):continue
        ok=True;rb=[]
        for j in range(h):
          cc=mv(pw(T,j),z);r=tuple((a-b+N//2)%N-N//2 for a,b in zip(s[j],cc))
          if max(map(abs,r))>k:ok=False;break
          rb.append(r)
        if ok:zcount+=1;assert rb==rr;ct['unique_lifts']+=1
      assert zcount==int(sel)
      wgt=math.prod((-1 if ((a+2*b+j)%3==0) else 2) for j,(a,b) in enumerate(path))
      direct+=int(sel)*wgt;via+=zcount*wgt;ct['modular_sum_fold']+=1
  assert direct==via
for k in range(2,9):
    # Count the seam trace on the exact permutation basis.
    sigma=tuple((i+1)%k for i in range(k))
    comm=sum(all(p[sigma[i]]==sigma[p[i]] for i in range(k)) for p in permutations(range(k)))
    assert comm==k;ct['permutation_centralizer']+=1
def tor(x):return tuple(t%1 for t in x)
def fam(B):
  A=sp.Matrix([[B[0],B[1]],[B[2],B[3]]]);H=hermite_normal_form(A);a,d=map(int,[H[0,0],H[1,1]])
  out={tor(invact(B,n)) for n in product(range(a),range(d))}
  assert len(out)==abs(det(B));return out
def wedge(a,b):return a[0]*b[1]-a[1]*b[0]
def phase(x,D,N):
    n=mv(D,x);assert integral(n)
    return (N*(n[0]*n[1]+wedge(n,x))/2)%1
for k,h in [(2,1),(3,1),(4,1),(5,1),(2,2),(3,2),(2,3)]:
  m=k*h;A=pw(L,h);D=ms(pw(L,m),I);P=pol(A,k)
  G=fam(D);hp=fam(ms(A,I));hf=fam(P)
  assert len(hp)*len(hf)==len(G)
  image=Counter(tor(mv(P,x)) for x in G)
  assert set(image)==hp and all(v==len(hf) for v in image.values())
  ct['subgroup_fiber']+=len(G)
  for j in range(1,m):
    S=ms(pw(L,j),I);g=math.gcd(j,h)
    count=sum(tor(mv(S,x)) in hf for x in G)
    assert count==len(hf)*len(fam(ms(pw(L,g),I)));ct['subgroup_fiber']+=len(G)
  Bgens=[tor(invact(P,n)) for n in [(1,0),(0,1)]]
  # Check exact mixed annihilator using generators, including the pairing symmetry.
  for x in hp:
    for v in hf:
      assert wedge(mv(D,x),v)%1==0
      assert (wedge(mv(D,x),v)-wedge(mv(D,v),x))%1==0
      ct['mixed_pairing']+=1
  for N in [41,41**2]:
    rad={u for u in hf if all((N*wedge(mv(D,v),u))%1==0 for v in Bgens)}
    expected={u for u in hf if tor((N*u[0],N*u[1])) in hp&hf}
    assert rad==expected and len(rad)<=k*k*N*N
    ct['radical']+=len(hf)
    if len(hf)<=2000:
      gam=rng.choice(list(G));gs=sum(cmath.exp(2j*math.pi*float((phase(v,D,N)+N*wedge(mv(D,gam),v))%1)) for v in hf)
      assert abs(gs)**2<=len(hf)*len(rad)+1e-6
  if m%2==0:
    gh=fam(ms(pw(L,m//2),I));i=len(gh&hf)
    if k%2==0:assert i<=4*len(gh)/len(hp)
    else:assert i==len(gh)//len(fam(ms(pw(L,h//2),I)))
    ct['repeat_intersection']+=1
  if m<=3:
    o={}
    for x in G:
      cy=[x];y=tor(mv(L,x))
      while y!=x:cy.append(y);y=tor(mv(L,y))
      if len(cy)==m:o[x]=set(cy)
    c=Counter();N=41;den=2*len(G)
    for x in o:
      for v in hf:
        y=tor(va(x,v))
        if y in o and y not in o[x]:
          exp=(phase(y,D,N)-phase(x,D,N))%1
          e=exp*den;assert integral((e,0));c[int(e)]+=1
    X=sp.symbols('X')
    poly=sp.Poly.from_dict({(j,):a for j,a in c.items()},X,domain=sp.QQ)
    red=poly.rem(sp.Poly(sp.cyclotomic_poly(den,X),X,domain=sp.QQ));assert red!=0
    ct['bare_retained']+=1
    print('small retained bare witness k,h',k,h,'exact reduced numerator',red.as_expr(),'denominator',len(G))
# Integer separation of center count and fixed k eventually.
def val(n):
    v=0
    while n%41==0:n//=41;v+=1
    return v
for k in list(range(2,250))+[41**2,41**4,41**6,5*41**2]:
  for h in [1,5,41,205,41**5]:
    b=val(k) if h%5==0 else (1+val(h)+val(k) if k%5==0 else 0)
    assert 41**(2*b)!=k;ct['nonattainment']+=1
print(json.dumps(ct,sort_keys=True));print('PASS: exact finite general cyclic total-fold, subgroup arithmetic and bare witness controls; no broad-gap claim.')
