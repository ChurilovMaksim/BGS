#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter
from random import Random
r=Random(19691972); counts=Counter()
def ck(k,v):
    if not v:raise ArithmeticError(k)
    counts[k]+=1
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gn(a):return -a[0],-a[1]
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gc(a):return a[0],-a[1]
def n2(a):return a[0]**2+a[1]**2
def gs(xs):
    z=(0,0)
    for x in xs:z=ga(z,x)
    return z
def gp(a,k):
    t=(1,0)
    for j in range(k):t=gm(t,a)
    return t
def rg():return r.randint(-4,4),r.randint(-4,4)
def f():return F(r.randint(-9,9),7)
for n in range(1,13):
 for _ in range(40):
    W=[abs(f())+1 for i in range(n)];E=[f() for i in range(n)];q=f();t=abs(f())+1;w=min(W); B=sum(a*a*max(e-q,0)**2 for a,e in zip(W,E))
    S=[i for i in range(n) if r.randrange(2)]
    ck('exceptional_count',sum(e>q+t for e in E)*w*w*t*t<=B)
    ck('count_library',w*w*sum(max(E[i]-q,0) for i in S)**2<=len(S)*sum(W[i]**2*max(E[i]-q,0)**2 for i in S))
    ck('weighted_library',sum(W[i]*max(E[i]-q,0) for i in S)**2<=len(S)*sum(W[i]**2*max(E[i]-q,0)**2 for i in S))
    P=[r.sample(range(n),n) for j in range(6)]
    ck('orbit_average',sum(E[P[j][i]] for i,j in product(range(n),range(6)))==6*sum(E))
def pell(a,b,c,d):return a*c+2*b*d,a*d+b*c
def Q(x,y):return 2*x*x-y*y
a,b=1,0
for m in range(22):
    ck('pell_unit',a*a-2*b*b==1)
    for x,y in product(range(-8,9),repeat=2):
        u,v=(a-1)*x+b*y,2*b*x+(a-1)*y
        ck('quadratic_scale',Q(u,v)==(2-2*a)*Q(x,y))
        if Q(x,y):ck('freq_floor',2*(u*u+v*v)>=2*a-2)
    a,b=pell(a,b,3,-2)
unit=[(1,0),(0,1),(-1,0),(0,-1)]
for n in range(1,8):
 for _ in range(60):
    P=[r.sample(range(n),n) for j in range(5)]
    p=[[F(sum(a[i]==j for a in P),5) for j in range(n)] for i in range(n)]
    G=[[sum(p[i][a]*p[i][b] for i in range(n)) for b in range(n)] for a in range(n)]
    z=[r.choice(unit) for i in range(n)]
    d=[gs((p[i][a]*z[a][0],p[i][a]*z[a][1]) for a in range(n)) for i in range(n)]
    vals=[gm(z[a],gc(z[b])) for a,b in product(range(n),repeat=2)]
    left=gs((G[a][b]*v[0],G[a][b]*v[1]) for (a,b),v in zip(product(range(n),repeat=2),vals))
    ck('overlap_fourier',left==(sum(n2(v) for v in d),0))
    ck('overlap_mass',sum(sum(a) for a in G)==n)
    J=r.randrange(1,8);cl=[r.randrange(J) for b in range(n)]
    mass=sum(sum(p[i][a] for a in range(n) if cl[a]==j)**2 for i in range(n) for j in range(J))
    ck('cluster_weighted_floor',J*mass>=n)
    ck('diagonal_return',n2(gs(d))<=n*sum(n2(v) for v in d))
    T=[F(r.randrange(15),7) for i in range(n)];w=[abs(f()) for i in T];c=[f()-1 for i in T]
    ck('central_dominance',sum(a*b*c for a,b,c in zip(w,T,c))<=sum(a*b for a,b in zip(w,T)))
    s=[i for i in range(n) if w[i]>=F(1,2)]
    ck('fejer_middle',sum(T[i] for i in s)<=2*sum(a*b for a,b in zip(w,T)))
for N in (4,6,9,15,21,41):
 for _ in range(150):
    A=[[r.randrange(N) for i in range(6)] for j in range(4)]
    x=[r.randrange(N) for i in range(6)];l=[r.randrange(N) for j in range(4)]
    b=[sum(a*v for a,v in zip(row,x))%N for row in A]
    e=[sum(l[j]*A[j][i] for j in range(4))%N for i in range(6)]
    ck('row_containment',sum(a*b for a,b in zip(e,x))%N==sum(a*b for a,b in zip(l,b))%N)
    atoms=[r.randrange(3) for i in x]
    for j in range(3):
      inds=[i for i in range(6) if atoms[i]==j]
      if inds:x[inds[-1]]=(-sum(x[i] for i in inds[:-1]))%N
    w=[r.randrange(N) for j in range(3)]
    ck('atom_zero',sum(w[a]*v for a,v in zip(atoms,x))%N==0)
for _ in range(400):
    rho=F(r.randrange(1,10),10);c=[abs(f()) for i in range(8)];w=[rho+abs(f()) for i in c]
    ck('low_layer',rho*rho*sum(c)**2<=len(c)*sum((a*b)**2 for a,b in zip(w,c)))
    coeff=[rg() for k in range(4)]
    v=[gs(gm(coeff[k],unit[(j*k)%4]) for k in range(4)) for j in range(4)]
    ck('quad_parseval',sum(n2(a) for a in v)==4*sum(n2(a) for a in coeff))
def T(v):return 3*v[0]+2*v[1],4*v[0]+3*v[1]
def evolve(w,q,K):
    for a in w:K=ga(ga(T(K),a),gn(q))
    return K
for n in range(1,13):
 for _ in range(80):
    q,K=rg(),rg();w=[rg() for i in range(n)];z=(0,0);Z=[z]*n;P=evolve([q]*n,z,z);W=evolve(w,z,z);AK=evolve(Z,z,K)
    ck('affine_split',evolve(w,q,K)==ga(ga(AK,W),gn(P)))
    ck('geom_power',ga(AK,gn(K))==evolve([ga(T(K),gn(K))]*n,z,z))
    u=rg()
    ck('geom_add',evolve([ga(q,u)]*n,z,z)==ga(P,evolve([u]*n,z,z)))
    ck('geom_neg',evolve([gn(q)]*n,z,z)==gn(P))
    # construct exact selected word with forced total P by choosing final free innovation
    ww=w[:-1]+[ga(P,gn(T(evolve(w[:-1],z,z))))];ck('fold_forward',evolve(ww,q,z)==z)
    # construct closed path with arbitrary K then verify shifted q as image witness
    ww=w[:-1]+[ga(ga(K,q),gn(T(evolve(w[:-1],q,K))))];qc=ga(q,gn(ga(T(K),gn(K))))
    ck('fold_reverse',evolve(ww,q,K)==K and evolve(ww,z,z)==evolve([qc]*n,z,z))
    p=r.sample(range(n),n);ck('cyclic_sum',gs(ga(w[p[i]],gn(w[i])) for i in range(n))==z)
    a,b,c,d=[rg() for i in range(4)];rr=ga(b,gn(a));d=ga(c,rr)
    ck('seam_offset',ga(b,gn(d))==ga(a,gn(c)))
    ck('transported_diff',ga(ga(T(b),d),gn(ga(T(a),c)))==ga(T(rr),ga(d,gn(c))))
# negative controls: invalid rank/coefficient, non-orthogonal quadrature, ignore common q
ck('negative_no_floor',sum(e>1 for e in [3,4])*1**2>sum(w*w*e*e for w,e in zip([0,0],[3,4])))
ck('negative_signed_return',(-1)*(-1)>-1)
ck('negative_bad_quadrature',4*n2(gs([(1,0)]*4))!=4*sum(n2(a) for a in [(1,0)]*4))
ck('negative_missing_q',evolve([(1,0)],(0,0),(0,0))!=(0,0))
print('PASS exact finite independent cases',sum(counts.values()),sorted(counts.items()))
