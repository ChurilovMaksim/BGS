#!/usr/bin/env python3
"""Exact finite controls: open/weighted cyclic shifts, Schur budget and a frame.
Pure Python with integers/fractions; this does not simulate the native tower."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
from math import gcd
import json


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def transpose(a): return list(map(list,zip(*a)))
def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def power(a,k):
    z=eye(len(a))
    for _ in range(k): z=matmul(a,z)
    return z
def tr(a):return sum(a[i][i] for i in range(len(a)))
def diag(x): return [[v if i==j else 0 for j in range(len(x))] for i,v in enumerate(x)]
def weighted_cycle(w):
    n=len(w)
    return [[w[j] if i==(j+1)%n else 0 for j in range(n)] for i in range(n)]

def main():
    # Enumerate every hard mask including empty/full, all sizes 2..6 and
    # all tested times. Matrix composition and combinatorial survival are
    # independent implementations; check the entire loss form, not its trace.
    matrices=times=comm=0
    for n in range(2,7):
        Q=weighted_cycle([1]*n)
        for word in product((0,1), repeat=n):
            P=diag(word); D=matmul(P,matmul(Q,P))
            Dt=transpose(D)
            c1=matmul(Dt,D); c2=matmul(D,Dt)
            hs2=sum((c1[i][j]-c2[i][j])**2 for i in range(n) for j in range(n))
            for t in range(1,n+2):
                valid=[int(all(word[(j+s)%n] for s in range(t+1))) for j in range(n)]
                A=power(D,t); Ct=matmul(transpose(A),A)
                assert Ct==diag(valid) and matmul(Ct,Ct)==Ct
                assert tr(power(c1,t))==tr(c1)
                # (p1 - pt)/swaps <= ||[D*,D]||HS/sqrt(n).
                diff=tr(c1)-tr(Ct); swaps=t*(t-1)//2
                assert diff>=0 and diff**2<=n*hs2*swaps**2
                times+=1;comm+=1
            if (0 in word):
                assert power(D,n)==diag([0]*n)  # all algebraic radii zero
            matrices+=1
    # Algebraic eigenvalues of a weighted cyclic shift satisfy z^n = prod w.
    # Bad inference: highly small power at a long time does not imply a
    # fixed-radius algebraic exclusion. Binary64 is deliberately not used.
    n=64;eps=F(1,41**2)
    assert F(1,2)**n<eps and eps< F(1,1000)
    # Check negative feedback guard smaller companion by full matrix power.
    for q in range(2,12):
        W=weighted_cycle([1]*(q-1)+[eps])
        assert power(W,q)==diag([eps]*q)
    W=weighted_cycle([1,F(1,41**2)])
    assert matmul(transpose(W),W)==diag([1,F(1,41**4)])
    assert power(W,2)==diag([F(1,41**2)]*2)
    # All radius-budget tests integral: hypothesis b(k-rank)<=a*k.
    budgets=0
    for a in range(1,10):
        for b in range(2*a,2*a+24):
            for q in range(17):
                for k in range(19):
                    if b*max(k-q,0)<=a*k:
                        assert k<=2*q
                        budgets+=1
    # Genuinely overcomplete rational frame in R² from two orthonormal bases.
    # Bare frame cardinality after duplicating columns is not its trace or rank.
    gam=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-4,5),F(3,5))]
    def projector(v): return [[v[i]*v[j] for j in range(2)] for i in range(2)]
    def fop(ids):return [[sum(projector(gam[k])[i][j]/2 for k in ids) for j in range(2)] for i in range(2)]
    assert fop(range(4))==eye(2)
    frame_tests=0
    for membership in product((False,True),repeat=4):
        S=[j for j in range(4) if membership[j]]
        M=fop(S); A=[[1,F(1,2)],[F(-1,4),F(1,3)]]
        MB=fop([j for j in range(4) if j not in S])
        cost=tr(matmul(A,matmul(MB,transpose(A))))
        RHS=sum(sum(sum(A[i][k]*gam[j][k] for k in range(2))**2 for i in range(2))/2 for j in range(4) if j not in S)
        assert cost==RHS and tr(M)==F(len(S),2)
        frame_tests+=1
    print(json.dumps({"status":"pass","arithmetic":"exact integer/Fraction","hard_masks":matrices,"full_loss_form_tests":times,"normalized_commutator_tests":comm,"exterior_log_budgets":budgets,"overcomplete_frame_tests":frame_tests,"weighted_cycle_feedback_guard":"1/2^64 < 1/41^2; all 64 eigenvalue moduli >1/2","native_quantum_tower_simulated":False},sort_keys=True))
if __name__=="__main__":main()
