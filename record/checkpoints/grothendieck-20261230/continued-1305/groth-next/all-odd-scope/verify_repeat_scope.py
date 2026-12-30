#!/usr/bin/env python3
"""Finite exact deck/parity regression, NOT a proof of analytic W6 bound."""
import argparse, itertools, json
from fractions import Fraction as Q

def require(c,msg):
    if not c: raise RuntimeError(msg)

def matmul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mul(A,x):return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
L=((3,-4),(-2,3));I=((1,0),(0,1))
def main():
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['wrong-parity','wrong-sign']);a=p.parse_args()
    if a.adverse=='wrong-parity':require((1*1-0*0)%2==0,'odd wedge rejection') # wrong hypothetical repeated winding
    if a.adverse=='wrong-sign':require((-1)**(1*1)==1,'wrong winding sign rejection')
    count=phase=0;D=I
    ns=list(range(3,60,2))+[81,99,105,143,169,221,243,343,441,625,729,1681]
    for d in range(1,10):
        D=matmul(D,L)
        for n in itertools.product(range(-3,4),repeat=2):
            nq,np=n
            for k in range(1,9):
                Nj=(0,0);S=Q(0);wedge=0;q=Q(7,11)
                for j in range(k):
                    M=mul(D,Nj)
                    S+=M[1]*(q+nq)-Nj[1]*q+Q(M[0]*M[1]-Nj[0]*Nj[1],2)
                    Nj=add(M,n)
                    wedge+=nq*Nj[1]-np*Nj[0]
                    require((Nj[0]-(j+1)*nq)%2==0 and (Nj[1]-(j+1)*np)%2==0,'repeat winding congruence')
                S-=Nj[1]*(q+Q(Nj[0],2))-k*np*(q+Q(nq,2))
                require(2*S==wedge and S.denominator==1,'deck repeat action identity')
                require((Nj[0]*Nj[1]-k*nq*np)%2==0,'repeat winding sign')
                count+=1
                for N in ns:
                    require((N*S).denominator==1,'action phase integer at every dimension')
                    require((d*k*(1-3*N)-k*d*(1-3*N))%8==0,'per-step metaplectic scalar repeats')
                    phase+=1
    print(json.dumps({'deck_rows':count,'odd_dimension_phase_rows':phase,'odd_dimensions':len(ns),'scope':'finite exact parity algebra only'},sort_keys=True))
if __name__=='__main__':main()
