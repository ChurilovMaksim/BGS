"""Finite exact frame-algebra replay in a cyclotomic residue field, not analytic propagation."""
from itertools import product
from random import Random

P=211

def root_of_order(n):
    for a in range(2,P):
        if pow(a,n,P)==1 and all(pow(a,k,P)!=1 for k in range(1,n)):
            return a
    raise ArithmeticError(n)

def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col))%P for col in zip(*B)] for row in A]

def check(n,rng):
    w=root_of_order(n)
    nn=n*n; invn=pow(n,-1,P)
    W=list(product(range(n),repeat=2))
    frame=[]
    # Product Weyl frame with delta seed. Each analysis row has one coordinate
    # and phase; its formal adjoint conjugates a root of unity to its inverse.
    for q,p,r,s in product(range(n),repeat=4):
        b=invn*pow(w,(p*q-s*r)%n,P)%P
        bs=invn*pow(w,(-p*q+s*r)%n,P)%P
        frame.append((q*n+r,b,bs))
    sums=[0]*nn
    for i,b,bs in frame:
        sums[i]=(sums[i]+b*bs)%P
    if sums!=[1]*nn:
        raise ValueError('Parseval')
    T=[[rng.randrange(P) for _ in range(nn)] for _ in range(nn)]
    S=[[rng.randrange(P) for _ in range(nn)] for _ in range(nn)]
    TS=mul(T,S)
    for _ in range(50):
        i,b,bs=rng.choice(frame); j,c,cs=rng.choice(frame)
        sand=sum((b*T[i][k]*ds)*(d*S[k][j]*cs) for k,d,ds in frame)%P
        if sand!=b*TS[i][j]*cs%P:
            raise ValueError('frame product')
    if sum(b*T[i][i]*bs for i,b,bs in frame)%P!=sum(T[i][i] for i in range(nn))%P:
        raise ValueError('trace preservation')
    def form(k,v):
        return k[0]*v[1]-k[1]*v[0]
    chi={v:rng.randrange(P) for v in W}
    hat={k:pow(nn,-1,P)*sum(chi[v]*pow(w,-form(k,v)%n,P) for v in W)%P for k in W}
    for v in W:
        if sum(hat[k]*pow(w,form(k,v)%n,P) for k in W)%P!=chi[v]:
            raise ValueError('soft tag Fourier identity')
    return len(W)

def main():
    rng=Random(958)
    count=sum(check(n,rng) for n in (3,5,7))
    print('exact Parseval and trace preservation: 3 finite residue-field frames')
    print('exact symbol-independent frame products: 150 matrix entries')
    print(f'exact soft chord Fourier tag reconstruction: {count} Weyl labels')

if __name__=='__main__':
    main()
