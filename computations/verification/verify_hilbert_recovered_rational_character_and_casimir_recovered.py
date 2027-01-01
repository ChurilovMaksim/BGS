#!/usr/bin/env python3
"""Fresh exact finite proof controls: rational character highest-weight/length
boundary, two independent determinant forms, skew dual-Cauchy signs, and Casimir
regions. No claim to recreate lost predecessor receipts or prove global heat.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,sys,itertools,random,math
from fractions import Fraction as Q
rng=random.Random(2658)
def det(M):
    M=[[Q(x) for x in row]for row in M];n=len(M);d=Q(1)
    for i in range(n):
        k=next((k for k in range(i,n) if M[k][i]),None)
        if k is None:return Q(0)
        if k!=i:M[k],M[i]=M[i],M[k];d=-d
        c=M[i][i];d*=c
        for k in range(i+1,n):
            v=M[k][i]/c
            for j in range(i+1,n):M[k][j]-=v*M[i][j]
            M[k][i]=0
    return d
def hfun(xs,maxd):
    h=[Q(1)]+[Q(0)]*maxd
    for x in xs:
        for i in range(1,len(h)):h[i]+=x*h[i-1]
    return lambda k: Q(0) if k<0 else h[k]
def transpose(p):return tuple(sum(a>=j for a in p)for j in range(1,max(p,default=0)+1))
def skew(a,t,h):
    if len(t)>len(a) or any(t[i]>a[i] for i in range(len(t))):return Q(0)
    t=t+(0,)*(len(a)-len(t))
    return det([[h(a[i]-t[j]-i+j)for j in range(len(a))]for i in range(len(a))])
def parts(maxv,l):
    return [p for p in itertools.product(range(maxv+1),repeat=l) if all(p[i]>=p[i+1]for i in range(l-1))]
def part_random(l):
    return tuple(sorted((rng.randint(1,4)for _ in range(l)),reverse=True))
cases=boundary=partialfrac=bad_sign=0
for N in range(1,8):
 for it in range(65):
    r=rng.randint(0,N);s=N-r if it%3==0 else rng.randint(0,N-r)
    alpha=part_random(r);beta=part_random(s)
    xs=tuple(Q(j+2,j+1) for j in range(N));ys=tuple(1/x for x in xs)
    h,hh=hfun(xs,25),hfun(ys,25)
    lam=alpha+(0,)*(N-r-s)+tuple(-z for z in reversed(beta))
    alt=det([[x**(lam[i]+N-1-i)for x in xs]for i in range(N)])/det([[x**(N-1-i)for x in xs]for i in range(N)])
    # Direct composite determinant.
    J=det([[hh(beta[s-1-i]+i-j)for j in range(r+s)]for i in range(s)]+[[h(alpha[i]-i+j-s)for j in range(r+s)]for i in range(r)])
    # Independent skew sum over Laplace complementary columns (exact).
    R=Q(0);wrong=Q(0)
    for I in itertools.combinations(range(1,r+s+1),r):
        tau=tuple(s+k-j for k,j in enumerate(I,1));tau=tuple(t for t in tau if t)
        term=skew(alpha,tau,h)*skew(beta,transpose(tau),hh)
        R+=(-1)**sum(tau)*term;wrong+=term
    assert alt==J==R,(N,alpha,beta,alt,J,R)
    if wrong!=alt:bad_sign+=1
    cases+=1;boundary+=r+s==N
    # Positive/negative complete functions in the exact interpolation range.
    for k in range(1-N,9):
        D=[math.prod(xs[a]-xs[b]for b in range(N)if b!=a)for a in range(N)]
        assert h(k)==sum(x**(k+N-1)/d for x,d in zip(xs,D))
        assert hh(k)==(-1)**(N-1)*math.prod(xs)*sum(x**(-k-1)/d for x,d in zip(xs,D))
        partialfrac+=2
casimir=0
for N in range(1,70):
 for _ in range(60):
    lam=sorted((rng.randint(-30,30)for i in range(N)),reverse=True)
    mid=(N-1)//2;m=lam[mid]
    dif=[x-m for x in lam]
    D=sum(abs(x)for x in dif);b=Q(sum(dif),N)
    k=[lam[i]-lam[i+1]for i in range(N-1)]
    j=[min(i,N-i)for i in range(1,N)]
    assert sum(a*g for a,g in zip(j,k))==D
    c=Q(sum(l*l+(N-1-2*i)*l for i,l in enumerate(lam)),N)
    l=max(sum(x>0 for x in dif),sum(x<0 for x in dif))
    assert c >= (m+b)**2+Q(D*D,N*N)+max(Q(D,2),D-Q(D*D,N),(1-Q(l,N))*D)
    casimir+=1
print(json.dumps(dict(status='PASS',scope='exact finite rational highest weights, mixed Jacobi-Trudi/Laplace, Casimir edges; no native spectral heat conclusion',character_cases=cases,full_length_boundary_cases=boundary,partial_fraction_cases=partialfrac,sign_adverse_rejected=bad_sign,casimir_cases=casimir),sort_keys=True,indent=2))
