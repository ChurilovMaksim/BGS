#!/usr/bin/env python3
"""Finite Weyl-wrap, scaled-symbol commutator, dyadic capture and pairing kernels.
These controls do not certify the analytic uniform spectral gap or BGS.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
from fractions import Fraction as F
import numpy as np


def det(a,b):return a[0]*b[1]-a[1]*b[0]
def add(a,b):return a[0]+b[0],a[1]+b[1]

def center(w,N):
    z=tuple((a+N//2)%N-N//2 for a in w);v=tuple((a-b)//N for a,b in zip(w,z));s=(-1)**(z[0]*v[1]+z[1]*v[0]+N*v[0]*v[1]);return z,s

def ordinary_entry_exp(a,b,x,N):return (2*b*x+b*a)%(2*N)

def wrap_controls():
    count=0
    for N in (3,5,11):
        for a,b,x in product(range(-N,N+1),range(-N,N+1),range(N)):
            (c,d),sign=center((a,b),N)
            assert (x+a)%N==(x+c)%N
            assert (ordinary_entry_exp(a,b,x,N)-ordinary_entry_exp(c,d,x,N))%(2*N)==(0 if sign==1 else N)
            count+=1
        for a,b in product(product(range(-2,3),repeat=2),repeat=2):
            for x in range(N):
                lhs=ordinary_entry_exp(a[0],a[1],x,N)+ordinary_entry_exp(b[0],b[1],(x+a[0])%N,N)
                v=add(a,b);rhs=ordinary_entry_exp(*v,x,N)+det(a,b)
                assert (lhs-rhs)%(2*N)==0
                count+=1
    return count


G={(1,0):.2+.06j,(-1,0):.2-.06j,(0,1):-.13j,(0,-1):.13j,(1,1):.04,(-1,-1):.04}
B={(0,0):.6,(1,-2):.5j,(-1,2):-.5j,(3,1):.3,(-3,-1):.3}

def coeff(l,eta):
    q=1-float(np.dot(eta,eta));c=B[l];return (c*q**4,-8*c*q**3*eta) if q>0 else (0j,np.zeros(2,complex))

def exact_comm(w,N,R):
    out={};eta=np.array(w)/R
    for a,g in G.items():
        x=add(w,a);wx,sgn=center(x,N);L=-2*N*g*np.sin(np.pi*det(a,w)/N)*sgn
        for l in B:
            off=add(a,l);y=center(add(w,off),N)[0]
            b,_=coeff(l,np.array(wx)/R);v1=L*b
            wl=center(add(w,l),N)[0];b0,_=coeff(l,eta);_,s2=center(add(wl,a),N);v2=b0*(-2*N*g*np.sin(np.pi*det(a,wl)/N))*s2
            out[y]=out.get(y,0)+v1-v2
    return out

def classical_comm(w,N,R):
    out={};eta=np.array(w)/R
    for a,g in G.items():
        for l in B:
            b,grad=coeff(l,eta);h=-2*np.pi*g*det(a,eta);dhl=-2*np.pi*g*det(a,l)
            v=h*np.dot(a,grad)-b*dhl;y=center(add(w,add(a,l)),N)[0];out[y]=out.get(y,0)+v
    return out

def scaled_test():
    results=[]
    for N,R in ((101,9),(401,19),(1601,37),(4097,53)):
        worst=0.;boundary=0.;tests=0
        for w in product(range(-R-4,R+5),repeat=2):
            a=exact_comm(w,N,R);b=classical_comm(w,N,R);err=sum(abs(a.get(y,0)-b.get(y,0)) for y in set(a)|set(b));worst=max(worst,err);tests+=1
        for w in ((N//2,N//2),(-N//2,N//2),(N//2,0)):
            assert max((abs(x) for x in exact_comm(w,N,R).values()),default=0)==0
        expected=1/R+(R/N)**2
        assert worst<=100*expected
        results.append((N,R,tests,worst))
    assert results[-1][-1]<results[0][-1]
    return results


def dyadic_test():
    # Finite exact log-coordinate tent partition; same neighboring-weight algebra
    # as a smooth partition, not a replaceable smooth Egorov symbol.
    checked=0
    for K in (2,5,11,31):
        def v(j):return min(1,max(0,F(j+K,K)),max(0,F(13+K-j,K)))
        def E(x):
            j=x.numerator//x.denominator;return sum(v(i)*max(0,1-abs(x-i)) for i in (j,j+1))
        for x in (F(r,11) for r in range(-400,401,7)):
            assert 0<=E(x)<=1
            for d in (F(-3),F(-2,7),F(1,11),F(3)):
                assert abs(E(x+d)-E(x))<=abs(d)/K;checked+=1
        for j in range(14):assert E(F(j))==1
        for A,B in ((3,8),(9,19),(18,43)):
            assert sum(F(2)**(-j) for j in range(A,B+1))<=2*F(2)**(-A)
            assert sum(F(4)**j for j in range(A,B+1))<=F(4,3)*F(4)**B
    return checked


def permutation_pair(N,k):
    perms=list(permutations(range(k)));labels=list(product(range(N),repeat=k));ix={a:i for i,a in enumerate(labels)};n=N**k
    full=[]
    for p in perms:
        a=np.zeros((n,n));
        for x in labels:a[ix[x],ix[tuple(x[i] for i in p)]]=1
        full.append(a.reshape(-1))
    W=np.stack(full,axis=1);U,_,_=np.linalg.svd(W,full_matrices=False)
    rng=np.random.default_rng(42+k);f=rng.normal(size=n*n)+1j*rng.normal(size=n*n);f-=U@(U.conj().T@f)
    assert np.linalg.norm(W.T@f)<1.e-10
    lowlabels=list(product(range(N),repeat=k-1));loix={a:i for i,a in enumerate(lowlabels)};nl=N**(k-1)
    for i,j in product(range(k),repeat=2):
        reduced=np.zeros((nl,nl),complex)
        for x,y in product(labels,repeat=2):
            if x[i]==y[j]:
                xx=x[:i]+x[i+1:];yy=y[:j]+y[j+1:];reduced[loix[xx],loix[yy]]+=f[ix[x]*n+ix[y]]/np.sqrt(N)
        for p in permutations(range(k-1)):
            rv=sum(reduced[loix[x],loix[tuple(x[a] for a in p)]] for x in lowlabels)
            assert abs(rv)<1.e-10
    return len(perms)*k*k


if __name__=='__main__':
    print('PASS exact ordinary-half multiplier/seam integer phase examples:',wrap_controls())
    print('PASS scaled-symbol commutator tests, decreasing errors:',scaled_test())
    print('PASS exact dyadic log-envelope and geometric error budgets:',dyadic_test())
    print('PASS pair contraction preserves permutation complement controls:',sum(permutation_pair(N,k) for N,k in ((3,2),(3,3),(4,3))))
