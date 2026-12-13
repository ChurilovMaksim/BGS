"""Finite exact arithmetic controls for the polylogarithmic rational carriers."""
from fractions import Fraction as F
from math import gcd, prod
from random import Random

def req(condition):
    if not condition: raise ArithmeticError("rational split-orbit check")
def near_int(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)
def primes_to(n):
    p=[]
    for q in range(2,n+1):
        if all(q%z for z in p if z*z<=q): p.append(q)
    return p

rng=Random(708381)
direct=0
for t in range(2,31):
    M=7**t
    qs=[q for q in primes_to(97) if q not in (2,7)]
    for q in qs:
        for i in range(7):
            A=rng.randrange(M); B=rng.randrange(M)
            p=q%7+7*rng.randrange(1,111000)
            a=(-A*pow(M,-1,q))%q
            beta=F(B*pow(p,-1,M)%M,M)
            expression=F(p,q)*(a+F(A,M)) + beta*q
            modular=F((A*p*pow(q,-1,M)+B*q*pow(p,-1,M))%M,M)
            req((expression-modular).denominator==1)
            req(p*pow(q,-1,7)%7==1)
            direct+=1

# Construct truly near, nonpaired examples, then audit the exact
# common ratio and unmatched-prime elimination for all 4-tuples.
counts=0; witnesses=0
Q=59
classes=[[q for q in primes_to(Q) if q>=3 and q%7==c] for c in range(1,7)]
qs0=max(classes,key=len)
req(len(qs0)>=3)
for t in (40,51,60,74):
    M=7**t
    for iq in range(len(qs0)-1):
        q1,q2=qs0[iq],qs0[iq+1]; D0=q1*q2
        S=7*D0*(2*F(1,q1)-2*F(1,q2))
        req(S.denominator==1 and S!=0); S=S.numerator
        R=S//3
        residue=(R*M*pow(S,-1,D0))%D0
        target=F(R*M,S)
        A=residue+D0*near_int((target-residue)/D0)
        if A%7==0:A+=D0
        req(0<A<M and A%7)
        a={q:(-A*pow(M,-1,q))%q for q in qs0}
        alpha={q:(a[q]+F(A,M))/q for q in qs0}
        ratios=set()
        for x in qs0:
            for y in qs0:
                for z in qs0:
                    for w in qs0:
                        if sorted((x,y))==sorted((z,w)):continue
                        v=7*(alpha[x]+alpha[y]-alpha[z]-alpha[w]);H=near_int(v)
                        counts+=1
                        if abs(v-H)>F(1,Q**12):continue
                        D=prod({x,y,z,w})
                        S1=7*D*(F(1,x)+F(1,y)-F(1,z)-F(1,w))
                        R1=H*D-7*D*(F(a[x],x)+F(a[y],y)-F(a[z],z)-F(a[w],w))
                        req(S1.denominator==R1.denominator==1 and S1!=0)
                        ratio=R1/S1;ratios.add(ratio)
                        rr,ss=ratio.numerator,ratio.denominator
                        z0=rr*M-ss*A
                        req(z0!=0 and abs(S1*F(A,M)-R1)<=F(1,Q**8))
                        req(all(z0%q==0 for q in {x,y,z,w} if (x==q)+(y==q)!=(z==q)+(w==q)))
                        witnesses+=1
        req(ratios=={F(R,S)})
print(f"PASS: {direct} exact reciprocal phase factorizations, {counts} nonpaired cases, {witnesses} exact near-relation witnesses")
