"""Finite integer and rational checks of Weyl signs and stationary midpoint algebra."""
from fractions import Fraction as Q
from random import Random

def mv(M, v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in M)

def add(u,v):
    return tuple(a+b for a,b in zip(u,v))

def sub(u,v):
    return tuple(a-b for a,b in zip(u,v))

A=((3,2),(4,3))
L=((3,-4),(-2,3))
S=((3,4),(2,3))
J=((0,1),(-1,0))

def half(u):
    return tuple(Q(a,2) for a in u)

def weyl(k,l,x):
    return 2*k*x+k*l

def phaseM(N,x,y):
    return -2*pow(8,-1,N)*(3*x*x-2*x*y+3*y*y)

def main():
    rng=Random(955)
    raw_count=decks=0
    for N in (7,15,41,169,1681):
        for _ in range(500):
            k,l,x,y=(rng.randrange(-5*N,5*N+1) for _ in range(4))
            k1,l1=mv(A,(k,l))
            md=phaseM(N,x,y-l)+weyl(k,l,y-l)
            dm=weyl(k1,l1,x)+phaseM(N,x+l1,y)
            if (md-dm)%(2*N):
                raise ValueError(('covariance',N,k,l,x,y))
            raw_count+=1
            dq,dp=(rng.randrange(-7,8) for _ in range(2))
            phase_change=weyl(k+N*dq,l+N*dp,x)-weyl(k,l,x)
            if (phase_change-N*(dq*l+dp*k+N*dq*dp))%(2*N):
                raise ValueError(('raw alias',N,k,l,x,dq,dp))
            decks+=1
    print(f'exact raw covariance: {raw_count} cases')
    print(f'exact raw deck signs: {decks} cases')
    m=0
    for D in (7,41,1681):
        for _ in range(100):
            C,x2,y1=(tuple(Q(rng.randrange(-17,18),D) for _ in range(2)) for _ in range(3))
            B2=mv(A,C)
            if mv(J,B2)!=mv(L,mv(J,C)):
                raise ValueError('chord covariance')
            X2=sub(x2,half(mv(J,B2)))
            Y1=sub(y1,half(mv(J,C)))
            if sub(mv(S,X2),Y1)!=sub(mv(S,x2),y1):
                raise ValueError('midpoint cancellation')
            m+=1
    print(f'exact midpoint cancellation: {m} cases')

if __name__=='__main__':
    main()
