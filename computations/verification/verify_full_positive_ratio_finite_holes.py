#!/usr/bin/env python3
"""Exact rational Toeplitz determinants (including coalescing poles) and finite ratio checks."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools as it
import json
from math import comb
from functools import lru_cache
import random
import sympy as sp
import numpy as np
def req(v,label):
    if not v:raise RuntimeError(label)
def det(M):
    # Gaussian elimination exactly over Q; no symbolic simplification assumptions.
    M=[list(map(Q,row)) for row in M];d=Q(1);n=len(M)
    for k in range(n):
        i=next((i for i in range(k,n)if M[i][k]),None)
        if i is None:return Q(0)
        if i!=k:M[i],M[k]=M[k],M[i];d=-d
        z=M[k][k];d*=z
        for i in range(k+1,n):
            v=M[i][k]/z
            if v:
                for j in range(k+1,n):M[i][j]-=v*M[k][j]
    return d
def signsort(L):return (-1)**sum(L[i]>L[j] for i in range(len(L))for j in range(i+1,len(L)))
def p1(A,C):
    v=(A-C)*(1-A*C)/(A*(1-A*A))
    return lambda n: (C/A if n==0 else Q(0))+v*A**abs(n)
def multihat(factors):
    t=sp.Symbol("t"); f=sp.Integer(1); mult={}
    for A,C,u in factors:
        a,c=sp.Rational(A.numerator,A.denominator),sp.Rational(C.numerator,C.denominator)
        f*= (1-c*u*t)*(t-c*u)/((1-a*u*t)*(t-a*u))
        for r in (1/(a*u),a*u):mult[r]=mult.get(r,0)+1
    f=sp.cancel(f)
    terms=[]
    for r,d in mult.items():
        g=sp.cancel((t-r)**d*f)
        req(not g.as_numer_denom()[1].subs(t,r)==0,("pole removal",r))
        for j in range(1,d+1):
            c=sp.diff(g,t,d-j).subs(t,r)/sp.factorial(d-j)
            req(c.is_Rational,("rational residue",r,j,c))
            terms.append((Q(c),Q(r),j))
    inf=sp.limit(f,t,sp.oo)
    req(sp.simplify(f-inf-sum(sp.Rational(c.numerator,c.denominator)/(t-sp.Rational(r.numerator,r.denominator))**j for c,r,j in terms))==0,"partial fraction reconstruction")
    @lru_cache(None)
    def hat(n):
        out=Q(inf) if n==0 else Q(0)
        for c,r,j in terms:
            if abs(r)>1 and n>=0:out+=c*(-r)**(-j)*comb(n+j-1,j-1)*r**(-n)
            if abs(r)<1 and n<=-j:out+=c*comb(-n-1,j-1)*r**(-n-j)
        return out
    return hat
def run():
    ct=0;ident=0;zero=0;multi=0;rank=0;bad=0;spec=0
    for A,C in ((Q(1,3),Q(2,3)),(Q(2,7),Q(5,7)),(Q(3,5),Q(4,5))):
        hat=p1(A,C)
        exact=multihat([(A,C,1)])
        req(all(hat(n)==exact(n) for n in range(-15,16)),"single Laurent residue")
        for N in range(2,10):
            S=list(range(N))
            got=det([[hat(i-j)for j in S]for i in S])
            target=1+(A-C)**2*(1-C**(2*N))/((1-A*A)*(1-C*C))
            req(got==target,("identity coeff",N,A,C));ident+=1
            k=(C/A)**(N-1)*(A-C)**2*(1-A*C)**2/(A*A*(1-A*A)*(1-C*C))
            for i,j in it.combinations(S,2):
                d=j-i
                for M in range(1,N+5):
                    n=M-d;u=i+M;v=i-n
                    if u<N or v>=0:continue
                    rows=S.copy();rows[i]=u;rows[j]=v;sig=signsort(rows)
                    dd=det([[hat(r-s)for s in S]for r in sorted(rows)])
                    want=sig*k*((A*C)**M*(A/C)**n-(A/C)**M*(A*C)**n)
                    req(dd==want,("two-clock",N,i,j,M,n,dd,want));ct+=1
            if N>=3:
                rows=list(range(N-3))+[-(3*N+1),2*N,2*N+1]
                # nonneutral rank zero still valid.
                req(det([[hat(r-s)for s in S]for r in sorted(rows)])==0,"two upper rows zero");zero+=1
    families=[[(Q(1,3),Q(2,3),1)]*2,
              [(Q(1,3),Q(2,3),1),(Q(1,3),Q(3,4),1)],
              [(Q(1,3),Q(2,3),1),(Q(1,3),Q(2,3),-1)],
              [(Q(1,3),Q(2,3),1)]*3,
              [(Q(1,3),Q(2,3),1),(Q(1,3),Q(3,4),1),(Q(1,2),Q(3,4),-1)]]
    rng=random.Random(20261230)
    for fac in families:
        p=len(fac);hat=multihat(fac)
        for N in range(p+2,p+6):
            S=list(range(N))
            for R in [list(range(N,N+p+3)),list(range(-p-3,0))]:
                B=sp.Matrix([[sp.Rational(hat(r-s).numerator,hat(r-s).denominator)for s in S]for r in R])
                req(B.rank()<=p,("tail rank",fac,N,R));rank+=1
            for side in (-1,1):
                # create p+1 past-boundary rows on one side and balance by one opposite row.
                new=list(range(N+1,N+p+2)) if side==1 else list(range(-p-1,0))
                kept=list(range(N-(p+2))); missing=sum(S)-sum(kept)-sum(new)
                req((missing<0 if side==1 else missing>=N),("neutral fixture",missing))
                rows=sorted(kept+new+[missing])
                req(len(rows)==N and len(set(rows))==N and sum(rows)==sum(S),"balanced fixture")
                req(det([[hat(r-s)for s in S]for r in rows])==0,("neutral higher sector",fac,N,side));bad+=1
            for _ in range(80):
                rows=rng.sample(range(-N,2*N),N-1)
                last=sum(S)-sum(rows)
                if last in rows:continue
                rows=sorted(rows+[last])
                if sum(r<0 for r in rows)>p or sum(r>=N for r in rows)>p:
                    req(det([[hat(r-s)for s in S]for r in rows])==0,("random neutral forbidden",N,rows));bad+=1
                multi+=1
    # Finite direct common-origin ratio and convergent character series for distinct
    # and coincident spectra (U=I: exact dimension character).
    for N in range(2,6):
        A,C=.26,.49
        base=np.arange(N);phi0=1+(A-C)**2*(1-C**(2*N))/((1-A*A)*(1-C*C))
        k=(C/A)**(N-1)*(A-C)**2*(1-A*C)**2/(A*A*(1-A*A)*(1-C*C))
        for ang in (np.linspace(.2,4.7,N),np.zeros(N)):
            lam=np.exp(1j*ang)
            z=np.exp(2j*np.pi*np.arange(32768)/32768)
            exact=np.mean(np.prod(abs((1-C*z[:,None]*lam)/(1-A*z[:,None]*lam))**2,axis=1))
            same=np.max(abs(ang))==0
            den=1. if same else np.linalg.det(lam[None,:]**base[:,None])
            if not same:req(abs(den)>1e-8,"finite fixture Vandermonde")
            val=complex(phi0)
            for i,j in it.combinations(range(N),2):
                d=j-i
                for M in range(N-i,45):
                    n=M-d
                    if i-n>=0:continue
                    rows=list(base);rows[i]=i+M;rows[j]=i-n;sig=signsort(rows);rows=sorted(rows)
                    if same:
                        ch=Q(1)
                        for a,b in it.combinations(range(N),2):ch*=Q(rows[b]-rows[a],b-a)
                        ch=float(ch)
                    else:ch=np.linalg.det(lam[None,:]**np.array(rows)[:,None])/den
                    val+=sig*k*((A*C)**M*(A/C)**n-(A/C)**M*(A*C)**n)*ch
            req(abs(val-exact)<3e-10,("physical ratio direct finite",N,val,exact));spec+=1
    # Negative controls ensure that an exterior sorting sign cannot be dropped.
    A,C=Q(1,3),Q(2,3);N=3;S=list(range(N));hat=p1(A,C)
    M,n,i=3,1,0;d=M-n;rows=S.copy();rows[i]=i+M;rows[i+d]=i-n
    sign=signsort(rows);dd=det([[hat(r-s)for s in S]for r in sorted(rows)])
    k=(C/A)**(N-1)*(A-C)**2*(1-A*C)**2/(A*A*(1-A*A)*(1-C*C))
    naive=k*((A*C)**M*(A/C)**n-(A/C)**M*(A*C)**n)
    req(sign==-1 and dd==-naive and dd!=naive,"negative sign control")
    return dict(exact_identity=ident,exact_one_ratio_wedges=ct,one_ratio_forbidden=zero,repeated_pole_tail_ranks=rank,neutral_multiratio_cases=multi,exact_neutral_forbidden=bad,direct_ratio_finite=spec,wrong_sort_sign_rejected=True,scope="Exact rational Laurent partial fractions, Toeplitz minors, coalescing poles and finite angular tests; no native asymptotic or actual signed residual estimate.")
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
