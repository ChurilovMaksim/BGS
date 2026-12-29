#!/usr/bin/env python3
"""Exact finite controls: elementary multiplicity counting, translated Fejer majorants
for complex rational circle spectra, Gram bounds, scalar moment repair, a genuine
finite native near-revival control (norm bound only), and the endpoint alias witness.
No finite sample certifies a limiting Haar law, BGS, or an exact large-N grid cap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import lcm
import json

def cmul(z,w):
    a,b=z;c,d=w;return a*c-b*d,a*d+b*c

def csq(z):return z[0]*z[0]+z[1]*z[1]

def cpow(z,n):
    if n<0:return cpow((z[0],-z[1]),-n)
    t=(Q(1),Q(0))
    while n:
        if n&1:t=cmul(t,z)
        z=cmul(z,z);n//=2
    return t

def lin(A,b):
    aug=[list(r)+[v] for r,v in zip(A,b)]
    for j in range(len(b)):
        i=next(i for i in range(j,len(b)) if aug[i][j])
        aug[j],aug[i]=aug[i],aug[j]
        a=aug[j][j]; aug[j]=[x/a for x in aug[j]]
        for k,r in enumerate(aug):
            if k!=j:
                c=r[j];aug[k]=[x-c*y for x,y in zip(r,aug[j])]
    return [r[-1] for r in aug]

def run():
    if not __debug__:
        raise RuntimeError("Run without -O: mathematical assertions must be active.")
    totals={}
    nc=0
    for M in range(1,10):
        for X in (11,39,133):
            ds=[sum(x%k==0 for k in range(1,M+1)) for x in range(1,X+1)]
            for r in (2,3,4):
                terms=[lcm(*u) for u in product(range(1,M+1),repeat=r)]
                p=sum(d**r for d in ds)
                assert p==sum(X//l for l in terms)
                assert Q(p,X)<=sum((Q(1,l) for l in terms),Q())
                nc+=1
    totals['restricted_divisor_lcm_moments']=nc
    models=[
      (((Q(3,5),Q(4,5)),Q(2,7)),((Q(-5,13),Q(12,13)),Q(4,7)),((Q(0),Q(1)),Q(1,7))),
      (((Q(1),Q(0)),Q(1,4)),((Q(0),Q(1)),Q(1,4)),((Q(-1),Q(0)),Q(1,4)),((Q(0),Q(-1)),Q(1,4))),
    ]
    nshift=ngram=nholder=0
    for model in models:
        @lru_cache(None)
        def phi(h):
            vals=[(cpow(z,h),w) for z,w in model]
            return tuple(sum((z[k]*w for z,w in vals),Q()) for k in (0,1))
        @lru_cache(None)
        def a(h):return csq(phi(h))
        for B,k,b,c in product((3,4,7,10),(1,2,3,5),(-13,0,9),(-11,0,17)):
            D=range(c-B//2,c-B//2+B); n=2*B
            loc=sum(a(b+k*d) for d in D)
            tri=sum(Q(n-abs(u),n)*a(b+k*(c+u)) for u in range(1-n,n))
            central=sum(Q(n-abs(u),n)*a(k*u) for u in range(1-n,n))
            assert 0<=loc<=2*tri<=2*central<=2*(1+2*sum(a(k*t) for t in range(1,2*B+1)))
            nshift+=1
        for d,m in product((-9,0,1,7,13),(2,3,6,9)):
            E=[sum(a((s-t)*d) for s in range(m+1) if s!=t) for t in range(m+1)]
            assert sum(E)==2*sum((m+1-k)*a(k*d) for k in range(1,m+1))
            assert sum(E)/(m+1)<=max(E)<=2*sum(a(k*d) for k in range(1,m+1))
            ngram+=1
        for M,X,r in product((2,4,7),(9,20,39),(2,3,4)):
            w=[a(t) for t in range(1,X+1)]
            ds=[sum(t%k==0 for k in range(1,M+1)) for t in range(1,X+1)]
            assert sum(z*d for z,d in zip(w,ds))**r<=sum(w)**(r-1)*sum(d**r for d in ds)
            nholder+=1
    totals.update(translated_offset_fejer_blocks=nshift,full_time_gram_controls=ngram,
                  exact_weighted_divisor_Holder_controls=nholder)
    nfix=0
    for P in (23,29,37):
        for small in (Q(1,80),-Q(1,100)):
            x=[Q(0)]*P;x[0]=1;x[1]=small;x[3]=small**2;x[9]=-small**3
            den=sum(y*y for y in x)
            def C(h):return sum(x[t]*x[(t+h)%P] for t in range(P))/den
            for j in (1,2,4,6):
                hs=list(range(-j,j+1)); delta=2*sum(abs(C(k)) for k in range(1,2*j+1)); assert 0<delta<Q(1,2)
                T=[[C(h-u) for u in hs] for h in hs]
                y=lin(T,[Q(h==0) for h in hs])
                assert y==y[::-1]
                err=sum(abs(t-Q(u==0)) for t,u in zip(y,hs))
                assert err<=delta/(1-delta)<1
                assert all(sum(z*C(h-u) for z,u in zip(y,hs))==Q(h==0) for h in hs)
                nfix+=1
    totals['positive_exact_toeplitz_spectral_repairs']=nfix
    ngrid=0
    for L,p in product((16,29,48),(9,13,31)):
        P=p*(L//p+1); k=P//p
        assert P>L
        for d in range(800,1040):
            if d%p:continue
            occ=len({a*d%P for a in range(P)})
            assert k*d%P==0 and occ<=P//p
            ngrid+=1
    totals['root_comb_endpoint_alias_negative_controls']=ngrid
    def mm(A,B,N):return tuple(tuple(sum(A[r][k]*B[k][c] for k in range(2))%N for c in range(2)) for r in range(2))
    def mp(A,n,N):
        ans=((1,0),(0,1))
        while n:
            if n&1:ans=mm(ans,A,N)
            A=mm(A,A,N);n//=2
        return ans
    I=((1,0),(0,1)); S=((3,4),(2,3))
    # Wiener norm <= 1 + 4*(1/10+1/100)+1/10+4/100 = 79/50.
    norm_bound=Q(1)+4*(Q(1,10)+Q(1,100))+Q(1,10)+Q(4,100)
    assert norm_bound==Q(79,50)
    for n in range(1,25):
        N=41**n; T=5*41**(n-1); d=9*T
        assert mp(S,T,N)==I and N<d<2*N and mp(S,T//5,N)!=I
        if n>1:assert mp(S,T//41,N)!=I
        loss=Q(d*N,10**80)*norm_bound
        assert 0<loss<Q(1,100)
    totals['actual_41_tower_finite_revival_bounds_n_1_through_24']=24
    totals['actual_row_modulus_n24_at_d_eq_45N_over_41_at_least']=str(1-loss)
    totals['scope']='Exact finite identities/controls; native finite lower estimates use indicated metaplectic and operator norm bounds, not evaluated eigenvectors or an asymptotic.'
    print(json.dumps(totals,sort_keys=True,indent=2))
if __name__=='__main__':run()
