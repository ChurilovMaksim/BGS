#!/usr/bin/env python3
"""Independent exact raw-Weyl coefficient-space energy and cyclotomic averaging controls."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as F
from collections import Counter,defaultdict
from cmath import exp
from math import pi
import json
cnt=Counter()
def ck(v,s):
    if not v: raise ArithmeticError(s)
    cnt[s]+=1
def C(z,N):return ((3*z[0]+4*z[1])%N,(2*z[0]+3*z[1])%N)
def wp(z,v,N):return (z[0]*v[1]-z[1]*v[0])%N
r={k:v for a,v in ((0,4),(1,2),(6,-1),(7,-2),(8,-1))for k in {a,-a}}
c={}
for a in (-1,0,1):
 for k in range(-9,10):
    if not a: v=(100*r.get(k,0)+2000*(abs(k)==7)-400*(k==0),5*(r.get(k+1,0)-r.get(k-1,0)))
    else:v=(-3*r.get(k,0),-4*a*r.get(k,0))
    if v!=(0,0):c[a,k]=v
ck(len(c)==32 and sum(abs(x)+abs(y)for x,y in c.values())<8000,'full-native-support-and-operator-norm')
for n in (1,2,3):
 N=41**n; T=5*41**(n-1)
 mod={tuple(a%N for a in v):v for v in c}; col=[]
 for v in c:
    u=tuple(a%N for a in v); z=C(u,N);k=1
    while z!=u:
     if z in mod: col.append((v,mod[z],k))
     z=C(z,N);k+=1
    ck(k==T,'exact-primitive-period')
 ck(set(col)=={((1,-1),(-1,-1),1),((-1,1),(1,1),1),((-1,-1),(1,-1),T-1),((1,1),(-1,1),T-1)},'only-four-directed-collisions')
def control(n,q,xs):
 N=41**n;T=5*N//41;m=T*q; inv=pow(4,-1,N)
 a=[(x,(xs[(j+1)%m]-3*x)*inv%N)for j,x in enumerate(xs)]
 ck(a[0]==(0,0),'actual-closed-gauge')
 v=[C(z,N)for z in a];b=[(a[(j+1)%m][1]-zz[1])%N for j,zz in enumerate(v)]
 ck(all(aa[0]==cc[0]for aa,cc in zip(a[1:]+a[:1],v)) and all((4*b[j]-xs[(j+2)%m]+6*xs[(j+1)%m]-xs[j])%N==0 for j in range(m)),'direct-one-axis-recurrence')
 S=sum(bool(z)for z in b)
 def dd(z):return 0 if z%N==0 else 41 if z%(N//41)==0 else 40
 def chi(z):return 40-dd(z)
 X=sum(xs[j]!=xs[(j+h*T)%m] for j in range(m)for h in range(q))
 D=sum(b[j]!=b[(j+h*T)%m]for j in range(m)for h in range(q))
 ck(D<=3*X,'cocycle-mismatch')
 L=0
 for lab,(cx,cy)in c.items():
    z=[wp(zz,lab,N)for zz in v]
    L+=(cx*cx+cy*cy)*sum(dd(zk-z[(j+h*T)%m])for j,zk in enumerate(z)for h in range(q))
 J=sum(dd(wp(v[j],(1,-1),N)-wp(v[(j+h*T+1)%m],(-1,-1),N))for j in range(m)for h in range(q))
 ck(40*6480000*X<=L and J<=41*(q*S+2*X),'independent-Galois-projection-inequalities')
 # Direct energy, from the raw Weyl coefficient in each actual output cell; no singleton/collision aggregation imported.
 buckets=defaultdict(list); labels={u:(u[0]%N,u[1]%N) for u in c}
 for j in range(m-1,-1,-1):
    for u,cc in c.items():
       buckets[labels[u]].append((cc,wp(v[j],u,N)))
       labels[u]=C(labels[u],N)
 direct=0; ordinary=0.0
 for terms in buckets.values():
    direct+=sum((ax*bx+ay*by)*(40-chi(s-t))for (ax,ay),s in terms for (bx,by),t in terms)
    bare=complex(sum(x for (x,y),t in terms),sum(y for (x,y),t in terms))
    marked=sum(complex(x,y)*exp(2j*pi*t/N)for (x,y),t in terms)
    ordinary+=abs(bare)**2-abs(marked)**2
 ck(direct==L-112*J,'direct-raw-Weyl-Galois-energy-vs-budget')
 dm=max(sum(bool(b[r+h*T])for h in range(q))for r in range(T))
 ck(D>=2*(q-dm)*S,'sparse-mismatch-lower-bound')
 if S and q>=2 and dm<q:
    ck(direct>0,'strict-common-sign')
    if all(z%(N//41)==0 for z in b):
        ck(ordinary>=(4000**2/2000)*S-1e-4,'unaveraged-pure-high-positive-margin')
 if q==1 and S:
    ck(direct<0,'opposite-first-revival-sign-control')
 if not S:ck(direct==0 and abs(ordinary)<.001,'neutral-control')
for n,qs in ((1,(1,2,3,7,11,12,13,14)),(2,(1,2,3))):
 N=41**n;T=5*N//41
 for q in qs:
  m=T*q
  for s,a in ((0,0),(2,1),(3,2),(m-2,6*(N//41)),(2,9*(N//41)),(3,14*(N//41))):
    x=[0]*m;x[s]=a%N;control(n,q,x)
eta=F(112*41,40)/(2*1800**2-F(224*41,40));ck(eta==F(287,16199426) and 37629<2/(3*eta)<37630,'sharp-integer-threshold')
K=(2*1800**2*F(8,41**2)-1600)*F(2,3)-800*14
ck(K==F(41819200,5043) and K>8000,'unaveraged-exact-margin')
ck(704000*41**44<10**80<=704000*41**48 and 2*64<=22*6,'finite-literal-remainder-cutoff')
print(json.dumps(dict(sorted(cnt.items())),indent=2))
