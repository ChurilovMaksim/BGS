from fractions import Fraction as F
from itertools import product, combinations, permutations
from collections import Counter
import json
counts=Counter()
def ck(ok,key):
    if not ok: raise RuntimeError(key)
    counts[key]+=1
def part(rows,r):
    dd={}
    for i in range(r): dd.setdefault(tuple(row[i] for row in rows),[]).append(i)
    return list(dd.values())
def can(row):
    return row if next(x for x in row if x)!=-1 else tuple(-x for x in row)
def one(r,i): return tuple(int(j==i) for j in range(r))
def pair(r,i,j,s): return tuple(int(k==i)-s*int(k==j) for k in range(r))
for r in (2,3):
    rows=list(set(can(row) for row in product((-1,0,1),repeat=r) if any(row)))
    for m in range(1,1<<len(rows)):
        fam=[row for k,row in enumerate(rows) if m>>k&1]
        if not all(any(row[i] for row in fam) for i in range(r)): continue
        a=part(fam,r)
        b=part([tuple(int(v==s) for v in row) for row in fam for s in (-1,1) if s in row],r)
        ck(a==b,'sign_support_atoms')
        ck(a==part([tuple(-v for v in row) for row in fam],r),'global_reversal')
        for p in permutations(range(r)):
            ck(all(all(row[i]==row[p[i]] for i in range(r)) for row in fam)==all({p[i] for i in A}==set(A) for A in a),'permutation_equivalence')
# Independent complete IE enumeration for 3 tapes over composite odd modulus.
for N in (3,5,9):
    r=3
    events=[('zero',i) for i in range(r)]+[('eq',i,j,s) for i,j in combinations(range(r),2) for s in (-1,1)]
    for w in product(range(N),repeat=r):
        good=(all(w) and all((w[i]-s*w[j])%N for i,j in combinations(range(r),2) for s in (-1,1)))
        ev=[e for e in events if (w[e[1]]==0 if e[0]=='zero' else (w[e[1]]-e[3]*w[e[2]])%N==0)]
        total=sum((-1)**m.bit_count() for m in range(1<<len(ev)))
        ck(total==int(bool(good)),'exact_ie')
    for row in product((-1,0,1),repeat=r):
        if not any(row): continue
        for w in product(range(N),repeat=r):
            val=sum(a*b for a,b in zip(row,w))%N
            ck((-sum(a*b for a,b in zip(row,w)))%N==(-val)%N,'reversal_congruence')
    for mask in range(1<<len(events)):
        ev=[e for i,e in enumerate(events) if mask>>i&1]
        aug=[(1,)*r]+[one(r,e[1]) if e[0]=='zero' else pair(r,e[1],e[2],e[3]) for e in ev]
        bad=any(e[0]=='zero' or e[3]==1 for e in ev)
        vs=[v for e in ev if e[0]=='eq' for v in e[1:3]]
        bad=bad or len(vs)!=len(set(vs))
        if bad: ck(any(len(A)==1 for A in part(aug,r)),'bad_ie_singleton')
# Exact complex rational two-dimensional rotation with arbitrary masks and z both real and imaginary.
def rot(x):
    return ((3*x[0]-4*x[1])/5,(4*x[0]+3*x[1])/5)
def norm2(x): return sum(v.real*v.real+v.imag*v.imag for v in x)  # rational pair implemented below instead
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(a,x): return (a*x[0],a*x[1])
def sub(x,y): return add(x,mul(-1,y))
def cmul(z,x): return (z[0]*x[0]-z[1]*x[1],z[0]*x[1]+z[1]*x[0])
def n2(x): return sum(a*a+b*b for a,b in x)
def V(x): return (mul(F(1,5),add(mul(3,x[0]),mul(-4,x[1]))),mul(F(1,5),add(mul(4,x[0]),mul(3,x[1]))))
def dist(x,y): return n2(tuple(sub(a,b) for a,b in zip(x,y)))
def proj(mask,x): return tuple(v if mask>>i&1 else (F(0),F(0)) for i,v in enumerate(x))
for z in [(F(0),F(0)),(F(1,3),F(1,2)),(F(-3,5),F(4,5))]:
 for Es in product(range(4),repeat=3):
  for Fs in product(range(4),repeat=3):
    x=[((F(3,5),F(0)),(F(0),F(4,5)))]; losses=[]
    for E,H in zip(Es,Fs):
      B=E&H; v=V(x[-1]); ell=dist(v,proj(B,v)); losses.append(ell)
      y=tuple(v[i] if B>>i&1 else cmul(z,v[i]) if H>>i&1 else (F(0),F(0)) for i in range(2))
      ck((1-z[0]**2-z[1]**2)*ell<=n2(x[-1])-n2(y)<=ell,'complex_loss')
      ck(dist(y,v)<=4*ell,'complex_movement')
      x.append(y)
    # choose larger witness first as E exactly; F may be full, empty, nonreducing.
    y0=proj(Es[0],x[1]); y1=proj(Es[1],V(y0)); y2=proj(Es[2],V(y1))
    ck(n2(y0)-n2(y2)<=8*sum(losses),'triple_budget')
    ck(n2(y0)>=1-2*sum(losses),'witness_start')
# Exact negative controls, rather than merely sampled confirmation.
# Unmonitored evolution does not force gap; |z|=1 soft can have no loss;
# one off-witness target does not remove protected soft monomial.
x=((F(1),F(0)),(F(0),F(0)))
ck(n2(V(x))==1,'negative_no_witness')
ck(n2((cmul((F(0),F(1)),x[0]),x[1]))==1,'negative_unit_circle')
z=(F(1,2),F(0))
# Identity invariant and three successful zero witnesses then one off-witness target.
v=x
for E in [3,3,3,0]:
    v=tuple(a if E>>i&1 else cmul(z,a) for i,a in enumerate(v))
ck(v==(cmul(z,x[0]),x[1]) and n2(v)>0,'negative_isolated_nonzero_soft_monomial')
# Row supports alone are insufficient for mixed signs.
ck(part([(1,1)],2)!=part([(1,-1)],2),'negative_unsigned_support_collision')
# Same unsigned support and a different sign choice are not reversal.
ck(can((1,1,-1))!=can((1,-1,-1)),'negative_sign_switch_not_row_identity')
# Every matching coefficient on a permutation is the binomial sum over subsets
# of exactly its two-cycles; test rotations and nonrotations separately.
for r in range(2,7):
    for p in permutations(range(r)):
        if any(i==p[i] for i in range(r)): continue
        trans=[(i,j) for i,j in combinations(range(r),2) if p[i]==j and p[j]==i]
        coefficient=sum((-1)**mask.bit_count() for mask in range(1<<len(trans)))
        ck(coefficient==int(not trans),'matching_cancellation')
        if all((p[(i+1)%r]-p[i])%r==1 for i in range(r)):
            k=p[0]
            ck(coefficient==int(2*k%r!=0),'rotation_halfturn_excluded')
print(json.dumps(dict(sorted(counts.items())), sort_keys=True)); print('total',sum(counts.values()))
