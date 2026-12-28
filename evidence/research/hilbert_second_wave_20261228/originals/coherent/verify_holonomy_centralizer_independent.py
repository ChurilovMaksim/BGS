#!/usr/bin/env python3
"""Independent finite falsification tests for the TRACE-1878 input-block/lift proof.
Enumerations do not establish the analytic Gibbs estimate.
"""
from itertools import product
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def powers(A,n):
    if n==0:
        return (1,0,0,1)
    if n<0:
        a,b,c,d=A
        assert a*d-b*c==1
        return powers((d,-b,-c,a),-n)
    return mm(A,powers(A,n-1))
def apply(A,x):
    return A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1]
def main():
    L=(3,-4,-2,3)
    clocks=(-5,-2,-1,1,2,5)
    cand=list(product(range(-5,6),repeat=4)); comms=[]
    P=[powers(L,n) for n in range(-4,5)]
    for q in clocks:
        Q=powers(L,q); commuting=0
        for B in cand:
            comm=mm(B,Q)==mm(Q,B)
            a,b,c,d=B
            shape=(a==d and b==2*c)
            assert comm==shape,(q,B)
            if not comm: continue
            commuting+=1
            if B!=(0,0,0,0): assert a*d-b*c!=0
            for M in P:
                for s in (-1,1):
                    C=tuple(s*w for w in M)
                    # Transpose test at a* amounts to equality of first row.
                    if (7*a,7*b)==(7*C[0],7*C[1]):
                        assert B==C
        comms.append(commuting)
    assert len(set(comms))==1
    tested=0
    for N in range(1,43):
        for x,y in product(range(N),repeat=2):
            fixed=( (2*x-4*y)%N==0 and (-2*x+2*y)%N==0 )
            assert fixed==(2*x%N==0 and 2*y%N==0)
            transl=(7*x%N==0 and y%N==0 and (-2*x+3*y)%N==0)
            assert transl==(x==y==0)
            tested+=1
    # Counterexample outside native peak hypothesis (Haar on Z/11): a two-input
    # summation row is equivariant and exactly uniform. Projective per-point t
    # also defeats any fixed-translate tube estimate if taken inside the event.
    N=11; cnt=[0]*N
    for x,y in product(range(N),repeat=2): cnt[(x+y)%N]+=1
    assert cnt==[N]*N
    print(f"PASS {len(cand)*len(clocks)} commuting-block candidates; {tested} torsion witnesses; peak-Haar upgrade rejected")
if __name__=="__main__":main()
