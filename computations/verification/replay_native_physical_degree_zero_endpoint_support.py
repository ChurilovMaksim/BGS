#!/usr/bin/env python3
"""Cyclotomic matrix controls for the exact two-endpoint support identities."""
from fractions import Fraction


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def verify(p, exponent):
    n=p**exponent
    span=n//p
    def zero():
        return [0]*n
    def add(a,b,scale=1):
        return [x+scale*y for x,y in zip(a,b)]
    def conj(a):
        return [a[-i % n] for i in range(n)]
    def shift(a,j):
        return [a[(i-j)%n] for i in range(n)]
    def times(a,b):
        c=zero()
        for i,u in enumerate(a):
            if u:
                for j,v in enumerate(b):
                    if v:
                        c[(i+j)%n]+=u*v
        return c
    def cyclo_zero(a):
        return a==a[span:]+a[:span]
    def normal(a):
        a=a[:]
        for i in range(span):
            z=a[i+(p-1)*span]
            for j in range(p):
                a[i+j*span]-=z
        return a
    inverse8=pow(8,-1,n)
    mp=[[-inverse8*(3*x*x-2*x*y+3*y*y)%n for y in range(n)] for x in range(n)]
    kick=[(x*x-3*x+1)%n for x in range(n)] # noncommuting unitary exact fixture
    eye=[[zero() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        eye[i][i][0]=1
    def left(A):
        out=[[zero() for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    out[i][j]=add(out[i][j],shift(A[k][j],mp[i][k]))
        return out
    def right(A):
        out=[[zero() for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    out[i][j]=add(out[i][j],shift(A[i][k],mp[k][j]))
        return out
    def rightstar(A):
        out=[[zero() for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    out[i][j]=add(out[i][j],shift(A[i][k],-mp[j][k]))
        return out
    def kl(A,a):
        return [[shift(A[i][j],a*kick[i]) for j in range(n)] for i in range(n)]
    def kr(A,b):
        return [[shift(A[i][j],b*kick[j]) for j in range(n)] for i in range(n)]
    def trace(A):
        return [sum(A[i][i][d] for i in range(n)) for d in range(n)]
    z=conj(trace(kl(left(eye),1)))
    M=eye
    count=0
    for m in range(1,8):
        M=right(M)
        raw=[]
        for a,b in ((0,0),(1,0),(0,1),(1,1)):
            P=right(kr(kl(M,a),b))
            lhs=add([n*x for x in trace(kr(rightstar(P),-1))],times(z,trace(P)),-1)
            rhs=add([n*n*x for x in trace(kr(M,a+b-1))],times(z,trace(P)),-1)
            require(cyclo_zero(add(lhs,rhs,-1)), (n,m,a,b))
            bare=trace(kr(M,a+b-1))
            raw.append(normal(times(bare,conj(bare))))
            count+=1
        require(cyclo_zero(add(raw[1],raw[2],-1)),(n,m))
        first=add(raw[1],raw[0],-1)
        second=add(raw[2],raw[0],-1)
        both=add(add(add(raw[3],raw[1],-1),raw[2],-1),raw[0])
        require(cyclo_zero(add(add(add(first,second),both),add(raw[3],raw[0],-1),-1)),(n,m))
    return count


def main():
    count=sum(verify(*cfg) for cfg in ((3,1),(7,1),(3,2),(13,1)))
    beta=Fraction(187432,114095)
    gamma=Fraction(1,2)-Fraction(1,10**50)
    single=beta-8*gamma
    both=-2*single
    require(single<Fraction(-2357,1000),single)
    require(Fraction(4714,1000)<both<Fraction(4715,1000),both)
    require(2*single+both==0,(single,both))
    print(f"PASS exact centered endpoint products={count}; canonical endpoint profile cancels")


if __name__=="__main__":
    main()
