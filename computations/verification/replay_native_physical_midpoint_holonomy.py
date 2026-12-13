#!/usr/bin/env python3
"""Rational controls for the exact physical midpoint fibre identity."""
from fractions import Fraction as F
from itertools import product


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


T=((3,2),(4,3))
L=((3,-4),(-2,3))
I=((1,0),(0,1))


def tr(A):
    return tuple(zip(*A))


def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in zip(*B)) for a in A)


def submat(A,B):
    return tuple(tuple(a-b for a,b in zip(u,v)) for u,v in zip(A,B))


def power(A,k):
    V=I
    while k:
        if k&1:
            V=mul(V,A)
        A=mul(A,A)
        k//=2
    return V


def act(A,v):
    return tuple(sum(x*y for x,y in zip(a,v)) for a in A)


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def neg(a):
    return (-a[0],-a[1])


def S(a,b):
    return a[0]*b[1]-a[1]*b[0]


def J(a):
    return (a[1],-a[0])


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def solve(A,y):
    ((a,b),(c,d))=A
    det=a*d-b*c
    need(det!=0,A)
    return (F(d*y[0]-b*y[1],det),F(a*y[1]-c*y[0],det))


def profile(k,h,d):
    q=solve(submat(power(T,k),I),act(power(T,k-h),d))
    out=[q]
    for i in range(1,k+1):
        q=act(T,q)
        if i==h:
            q=sub(q,d)
        out.append(q)
    need(out[0]==out[-1],(k,h,d))
    return out


def gauge():
    count=cov=0
    for k in (3,4,5,7,8,11,16,24):
        for h in range(1,k):
            for ell in ((0,0),(1,0),(0,1),(3,-7),(-11,5)):
                d=J(ell)
                b=neg(d)
                th=profile(k,h,d)
                need(act(submat(tr(power(L,k)),I),th[0])==neg(act(tr(power(L,h)),d)),
                     (k,h,ell,"character"))
                need(J(b)==ell,(k,h,ell,"Weyl orientation"))
                for i in range(1,k+1):
                    jump=ell if i==h else (0,0)
                    for n in ((0,0),(1,-1),(-2,1),(13,-7)):
                        tn=act(T,n)
                        lhs=dot(J(th[i]),tn)-dot(J(th[i-1]),n)
                        need(lhs==dot(jump,tn),(k,h,ell,i,n,"crossed gauge"))
                        if i==h:
                            need(lhs==-S(b,tn),(k,h,ell,i,n,"seam conjugation"))
                        count+=1
                if h>=2:
                    tp=profile(k,h,act(T,d))
                    for i in range(k):
                        ref=th[i+1]
                        if i==h-1:
                            ref=plus(ref,d)
                        need(tp[i]==ref,(k,h,ell,i,"shift covariance"))
                        cov+=1
    return count,cov


def quadratic(u=0,v=0):
    return (F(u),F(v))


def qa(a,b):
    return (a[0]+b[0],a[1]+b[1])


def qm(a,b):
    return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def qs(a,x):
    return qm(a,(F(x),F(0)))


def qsub(a,b):
    return qa(a,qs(b,-1))


def qmat(A,x):
    return tuple(qa(qs(x[0],r[0]),qs(x[1],r[1])) for r in A)


def qsum(v):
    s=quadratic()
    for x in v:
        s=qa(s,x)
    return s


def qdot(a,b):
    return qsum(qm(x,y) for x,y in zip(a,b))


def qvadd(a,b):
    return tuple(map(qa,a,b))


def qvsub(a,b):
    return tuple(map(qsub,a,b))


def periodized_telescope():
    # unstable and stable projections for T, exactly in Q(sqrt(2)).
    sroot=quadratic(0,1)
    def project_up(d):
        return (qa(quadratic(F(d[0],2)),qs(sroot,F(d[1],4))),
                qa(quadratic(F(d[1],2)),qs(sroot,F(d[0],2))))
    Ti=((3,-2),(-4,3))
    count=0
    for d in ((1,0),(0,1),(2,-3),(-7,4)):
        du=project_up(d)
        ds=qvsub(tuple(quadratic(i) for i in d),du)
        for R in range(1,12):
            xi={0:du}
            for t in range(-1,-R-2,-1):
                xi[t]=qmat(Ti,xi[t+1])
            v=ds
            for t in range(1,R+2):
                v=qmat(T,v)
                xi[t]=tuple(qs(a,-1) for a in v)
            r={t:(quadratic(F(t*t+3*t,19)),quadratic(F(2*t-5,17)))
               for t in range(-R-1,R+2)}
            observed=qsum(qdot(xi[t],qvsub(r[t],qmat(L,r[t-1])))
                          for t in range(-R,R+1))
            seam=qdot(tuple(quadratic(i) for i in d),r[0])
            ideal=qsub(qa(seam,qdot(qmat(tr(L),xi[R+1]),r[R])),
                       qdot(qmat(tr(L),xi[-R]),r[-R-1]))
            need(observed==ideal,(R,d,"telescope"))
            count+=1
    return count


def first_holonomy_harmonic():
    # q=(-1,0), projection P_s(S) in the (1,sqrt(2)) basis:
    # P_s(S) J q=(-sqrt(2)/2,1/2), hence q·P_s(S)Jq=sqrt(2)/2.
    p=(-1,0)
    jp=J(p)
    psjp=(qa(qs(quadratic(F(1,2)),jp[0]),qs(quadratic(0,F(-1,2)),jp[1])),
          qa(qs(quadratic(0,F(-1,4)),jp[0]),qs(quadratic(F(1,2)),jp[1])))
    phase=qdot(tuple(quadratic(v) for v in p),psjp)
    need(phase==quadratic(0,F(1,2)),phase)
    gminus=(F(1,20),F(1,200))
    derivative_over_pi=tuple(qs(phase,-2*c) for c in gminus)
    need(derivative_over_pi==(quadratic(0,F(-1,20)),quadratic(0,F(-1,200))),
         derivative_over_pi)
    # Both directions leave the horizontal strip |l|<=1 after one step.
    for A in (T,tr(L)):
        x=p
        for r in range(1,41):
            y=act(A,x)
            need(abs(y[1])>max(1,abs(x[1])),(A,r,x,y))
            x=y
    return 80

def main():
    g,c=gauge()
    p=periodized_telescope()
    a=first_holonomy_harmonic()
    need(g>2000 and c>2000 and p==44,(g,c,p))
    print(f"PASS exact lift gauges={g}, clustered covariance={c}, classical telescopes={p}, first-harmonic orbit={a}")


if __name__=="__main__":
    main()
