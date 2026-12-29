#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite independent arithmetic controls for the affine-line transfer.
The external Roy estimate, analytic Rouche step and asymptotic margins are
mathematical inputs, not certified by these finite checks.
"""
from fractions import Fraction as Q
from itertools import product, permutations
import random
import json
from math import ceil

rng=random.Random(30122026)

def degree_checks():
    a=b=0
    for N in [41,101,1681,68921,2825761]:
        J=N*(N-1); J1=(7*N*N+15)//16
        assert 2*J1<=J
        for d in [0,1,N//8]:
            assert Q(7*N,2)*d<=J1
            a+=1
        for R in [1,2,3,7,10,20,50,100]:
            F=N**(2*R); J=(2*N+1)*R*F; Jc=(N+1)*R*N**R
            assert 2*Jc<=J
            # symbolic loss majorants, avoiding the astronomically huge Roy terms
            assert J>=N and J>=R
            assert Jc*N*N*(R+1)<=2*J**4
            b+=1
    return a,b

def mod2(z):return z[0]*z[0]+z[1]*z[1]

def ratio_tests():
    factors=0; cases=0
    for _ in range(200):
        T=Q(rng.randint(1,8),1000)
        polys=[]
        for k in range(rng.randint(1,12)):
            roots=[]
            for j in range(rng.randint(1,8)):
                z=(Q(rng.randint(-10,30),1000),Q(rng.randint(-5,5),1000))
                assert z!=(Q(1),Q(0))
                roots.append(z)
            polys.append(roots)
        J=max(map(len,polys)); K=len(polys);rho=T/(8*K*J)
        assert 2*rho*sum(map(len,polys))<=T/4
        # Midpoint grid; choose an exact rational point outside every disk.
        points=(T*Q(2*i+1,2*64*K*J) for i in range(64*K*J))
        t=next(t for t in points if all(mod2((t-z[0],z[1]))>=rho*rho for zs in polys for z in zs))
        for roots in polys:
            ratio=Q(1)
            for z in roots:
                a=mod2((t-z[0],z[1])); b=mod2((1-z[0],z[1])); assert b>0
                assert a/b>=rho*rho/4
                ratio*=a/b;factors+=1
            assert ratio>=(rho/2)**(2*J)
        cases+=1
    return cases,factors

def pair_add(a,b):return(a[0]+b[0],a[1]+b[1])
def pair_mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pair_scale(a,b):return(a[0]*b,a[1]*b)
def pair_conj(a):return(a[0],-a[1])
def newton(c,M):
    N=len(c)-1;p=[(N,0)]
    for m in range(1,M+1):
        v=pair_scale(c[m],m) if m<=N else (0,0)
        for j in range(1,min(m-1,N)+1):v=pair_add(v,pair_mul(c[j],p[m-j]))
        p.append(pair_scale(v,-1))
    return p

def affine_checks():
    checks=0
    for N in range(5,20,2):
        for _ in range(20):
            J=rng.randint(1,(N-1)//2-1)
            cn=rng.choice([(1,0),(-1,0),(0,1),(0,-1)])
            c=[]
            for s in range(2):
                cc=[(0,0)]*(N+1);cc[0]=(1,0);cc[N]=cn
                for j in range(1,(N-1)//2+1):
                    cc[j]=c[0][j] if s and j<=J else (rng.randint(-5,5),rng.randint(-5,5))
                    cc[N-j]=pair_mul(cn,pair_conj(cc[j]))
                c.append(cc)
            p0=newton(c[0],J);p1=newton(c[1],J)
            t=Q(rng.randint(0,10),10)
            ct=[pair_add(pair_scale(a,1-t),pair_scale(b,t))for a,b in zip(*c)]
            assert all(ct[N-j]==pair_mul(cn,pair_conj(ct[j])) for j in range(N+1))
            assert newton(ct,J)==p0==p1
            checks+=1
    return checks

def profile_checks():
    checks=0
    for N in range(2,7):
        for R in range(1,4):
            for u in product(range(-R,R+1),repeat=N):
                if sum(map(abs,u))>R or len(set(u))==1:continue
                O=set(permutations(u));a=max(0,-min(u))
                assert len(O)<=N**R
                assert all(min(v)+a>=0 and max(N*a,sum(v)+N*a)<=(N+1)*R for v in O)
                assert len(O)*max(N*a,sum(u)+N*a)<=(N+1)*R*N**R
                checks+=1
    # Countable charge-caps exclusion budget: finite partial sums and exact infinite sum.
    partials=0
    for K in range(1,101):
        assert sum(Q(1,2**(R+3)) for R in range(1,K+1))==Q(1,8)*(1-Q(1,2**K))
        assert Q(1,4)+sum(Q(1,2**(R+3)) for R in range(1,K+1))<Q(3,8)
        partials+=1
    return checks,partials

x,y=degree_checks();a,b=ratio_tests();c=affine_checks();d,e=profile_checks()
print(json.dumps({'two_reading_degree_margins':x,'charge_degree_margins':y,'root_exclusion_cases':a,'exact_root_factor_ratios':b,'affine_self_inverse_prefix_checks':c,'signed_profile_orbit_degree_checks':d,'countable_exclusion_partial_sums':e},sort_keys=True))
