#!/usr/bin/env python3
"""Exact finite algebraic diagnostics for the interior threshold proof.
No finite open-shift toy is a simulation or proof of the native asymptotic."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import json


def sh(v):return [F(0)]+v[:-1]
def plus(u,v):return [a+b for a,b in zip(u,v)]
def mul(a,v):return [a*x for x in v]
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def s_k(t,z,v):
    # Reverse-Horner implementation, independent of matrix difference.
    w=[F(0)]*len(v);v0=v[:]
    for _ in range(t):
        w=plus(mul(z,w),v0);v0=sh(v0)
    return w
def pow_j(v,k):
    for _ in range(k):v=sh(v)
    return v
def count_le(n,r,x):
    # Sturm chain of exact principal minors of (J-rI)^*(J-rI)-x² I;
    # all squared singular values are simple since r>0.
    prev,p=F(0),F(1);lastsign=1;negative=0
    for j in range(n):
        diag=(r*r if j==n-1 else 1+r*r)-x*x
        prev,p=p,diag*p-r*r*prev
        sign=(p>0)-(p<0)
        if sign:
            negative+=(sign!=lastsign);lastsign=sign
    return negative+(p==0)

def main():
    tele=cancel=compare=weights=0
    for n in range(2,27):
        for r in [F(1,3),F(1,2),F(2,3)]:
            for z in [r,-r]:
                for v in [[F(j%4-2) for j in range(n)],[F(1)]+[F(0)]*(n-1)]:
                    for k in [1,2,max(1,n-2),n,n+2]:
                        w=s_k(k,z,v)
                        assert plus(sh(w),mul(-z,w))==plus(pow_j(v,k),mul(-z**k,v))
                        tele+=1
                e=[F(1)]+[F(0)]*(n-1)
                # Honest candidate, all comparable nearby dates distinguishable.
                w=s_k(n,z,e);test=pow_j(e,n-1)
                assert dot(test,w)==1 and dot(w,w)>=1
                assert dot(plus(sh(w),mul(-z,w)),plus(sh(w),mul(-z,w)))==r**(2*n)
                # Negative control: long exact survival before exit is NOT
                # sufficient by itself. A two-column superposition can cancel
                # the entire candidate down to exponentially small norm.
                v=plus(sh(e),mul(-z,e))
                assert dot(pow_j(v,n-2),pow_j(v,n-2))==dot(v,v)
                assert pow_j(v,n)==[0]*n
                assert s_k(n,z,v)==mul(-z**n,e)
                cancel+=1
            for t in range(1,11):
                x=(1-r)*r**t/2
                assert count_le(n,r,x)<=max(n-t,0) # exact rank(D^t)
                # Singular-value inverse bound and single-small-direction guard.
                assert count_le(n,r,(1-r)*r**n/2)==0
                assert count_le(n,r,r**n)>=1
                assert count_le(n,r,(1-r)/2)<=1
                compare+=1
    # Finite blocks w_l=2^(25-l) exhibit the two-sided pressure-generated
    # counting mechanism when queried at polynomial (equiv. exp-time) windows.
    nmax=25
    for r in [F(1,3),F(1,2),F(2,3)]:
        for t in range(4,17):
            x=r**t
            exact=sum(2**(nmax-n)*count_le(n,r,x) for n in range(1,nmax+1))
            low=sum(2**(nmax-n) for n in range(t,nmax+1))
            high=sum(2**(nmax-n) for n in range(1,nmax+1) if (1-r)*r**n<=x)
            assert x<1-r and low<=exact<=high
            weights+=1
    print(json.dumps({"status":"pass","arithmetic":"exact integer/Fraction","telescopes":tele,"coherent_cancellation_negative_controls":cancel,"rank_threshold_test_groups":compare,"weighted_run_tail_tests":weights,"native_tower_simulated":False},sort_keys=True))
if __name__=="__main__":main()
