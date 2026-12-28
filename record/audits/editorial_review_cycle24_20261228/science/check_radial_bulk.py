#!/usr/bin/env python3
"""Independent exact finite controls of TRACE1824; not an actual-map limit proof."""
from fractions import Fraction as F
from itertools import product
from random import Random
import argparse,json
def req(v,m):
    if not v:raise ArithmeticError(m)
def tr(A):return sum(A[i][i] for i in range(len(A)))
def T(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in T(B)] for r in A]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def sub(A,B):return [[x-y for x,y in zip(r,s)] for r,s in zip(A,B)]
def diag(v):return [[F(a) if i==j else F(0) for j in range(len(v))] for i,a in enumerate(v)]
def powm(A,m):
    Q=eye(len(A))
    for j in range(m):Q=mul(Q,A)
    return Q
def hs2(A):return sum(x*x for r in A for x in r)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def main():
    p=argparse.ArgumentParser();p.add_argument('--wrong-survival',action='store_true');p.add_argument('--wrong-word-swaps',action='store_true');a=p.parse_args()
    # Exact cyclic permutation monitors: every binary aperture through N=8,
    # including empty and full apertures, all fixed T <= N+1.
    raw=0;normal=0
    for n in range(2,9):
        Q=[[F(j==(i-1)%n) for j in range(n)] for i in range(n)]
        for bits in product((0,1),repeat=n):
            P=diag(bits);D=mul(mul(P,Q),P);Dstar=T(D);H=mul(Dstar,D)
            c=hs2(sub(H,mul(D,Dstar)))
            C=eye(n)
            for m in range(1,n+2):
                C=mul(C,D);Gram=mul(T(C),C)
                expected=sum(all(bits[(i+j)%n] for j in range(m+1-(1 if a.wrong_survival else 0))) for i in range(n))
                req(tr(Gram)==expected,'survivor moment including initial/final aperture')
                req(mul(Gram,Gram)==Gram,'exact Bernoulli singular fixture')
                raw+=1
                L=m*(m-1)//2
                if a.wrong_word_swaps:L=0
                difference=tr(Gram)-tr(powm(H,m))
                req(difference*difference<=n*L*L*c,'trace commutator bound')
                if m>=2 and difference:normal+=1
    # Rational non-permutation contraction fixture; Q orthogonal but P not commuting.
    rng=Random(1824);cases=0
    for t in range(20):
        n=4;Q=eye(n)
        for k in range(3):
            i,j=rng.sample(range(n),2);u=F(rng.randrange(1,8),rng.randrange(8,15));cs=(1-u*u)/(1+u*u);sn=2*u/(1+u*u)
            R=eye(n);R[i][i]=R[j][j]=cs;R[i][j]=-sn;R[j][i]=sn
            Q=mul(Q,R)
        req(mul(T(Q),Q)==eye(n),'exact rotation')
        P=diag([1,1,1,0]);D=mul(mul(P,Q),P);H=mul(T(D),D);c=hs2(sub(H,mul(D,T(D))))
        for m in range(1,9):
            A=powm(D,m);df=tr(mul(T(A),A))-tr(powm(H,m))
            L=m*(m-1)//2
            req(df*df<=n*L*L*c,'exact rational nonnormal word-trace bound');cases+=1
    # Weighted cyclic shift demonstrates necessity of T log(1/r) in exterior bound.
    cycle=0
    for n in range(2,10):
        for e in [F(1,16),F(1,64),F(1,1000)]:
            W=[[F(j==(i-1)%n) for j in range(n)] for i in range(n)]
            W[0]=[e*x for x in W[0]]
            req(powm(W,n)==[[e*x for x in r] for r in eye(n)],'weighted cycle power')
            # outside r=e, all eigenvalue moduli e^(1/n)>e even though all W^n singular values equal e
            req(e>e**n,'strict counterexample to T-free inference');cycle+=1
    print(json.dumps({'status':'PASS','cyclic_survivor_singular_cases':raw,'nonnormal_trace_cases':normal,'rational_rotation_cases':cases,'weighted_cycle_counterexamples':cycle,'scope':'finite exact matrix/clock controls only'},sort_keys=True))
if __name__=='__main__':main()
