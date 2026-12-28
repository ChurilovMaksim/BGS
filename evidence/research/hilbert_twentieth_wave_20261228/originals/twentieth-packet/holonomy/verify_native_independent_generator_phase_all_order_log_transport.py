"""Finite exact matrix kernels for the independent-phase higher-moment proof.
The rational orthogonal controls are not claims about native fixed-pin spectra.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
import random


def zero(n): return [[F(0) for _ in range(n)] for _ in range(n)]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def add(a,b): return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def scale(a,c): return [[c*x for x in ar] for ar in a]
def sub(a,b): return add(a,scale(b,-1))
def transpose(a): return list(map(list,zip(*a)))
def mul(a,b):
    n=len(a)
    return [[sum((a[i][k]*b[k][j] for k in range(n)),F(0)) for j in range(n)] for i in range(n)]
def mpow(a,r):
    b=eye(len(a))
    for _ in range(r): b=mul(b,a)
    return b
def trace(a): return sum((a[i][i] for i in range(len(a))),F(0))
def mat_sum(items,n):
    a=zero(n)
    for b in items: a=add(a,b)
    return a
def det(a):
    if not a:return F(1)
    return sum(((-1)**j*a[0][j]*det([[a[i][k] for k in range(len(a)) if k!=j] for i in range(1,len(a))]) for j in range(len(a))),F(0))
def psd(a):
    assert a==transpose(a)
    return all(det([[a[i][j] for j in J] for i in J])>=0 for r in range(1,len(a)+1) for J in combinations(range(len(a)),r))
def rotation(n,i,j,c,s):
    a=eye(n);a[i][i]=a[j][j]=c;a[i][j]=-s;a[j][i]=s
    return a

gram_checks=variance_checks=noncommuting=0
gauss_checks=sign_checks=hetero_checks=0
rng=random.Random(8125)
for n in (2,3,4):
    for fixture in range(3):
        u=eye(n)
        for i in range(n):
            j=(i+1)%n
            c,s=rng.choice(((F(3,5),F(4,5)),(F(5,13),F(-12,13)),(F(4,5),F(-3,5))))
            u=mul(rotation(n,i,j,c,s),u)
        assert mul(u,transpose(u))==eye(n)
        for L in (2,3,5):
            powers=[mpow(u,t) for t in range(L)]
            B=[];v=[]
            for i in range(n):
                b=scale(mat_sum([[[U[a][i]*U[c][i] for c in range(n)] for a in range(n)] for U in powers],n),F(1,L))
                vi=(1+2*sum(abs(U[i][i]) for U in powers[1:]))/L
                assert psd(b) and trace(b)==1 and psd(sub(scale(eye(n),vi),b))
                assert psd(sub(scale(b,vi),mul(b,b)))
                B.append(b);v.append(vi);gram_checks+=1
            assert mat_sum(B,n)==eye(n)
            S=mat_sum([mul(b,b) for b in B],n)
            T=mat_sum([scale(b,t) for b,t in zip(B,v)],n)
            assert psd(sub(T,S))
            for r in (1,2,3,4):
                assert trace(mpow(S,r))<=trace(mpow(T,r))<=sum(t**r for t in v)
                variance_checks+=1
            if any(mul(a,b)!=mul(b,a) for a,b in combinations(B,2)):noncommuting+=1
            # Gaussian polynomial moment: expand trace of noncommuting words.
            # r=1,2 on all fixtures, and r=3 on one n<=3 fixture per n.
            for r in ((1,2,3) if n<=3 and fixture==0 and L==2 else (1,2)):
                moment=F(0)
                for word in product(range(n),repeat=2*r):
                    counts=[word.count(i) for i in range(n)]
                    if any(c%2 for c in counts):continue
                    w=eye(n)
                    for i in word:w=mul(w,B[i])
                    moment+=prod(prod(range(1,c,2)) for c in counts)*trace(w)
                assert moment<=(2*r-1)**r*trace(mpow(S,r))
                gauss_checks+=1
                sign_moment=sum((trace(mpow(mat_sum([scale(b,s) for b,s in zip(B,sg)],n),2*r)) for sg in product((-1,1),repeat=n)),F(0))/2**n
                # The exact Rademacher moments here meet even the Gaussian bound;
                # the analytic proof uses the generally sufficient a^{-2r} factor.
                assert sign_moment<=(2*r-1)**r*trace(mpow(S,r))
                sign_checks+=1
                if r<=2:
                    law=((-1,F(2,3)),(2,F(1,3)))
                    total=F(0)
                    for choices in product(law,repeat=n):
                        vals,prob=zip(*choices)
                        av=mat_sum([scale(b,t) for b,t in zip(B,vals)],n)
                        total+=prod(prob)*trace(mpow(av,2*r))
                    # Symmetrization + convex Gaussian comparison yields
                    # (2 eps / a)^(2r)*(2r-1)^r, use a^{-2}=pi/2<2.
                    assert total<=F(32)**r*(2*r-1)**r*trace(mpow(S,r))
                    hetero_checks+=1
assert noncommuting>0
# Exact fourth-order eigenbasis AM-GM defect used in Gaussian integration.
amgm_checks=0
for x,y,a,b,c in product(range(-2,3),repeat=5):
    X=[[F(x),F(0)],[F(0),F(y)]];B=[[F(a),F(b)],[F(b),F(c)]]
    defect=trace(mul(mul(B,B),mul(X,X)))-trace(mul(mul(mul(B,X),B),X))
    assert defect==b*b*(x-y)**2>=0
    amgm_checks+=1
# Exact source exponent threshold and all-fixed-s logarithmic budget powers.
threshold_checks=0
for k in range(2,9):
    for p in (F(k)+F(1,4),F(k)+1,F(k)+F(5,2),F(2*k)):
        s=(k-1)*(p-1)/(p-k)
        assert s>k-1 and p*(s+1-k)==k*(s-1)+1
        assert 1+(k-1)*s/(s-1)<=p
        threshold_checks+=1
print('exact positive Gram / variance-proxy moment fixtures, noncommuting:',gram_checks,variance_checks,noncommuting)
print('exact Gaussian / Rademacher / asymmetric independent moment checks:',gauss_checks,sign_checks,hetero_checks)
print('exact eigenbasis AM-GM defects / sharp occupancy thresholds:',amgm_checks,threshold_checks)
print('PASS: finite matrix and scalar constituents; native asymptotic occupancy not certified.')
