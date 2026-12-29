from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from math import gcd
from random import Random
import json
cnt=Counter()
def ck(v,k):
    if not v: raise RuntimeError(k)
    cnt[k]+=1
def cen(x,N):return (x+N//2)%N-N//2
for N in (3,5,9,15,21,41,81):
 for c,b in product(range(-(N//2),N//2+1),repeat=2):
    a=cen(c-b,N);lift=c-a
    ck(abs(a)<=N//2 and (lift-b)%N==0,'recenter')
    for t in (0,1,N-1,N//2):ck((lift*t-b*t)%N==0,'lift_grid')
# Extreme centered residues cause naive subtraction to leave the centered band.
ck(abs(20-(-20))>41//2 and cen(20-(-20),41)==-1,'negative_naive_lift')
# Exact mixed affine fixed-vector rank for modular labels incl spectator multiplicities.
for N in (3,5,9):
 for p,q in ((1,0),(0,2),(2,1),(2,2)):
    vals=Counter(sum(x[:p])-sum(x[p:]) for x in product(range(N),repeat=p+q))
    mod=Counter()
    for x,n in vals.items():mod[x%N]+=n
    for spec in ((0,), (0,0,1,2),tuple(range(N))):
        for c in range(N):ck(sum(mod[(c-b)%N] for b in spec)==N**(p+q-1)*len(spec),'mixed_affine_rank')
# Cyclic Weyl group phase (shift+modulation) scalar commutator, arbitrary degree, no numerical phases.
for N in (3,9,15,41):
 for u,v in product(range(N),repeat=2):
    # operators D|j>=e(j)|j>, S|j>=|j+1>; D^u S^v D^-u S^-v = e(uv)
    for j in range(N):
      e=(-u*(j-v)+u*j)%N
      ck(e==u*v%N,'scalar_commutator')
    for charge in (-N-1,-2,0,1,N,3*N+7):ck((charge*u*v)%N==sum([u*v if charge>=0 else -u*v]*abs(charge))%N,'growing_spectator_charge')
# Gauge in alternate native coordinate convention T=(3,2;4,3), v=(0,1), unit omega=-2.
C=((3,2),(4,3));v=(0,1);Cv=(2,3)
def mv(a,N):return tuple(sum(C[i][j]*a[j] for j in range(2))%N for i in range(2))
def om(a,b):return a[0]*b[1]-a[1]*b[0]
def add(a,b,N):return tuple((u+w)%N for u,w in zip(a,b))
def sc(k,a,N):return tuple(k*x%N for x in a)
def coordinate(x,y,N):return add(sc(x,v,N),sc(y,Cv,N),N)
rng=Random(7341);wa=om(v,Cv)
for N in (3,5,9,15,27,41):
 for d in range(2,21):
  for _ in range(60):
    ys=[0,0]+[rng.randrange(N) for j in range(d-2)]+[0,0]
    xs=[(ys[t+1]-6*ys[t])%N for t in range(d+1)]
    aa=[coordinate(xs[t],ys[t],N) for t in range(d+1)]
    bs=[(ys[t+2]-6*ys[t+1]+ys[t])%N for t in range(d)]
    ck(aa[0]==aa[d]==(0,0),'closed_bridge')
    ck(all(add(mv(aa[t],N),sc(bs[t],v,N),N)==aa[t+1] for t in range(d)),'bridge_recurrence')
    p=wa*(sum(ys[t]*ys[t+1] for t in range(2,d-1))-3*sum(ys[t]**2 for t in range(2,d)))
    s=sum(-om(mv(aa[t],N),sc(bs[t],v,N))*pow(2,-1,N) for t in range(d))
    ck((p-s)%N==0,'cocycle_exact_alternate_convention')
    for t in range(1,d):
        y=om(v,aa[t])*pow(wa,-1,N)%N
        x=om(aa[t],Cv)*pow(wa,-1,N)%N
        ck((y,(x+6*y)%N)==(ys[t],ys[t+1]),'anchor_inverse')
# Complete anchor schedules up to d=14, lower bound on separated free pairs.
for d in range(2,15):
 for mask in range(1<<(d-1)):
    times=[0]+[j for j in range(1,d) if mask>>(j-1)&1]+[d]
    if min(b-a for a,b in zip(times,times[1:]))<2:continue
    k=len(times)-1
    fixed={j for t in times for j in (t,t+1)}
    free=[j for j in range(2,d) if j not in fixed]
    pairs=[(t,t+1) for t in range(2,d-2,3) if t in free and t+1 in free]
    ck(len(free)==d-2*k and len(pairs)>=max(0,(d-2)//3-2*(k-1)),'anchor_pair_budget')
    ck(all(b[0]-a[1]>=2 for a,b in zip(pairs,pairs[1:])),'pair_separation')
# Exact composite Gauss Cauchy kernel count using exponent cosets; no floating Fourier.
for N in (3,5,9,15,21,27,41):
 for ell in range(1,N):
  for u in range(1,N):
   if gcd(u,N)!=1:continue
   g=gcd(ell,N)
   for x in range(N):
      hits=[y for y in range(N) if ell*u*(x-y)%N==0]
      ck(len(hits)==g and 3*g<=N,'gauss_kernel')
# Nonunit cross coefficient can yield S=1 for nonzero harmonic: N=9, u=3, ell=3.
ck(all(3*3*x*y%9==0 for x,y in product(range(9),repeat=2)),'negative_nonunit_cross')
# On modulus even, nonzero harmonic may have index 2, not >=3.
ck(gcd(2,4)*3>4,'negative_even_modulus')
# Exact indicator Parseval via character orthogonality in integer exponent counts.
for N in (3,5,9):
 for mask in range(1,1<<N):
    E=[j for j in range(N) if mask>>j&1]
    # sum_{ell} sum_{x,y in E} e(ell(x-y)) equals N|E|
    v=0
    for x,y in product(E,repeat=2):
        c=Counter(ell*(x-y)%N for ell in range(N))
        if x==y:v+=N
        else:
            e=next(t for t in c if t)
            ck(all(c[t]==c[(t+e)%N] for t in range(N)),'indicator_character_cancel')
    ck(v==N*len(E),'indicator_parseval')
# Normalized conditional weight requires division by nonzero probability. Singleton event not whole path.
ck(F(1,9)**7*9 < F(1,9),'negative_phase_not_path')
print(json.dumps(dict(sorted(cnt.items())),sort_keys=True));print('total',sum(cnt.values()))
