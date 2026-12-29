from fractions import Fraction as F
from itertools import product
from collections import Counter,deque
from random import Random
import json
cnt=Counter()
def ck(ok,k):
    if not ok:raise RuntimeError(k)
    cnt[k]+=1
I=((1,0),(0,1)); T=((3,2),(4,3)); L=((3,-4),(-2,3)); zero=(0,0)
def mplus(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(2))for i in range(2))
def mneg(a):return tuple(tuple(-v for v in row)for row in a)
def mm(a,b):return tuple(tuple(sum(a[i][q]*b[q][j]for q in range(2))for j in range(2))for i in range(2))
def mv(a,x):return tuple(sum(a[i][j]*x[j]for j in range(2))for i in range(2))
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def inv(a,x):return (F(a[1][1]*x[0]-a[0][1]*x[1],det(a)),F(-a[1][0]*x[0]+a[0][0]*x[1],det(a)))
def va(x,y):return tuple(a+b for a,b in zip(x,y))
def vs(x,y):return tuple(a-b for a,b in zip(x,y))
def pw(A,n):
    p=I
    for i in range(n):p=mm(p,A)
    return p
def adv(x,seq):
    for n in seq:x=va(mv(T,x),n)
    return x
def integral(x):return all(F(v).denominator==1 for v in x)
rng=Random(4051)
# Distinct nontrivial selected sums generated from arbitrary integer h-period lift.
for h in range(1,13):
 A=pw(T,h); P=mplus(A,mneg(I))
 for rep in range(200):
    n0=[(rng.randrange(-3,4),rng.randrange(-3,4))for _ in range(h)]
    n1=[(rng.randrange(-3,4),rng.randrange(-3,4))for _ in range(h)]
    if rep%3==0:
       r=[(rng.randrange(-3,4),rng.randrange(-3,4))for _ in range(h)]
       sm=[vs(r[(j+1)%h],mv(T,r[j]))for j in range(h)]
       n1=[vs(s,a)for s,a in zip(sm,n0)]
    w0=adv(zero,n0);w1=adv(zero,n1);w=va(mv(A,w0),w1)
    s=[va(a,b)for a,b in zip(n0,n1)]
    u=inv(mplus(I,mneg(A)),adv(zero,s))
    ck(integral(inv(P,w))==integral(u),'sum_lattice_equivalence')
    ck(adv(u,s)==u,'sum_periodic_lift')
# Independent torus enumeration BFS from inverse-matrix basis, exact subgroup orthogonality.
def tor(x):return tuple(t%1 for t in x)
def fam(B):
    g=[tor(inv(B,(1,0))),tor(inv(B,(0,1)))]; seen={zero};q=deque([zero])
    while q:
      x=q.popleft()
      for a in g:
        y=tor(va(x,a))
        if y not in seen:seen.add(y);q.append(y)
    ck(len(seen)==abs(det(B)),'group_cardinality')
    return seen
def wedge(x,y):return x[0]*y[1]-x[1]*y[0]
def phase(x,D,N):
    n=mv(D,x)
    return (N*(n[0]*n[1]+wedge(n,x))/2)%1
for h in range(1,4):
 A=pw(L,h);D=mplus(pw(L,2*h),mneg(I))
 hp=fam(mplus(A,mneg(I)));hm=fam(mplus(A,I))
 ck(len(hp)*len(hm)==abs(det(D)),'factor_group_order')
 ck(all(tor(va(v,v))==zero for v in hp&hm)and len(hp&hm)<=4,'two_torsion')
 for x in hp:
  for v in hm:
    ck(wedge(mv(D,x),v)%1==0,'orthogonal_shores')
    ck(wedge(mv(D,x),v)%1==wedge(mv(D,v),x)%1,'symmetric_pairing')
 for N in (41,41**2):
    ck(all(v==zero or tor(tuple(N*w for w in v))!=zero for v in hm),'no_tower_radical')
    radical={u for u in hm if all((N*wedge(mv(D,v),u))%1==0 for v in hm)}
    ck(radical==hp&hm,'restricted_gauss_radical')
    for u in hm:
      for v in hm:
        ck((phase(tor(va(u,v)),D,N)-phase(u,D,N)-phase(v,D,N)-N*wedge(mv(D,u),v))%1==0,'exact_bare_chirp')
# Exact valuation center kernel order on 41-adic tower via determinant of T^h-I when each entry divisible by same 41 power.
def val(a,p):
    if not a:return 999
    v=0
    while a%p==0:a//=p;v+=1
    return v
for h in list(range(1,91))+[205,410,615,8405]:
    D=mplus(pw(T,h),mneg(I));s=min(val(v,41)for row in D for v in row)
    ck(s==(0 if h%5 else 1+val(h,41)),'center_valuation')
    ck(val(det(D),41)==2*s,'center_unit_determinant')
# Symbolic modular Weyl products using exact phase exponent, fixed inverse unit 2.
for N in (9,15,25,27,49):
 inv2=pow(2,-1,N)
 def wp(A,B):
    x,a=A;y,b=B
    return (tuple(v%N for v in va(x,y)),(a+b+inv2*wedge(x,y))%N)
 def wi(A):return(tuple(-v%N for v in A[0]),-A[1]%N)
 for h in [a for a in range(1,N)if N%a==0]:
  a=((0,h),0); b=((-4*h%N,3*h%N),0)
  for k in range(N):
    # test arbitrary Weyl decorated intermediate E: this verifies scalar and exact algebra, not semiclassics.
    E=((k,(2*k+1)%N),(3*k)%N)
    D=wp(E,b)
    G=wp(wp(wp(wi(D),a),D),wi(a))
    Ed=wp(wp(a,E),wi(a))
    rr=wp(wp(wi(b),wp(wi(E),Ed)),b)
    ck(G[0]==rr[0]and (G[1]-rr[1])%N==4*h*h%N,'echo_weyl_scalar')
    cs=wp(wp(wp(a,G),wi(a)),wi(G))
    bare=wp(wp(wp(a,rr),wi(a)),wi(rr))
    ck(cs==bare,'second_scalar_cancellation')
# Exact integrated budget powers at critical h²/N, and κ=0 controls for high-carrier O(h^4/N²).
for N in (81,729,6561,59049):
 for h in (1,3,9,27):
    eta=F(h,N);delta=eta;kappa=F(h*h,N)
    ck(N*eta*delta*(eta+delta)+eta/N==2*kappa*eta+eta/N,'critical_budget')
    ck(F(h**4,N**2)==kappa*kappa,'subcritical_sharp_high_carrier')
# Negative: omit scalar in first commutator when nontrivial, or confuse sum and difference.
ck(4*3**2%15!=0,'negative_bare_scalar')
ck(va((1,0),(1,0))!=vs((1,0),(1,0)),'negative_swap_sum_difference')
print(json.dumps(dict(sorted(cnt.items())),sort_keys=True));print('total',sum(cnt.values()))
