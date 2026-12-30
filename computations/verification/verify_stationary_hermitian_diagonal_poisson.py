#!/usr/bin/env python3
"""Finite constituent checks, not a proof of the measure/operator theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, combinations, combinations_with_replacement, product
from fractions import Fraction as Q
from math import factorial, prod
import random, json
import mpmath as mp
rng=random.Random(30122026)
mp.mp.dps=75

def ga(a,b):return (a[0]+b[0],a[1]+b[1])
def gm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gc(a):return (a[0],-a[1])
def gs(a,k):return (a[0]*k,a[1]*k)
def gdet(M):
    n=len(M);s=(0,0)
    for p in permutations(range(n)):
        v=(1,0)
        for i,j in enumerate(p):v=gm(v,M[i][j])
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        s=ga(s,gs(v,sign))
    return s

def ddet(M):
    n=len(M);M=[list(map(Q,r)) for r in M];d=Q(1)
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return Q(0)
        if i!=j:M[i],M[j]=M[j],M[i];d=-d
        q=M[j][j];d*=q
        for i in range(j+1,n):
            c=M[i][j]/q
            for k in range(j+1,n):M[i][k]-=c*M[j][k]
            M[i][j]=Q(0)
    return d

def gaussian_minors():
    checks=zero=0
    for n in range(0,7):
        for _ in range(14):
            r=rng.randint(1,4)
            F=[[(rng.randint(-2,2),rng.randint(-2,2)) for _ in range(r)]for _ in range(n)]
            G=[[sum_gaussian(gm(x,gc(y)) for x,y in zip(F[i],F[j])) for j in range(n)]for i in range(n)]
            for d in (0,1,3):
                lhs=gdet([[ga(G[i][j],(d if i==j else 0,0)) for j in range(n)]for i in range(n)])
                rhs=(0,0)
                for k in range(n+1):
                    for S in combinations(range(n),k):
                        m=gdet([[G[i][j] for j in S]for i in S]);assert m[1]==0 and m[0]>=0
                        zero+=m[0]==0
                        rhs=ga(rhs,gs(m,d**(n-k)))
                assert lhs==rhs;checks+=1
    return checks,zero

def sum_gaussian(seq):
    s=(0,0)
    for x in seq:s=ga(s,x)
    return s

def sample_positivity():
    checks=tracechecks=0
    for _ in range(80):
        m=rng.randint(2,5);rank=rng.randint(1,4)
        F=[[rng.randint(-3,3)for _ in range(rank)]for _ in range(m)]
        G=[[sum(a*b for a,b in zip(u,v))for v in F]for u in F]
        rho=max(G[i][i] for i in range(m))+rng.randint(0,3)
        ww=[rng.randint(1,5)for _ in range(m)];w=[Q(v,sum(ww)) for v in ww]
        z=[rng.randint(-3,3)for _ in range(m)]
        off=sum(w[i]*w[j]*z[i]*G[i][j]*z[j]for i in range(m)for j in range(m))
        assert off>=0
        for n in (1,2,3,4):
            av=Q(0)
            for I in product(range(m),repeat=n):
                q=sum(z[I[i]]*z[I[j]]*(rho if i==j else G[I[i]][I[j]])for i in range(n)for j in range(n))
                assert q>=0
                av+=prod(w[i]for i in I)*q
            rhs=n*rho*sum(w[i]*z[i]**2 for i in range(m))+n*(n-1)*off
            assert av==rhs;checks+=1
        tr=sum(w[i]*G[i][i]for i in range(m))
        for label in product(range(2),repeat=m):
            compressed=Q(0)
            for j in (0,1):
                S=[i for i in range(m) if label[i]==j]
                if S:compressed+=sum(w[i]*w[k]*G[i][k]for i in S for k in S)/sum(w[i]for i in S)
            assert 0<=compressed<=tr<=rho;tracechecks+=1
    return checks,tracechecks

V=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(3,5),Q(4,5)),(Q(-4,5),Q(3,5)),(Q(-1),Q(0))]
def integrate_site_minor(G,w,n,d):
    m=len(G);total=Q(0)
    for I in combinations_with_replacement(range(m),n):
        cnt=[I.count(i)for i in range(m)]
        mult=factorial(n)//prod(factorial(c)for c in cnt)
        M=[[G[i][j]+(d if u==v else 0)for v,j in enumerate(I)]for u,i in enumerate(I)]
        a=ddet(M);assert a>=0
        total+=mult*prod(w[i]**cnt[i] for i in range(m))*a
    return total

def poisson_factor():
    cases=coeffs=0
    for _ in range(48):
        m=rng.randint(2,4);vs=[rng.choice(V)for _ in range(m)]
        lam=rng.choice([Q(0),Q(1,7),Q(1,3),Q(1),Q(2)])
        rho=lam+rng.choice([Q(0),Q(1,4),Q(2,3),Q(1)])
        d=rho-lam;ww=[rng.randint(1,5)for _ in range(m)];w=[Q(v,sum(ww))for v in ww]
        G=[[lam*sum(a*b for a,b in zip(u,v))for v in vs]for u in vs]
        F=[[sum(w[k]*lam*vs[k][i]*vs[k][j]for k in range(m))for j in range(2)]for i in range(2)]
        can=[integrate_site_minor(G,w,k,Q(0)) for k in range(6)]
        assert can[0]==1 and can[1]==sum(F[i][i]for i in range(2))==lam
        assert can[2]/2==ddet(F) and all(c==0 for c in can[3:])
        for n in range(6):
            actual=integrate_site_minor(G,w,n,d)/factorial(n)
            expected=sum(can[k]/factorial(k)*d**(n-k)/factorial(n-k)for k in range(n+1))
            assert actual==expected;coeffs+=1
        cases+=1
    roots=0
    for lam in [Q(3,2),Q(2),Q(7,3),Q(9),Q(17,2)]:
        z=1-1/lam
        assert 0<z<1 and 1+(z-1)*lam==0
        roots+=1
    return cases,coeffs,roots

def I(a,l):return l/a-(-mp.expm1(-2*a*l))/(2*a*a)
def stepenergy(a,intervals):
    z=mp.mpf('0')
    for i,(l,r,p) in enumerate(intervals):
        z+=p*p*I(a,r-l)
        for t,u,q in intervals[i+1:]:
            z+=2*p*q*mp.exp(-2*a*(t-r))*(-mp.expm1(-2*a*(r-l)))*(-mp.expm1(-2*a*(u-t)))/(4*a*a)
    return z

def polar_pair():
    checks=direct=sharp=0
    for _ in range(160):
        n=rng.randint(1,6);a=mp.mpf(rng.randint(1,20))/7
        lam=mp.mpf(rng.randint(1,20))/20
        ds=[mp.mpf(rng.randint(1,10))/10 for _ in range(n)]
        lens=[mp.mpf(rng.randint(1,10))/11 for _ in range(n)]
        scale=lam/sum(d*l for d,l in zip(ds,lens));lens=[l*scale for l in lens]
        x=mp.mpf(-1);intervals=[]
        for d,l in zip(ds,lens):
            intervals.append((x,x+l,d));x+=l+mp.mpf(rng.randint(0,8))/10
        J=stepenergy(a,intervals);D=I(a,mp.mpf(1))-J
        assert J<=I(a,lam)+mp.mpf('1e-68')
        assert D+mp.mpf('1e-68') >= (1-lam)*I(a,mp.mpf(1))
        checks+=1
        if _<24:
            # Independent integral: inner exponential antiderivative evaluated with t on either side of x.
            def inner(x,l,r):
                if x<=l:return (mp.exp(-2*a*(l-x))-mp.exp(-2*a*(r-x)))/(2*a)
                if x>=r:return (mp.exp(-2*a*(x-r))-mp.exp(-2*a*(x-l)))/(2*a)
                return (2-mp.exp(-2*a*(x-l))-mp.exp(-2*a*(r-x)))/(2*a)
            JJ=sum(p*q*mp.quad(lambda x:inner(x,t,u),[l,r])for l,r,p in intervals for t,u,q in intervals)
            assert abs(JJ-J)<mp.mpf('1e-65');direct+=1
    for a in map(mp.mpf,['0.125','0.5','2','7']):
        for ep in map(mp.mpf,['0.1','0.01','0.001','0.00001','0.0000001']):
            q=[(mp.mpf(0),1-ep,mp.mpf(1)),(mp.mpf(1),1+ep,mp.mpf(1))]
            D=I(a,mp.mpf(1))-stepenergy(a,q)
            exact=(-mp.expm1(-2*a*(1-ep)))*mp.expm1(-2*a*ep)**2/(2*a*a)
            assert abs(D-exact)<mp.mpf('1e-65') and D>0
            sharp+=1
    return checks,direct,sharp

if __name__=='__main__':
    g,z=gaussian_minors();s,tr=sample_positivity();p,c,r=poisson_factor();q,di,sh=polar_pair()
    print(json.dumps(dict(gaussian_integer_diagonal_shift=g,zero_minors=z,iid_quadratic_exact=s,partition_trace_exact=tr,poisson_gram_local_factorizations=p,factorial_series_coefficients_exact=c,overcontraction_pgf_roots=r,submass_pair_extrema=q,independent_quadrature=di,sharp_split_deficits=sh),sort_keys=True))
