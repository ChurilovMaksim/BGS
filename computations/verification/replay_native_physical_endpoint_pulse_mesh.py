#!/usr/bin/env python3
"""Exact finite controls: separated quadratic pulses and the compatible mesh."""
from fractions import Fraction as Q


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def qa(a,b):
    return (a[0]+b[0],a[1]+b[1])


def qm(a,b):
    return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def qscale(a,s):
    return (s*a[0],s*a[1])


def qsub(a,b):
    return qa(a,qscale(b,-1))


def qinv(a):
    d=a[0]**2-2*a[1]**2
    require(d!=0,a)
    return (a[0]/d,-a[1]/d)


def green(k,d):
    l_inv=(Q(3),Q(-2))
    t=[(Q(1),Q(0))]
    for _ in range(k):
        t.append(qm(t[-1],l_inv))
    den=qm((Q(0),Q(4)),qsub(t[0],t[k]))
    x=qm(qa(t[d],t[k-d]),qinv(den))
    require(x[1]==0,(k,d,x))
    return x[0]


def pulses():
    ncheck=0
    for N in (7,49,343,2401):
        for k in (3,4,5,7,9,10,14,21,32,49):
            column=[green(k,d) for d in range(k)]
            for j in range(k):
                require(6*column[j]-column[j-1]-column[(j+1)%k]==int(j==0),
                        (N,k,j,"quadratic Green"))
            for h in range(1,k):
                for a,b in ((1,1),(N//3,2),(-N//2,-2),(0,3)):
                    A=Q(a,N)
                    B=Q(b,N)
                    # Critical value of 1/2*x^t C*x - f^t*x for
                    # C=6I-shift-shift^-1. Combined and separate
                    # stationary solutions are formed independently.
                    u=[A*column[i]+B*column[(i-h)%k] for i in range(k)]
                    u0=[A*c for c in column]
                    uh=[B*column[(i-h)%k] for i in range(k)]
                    both=Q(-1,2)*(A*u[0]+B*u[h])
                    single0=Q(-1,2)*A*u0[0]
                    singleh=Q(-1,2)*B*uh[h]
                    require(N*(both-single0-singleh)==-Q(a*b,N)*column[h],
                            (N,k,h,a,b,"mixed local action"))
                    h0=min(h,k-h)
                    require(abs(column[h])<=Q(1,5**h0),(k,h,column[h]))
                    ncheck+=1
    return ncheck


T=((3,2),(4,3))
I=((1,0),(0,1))


def mul(x,y):
    return tuple(tuple(sum(a*b for a,b in zip(u,v)) for v in zip(*y)) for u in x)


def act(A,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in A)


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))


def msub(x,y):
    return tuple(sub(u,v) for u,v in zip(x,y))


def inv(x):
    ((a,b),(c,d))=x
    det=a*d-b*c
    require(det!=0,x)
    return ((Q(d,det),Q(-b,det)),(Q(-c,det),Q(a,det)))


def mesh():
    out=0
    for k in range(4,51):
        powers=[I]
        for _ in range(k):
            powers.append(mul(powers[-1],T))
        A=msub(powers[k],I)
        for h in {k//2,(k+1)//2,1,k-1}:
            B=mul(inv(A),powers[h])
            require(mul(A,B)==powers[h],(k,h,"compatible lattice"))
            h0=min(h,k-h)
            for x in (Q(0),Q(1,4),Q(1,9),Q(5,6),Q(17,19)):
                for y in (Q(-1,5),Q(0),Q(1,2),Q(13,17)):
                    c=act(invv:=inv(B),(x,y))
                    near=act(B,tuple(round(t) for t in c))
                    diff=sub((x,y),near)
                    require(max(map(abs,diff))<=Q(4,5**h0),(k,h,x,y,diff))
                    require(all(t.denominator==1 for t in act(A,near)),(k,h,near))
                    require(mul(invv,B)==I,(k,h,"mesh inverse"))
                    out+=1
    return out


if __name__=="__main__":
    p,m=pulses(),mesh()
    require(p>2000 and m>3000,(p,m))
    print(f"PASS exact separated bare pulse controls={p}, compatible mesh points={m}")
