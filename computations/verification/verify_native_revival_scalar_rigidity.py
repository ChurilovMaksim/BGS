#!/usr/bin/env python3
"""Independent full-Weyl Gram, exact recurrence/closure and literal Taylor controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import gcd
import random,json
ct=Counter(); rng=random.Random(2773)
r={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
coef={}
for b in range(-9,10):
    c=(100*r.get(b,0)+2000*(abs(b)==7)-400*(b==0),5*(r.get(b+1,0)-r.get(b-1,0)))
    if c!=(0,0):coef[0,b]=c
    if b in r:
        for a in (1,-1):coef[a,b]=(-3*r[b],-4*a*r[b])
u,v=(1,-1),(-1,-1)
def C(v,N):return ((3*v[0]+4*v[1])%N,(2*v[0]+3*v[1])%N)
def om(a,b,N):return (a[0]*b[1]-a[1]*b[0])%N
def ds(t,N):
    t%=N
    return 0 if not t else (41 if t%(N//41)==0 else 40)
def norm(c):return c[0]**2+c[1]**2
def dot(c,d):return c[0]*d[0]+c[1]*d[1]
def labels(N,T):
    cur={k:(k[0]%N,k[1]%N) for k in coef}; forward=[]
    for i in range(T):
        forward.append(cur);cur={k:C(w,N) for k,w in cur.items()}
    assert cur==forward[0]
    return forward
for n in (1,2,3):
    N=41**n; T=5*N//41
    ll=labels(N,T); rev={x:k for k,x in ll[0].items()}; pairs=set()
    for j in range(1,T):
        for k,pos in ll[j].items():
            if pos in rev:pairs.add((k,rev[pos],j))
            ct['literal_support_orbit_positions']+=1
    assert pairs=={(u,v,1),(( -u[0],-u[1]),(-v[0],-v[1]),1),
                   (v,u,T-1),((-v[0],-v[1]),(-u[0],-u[1]),T-1)}
assert len(coef)==32 and coef[u]==(-6,-8) and coef[v]==(-6,8) and norm(coef[0,7])==1800**2
def path(x,N):
    m=len(x); i4=pow(4,-1,N)
    p=[(x[t],i4*(x[(t+1)%m]-3*x[t])%N) for t in range(m)]
    b=[i4*(x[(t+2)%m]-6*x[(t+1)%m]+x[t])%N for t in range(m)]
    assert p[0]==(0,0)
    for t in range(m):
        z=C(p[t],N); assert (z[0],(z[1]+b[t])%N)==p[(t+1)%m]
    return p,b
# Exhaust all closed vertical words at the first literal bare recurrence N=41.
for vec in product(range(41),repeat=3):
    x=[0,0,*vec]; p,b=path(x,41)
    j=0
    for i in range(5):
        h=(om(C(p[i],41),u,41)-om(C(p[(i+1)%5],41),v,41))%41
        assert h==b[i]; j+=ds(h,41)
    assert (j==0)==(not any(b));ct['first_revival_exhaustive_closed_words']+=1
eta=F(287,16200000); ep=F(287,16199426)
assert ep==eta/(1-2*eta) and 37629<2/(3*ep)<37630
for n,qlist in [(1,(1,2,3,7,11,12,13,14)),(2,(1,2,3))]:
    N=41**n; T=5*N//41; ll=labels(N,T); i4=pow(4,-1,N)
    for q in qlist:
        m=q*T
        for form in range(6):
            if form==0:x=[0]*m
            if form==1:x=[0]*m;x[2]=N//41
            if form==2:x=[0,0]+[rng.randrange(N) for _ in range(m-2)]
            if form==3:x=[0,0]+[rng.randrange(41)*(N//41) for _ in range(m-2)]
            if form==4:x=([0,0]+[rng.randrange(N) for _ in range(T-2)])*q
            if form==5:
                x=[0]*m
                for _ in range(1+m//6): x[rng.randrange(2,m)]=rng.randrange(N)
            p,b=path(x,N); z=[{k:om(C(c,N),k,N) for k in coef} for c in p]
            full=defaultdict(list)
            for i in range(m):
                for k,cc in coef.items():
                    full[ll[(m-1-i)%T][k]].append((cc,z[i][k]))
            gram40=0
            for terms in full.values():
                for (cc,s),(dd,t) in product(terms,repeat=2):
                    gram40+=dot(cc,dd)*ds(s-t,N);ct['complete_weyl_gram_entries']+=1
            L=Counter();J=X=Db=0;S=sum(c!=0 for c in b); dstar=0
            for r0 in range(T):
                dstar=max(dstar,sum(b[i]!=0 for i in range(r0,m,T)))
                for i,j in product(range(r0,m,T),repeat=2):
                    for k in coef:L[k]+=ds(z[i][k]-z[j][k],N)
                    J+=ds(z[i][u]-z[(j+1)%m][v],N);X+=int(x[i]!=x[j]);Db+=int(b[i]!=b[j])
            budget40=sum(norm(coef[k])*L[k] for k in coef)-112*J
            assert gram40==budget40
            assert 40*X<=L[0,7] and 40*X<=L[0,-7]
            assert Db<=3*X and J<=41*(q*S+2*X) and Db>=2*(q-dstar)*S
            if q>=2 and 2*(q-dstar)>3*ep*q:assert (gram40>0)==(S>0)
            if q==1:assert (gram40<0)==(S>0)
            if form==4 and q%41:assert (gram40<0)==(S>0)
            ct['full_galois_budget_and_sign_controls']+=1
# All binary indicator pairs at q<=14: majority and hole bounds.
for q in range(1,15):
    for l in range(1<<q):
        n=l.bit_count(); miss=2*n*(q-n)
        assert q*min(n,q-n)<=miss
        if n<q:assert miss>=2*n
        ct['exact_class_mismatch_coefficients']+=1
assert F(6480000*8,1681)*F(2,3)-1600*F(2,3)-11200 == F(41819200,5043)>8000
for n in range(1,12):
    N=41**n
    assert 704000*N**4<10**80 and 5*N//41*14<2*N
    ct['literal_tower_all_words_cubic_margins']+=1
# Bare adjoint fixed-set trace: annihilator = image, also a nontrivial partial-kernel level.
for N,clocks in [(41,(1,2,5,11,55)),(9,(1,2,3,6,9))]:
    coords=list(product(range(N),repeat=2))
    for m in clocks:
        def power(v):
            for _ in range(m):v=C(v,N)
            return v
        off=lambda a,b:((a[0]-b[0])%N,(a[1]-b[1])%N)
        ker={a for a in coords if power(a)==a};im={off(power(a),a) for a in coords}
        for a in coords:
            assert (a in im)==all(om(a,k,N)==0 for k in ker)
            ct['direct_bare_trace_endpoint_tests']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
