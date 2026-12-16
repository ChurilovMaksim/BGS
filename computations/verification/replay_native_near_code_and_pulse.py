#!/usr/bin/env python3
"""Exact finite checks for native near-code saturation and the homoclinic pulse.

No spectral traces, physical invariant measure or asymptotic phase is sampled.
The analytic proofs use the actual map; these regressions certify selected
rational interfaces and bare witness margins only.
"""
import json
from fractions import Fraction as F
from itertools import product


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def mat(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0,1))
                       for j in (0,1)) for i in (0,1))


def vec(A,x):
    return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])


E=((1,0),(0,1))
L=((3,-4),(-2,3))
T=((6,-1),(1,0))


def powm(A,m):
    r=E
    for _ in range(m):r=mat(A,r)
    return r


def center(q):return (q+F(1,2))%1-F(1,2)


def label(q):return ((7*(q%1)+F(1,2))//1)%7


def rigid_guard():
    tested=accepted=0
    by_type={"zero":0,"alternating":0,"grazing":0}
    for m in range(1,11):
        A=powm(T,m)
        a,b,c,d=1-A[0][0],-A[0][1],-A[1][0],1-A[1][1]
        den=a*d-b*c
        check(den!=0,"periodic recurrence inverter")
        for w in product((-1,0,1), repeat=m):
            u,v=0,0
            for j in w:
                u,v=6*u-v-j,u
            x,y=d*u-b*v,-c*u+a*v
            cur=[]
            for j in w:
                cur.append(x)
                x,y=6*x-y-j*den,x
            tested+=1
            if any(1000*abs(z)>143*abs(den) for z in cur):continue
            accepted+=1
            if all(j==0 for j in w):by_type["zero"]+=1
            elif all(w[k] and w[k]==-w[(k+1)%m] for k in range(m)):
                by_type["alternating"]+=1
                check(all(abs(8*z)==abs(den) for z in cur),"alternating amplitude")
            else:
                check(m%3==0 and set(w[:3])=={-1,0,1} and w==w[:3]*(m//3),
                      "unexpected bounded winding")
                check(all(z==0 or abs(7*z)==abs(den) for z in cur),"grazing amplitude")
                by_type["grazing"]+=1
    return dict(words=tested,accepted=accepted,types=by_type)


def lift_and_pulse():
    sizes=coords=one=0
    for m in range(8,129):
        A=powm(L,m)
        a,b,c,d=1-A[0][0],-A[0][1],-A[1][0],1-A[1][1]
        den=a*d-b*c
        z=(F(-b,den)%1,F(a,den)%1)
        w=z
        x=(F(1,8),F(1,2))
        high=[];bits=[]
        for t in range(m):
            if abs(center(w[0]))>F(1,5):high.append(t)
            bits.append(label(x[0])!=label(x[0]+w[0]))
            w=tuple(z%1 for z in vec(L,w))
            x=tuple(z%1 for z in vec(L,x))
            coords+=1
        check(w==z and high==[0],"cyclic impulse marker")
        check(z!=tuple((-u)%1 for u in z),"opposed impulse distinct")
        if m%4==0:
            check(bits[0] and sum(bits)==1,"one native cut discrepancy")
            one+=1
        sizes+=1
    return dict(periods=sizes,clock_positions=coords,one_defect_witness_periods=one)


def local_bounds():
    alo,ahi=F(17677,100000),F(17678,100000)
    rhi=F(172,1000)
    # Exact a=1/(4 sqrt(2)); r=3-2 sqrt(2).
    check(32*alo*alo<1<32*ahi*ahi,"a bracket")
    check((3-rhi)**2<8 and rhi<1,"r bound")
    extra=6*ahi*rhi**5/(1-rhi)
    u=alo-2*ahi*rhi*rhi/(1-rhi)-extra
    v=alo*(1-rhi)-2*ahi*rhi**3/(1-rhi)-extra
    check(u>F(163,1000) and v>F(143,1000),"finite Green windows")
    check(7*F(143,1000)-(1-2*F(143,1000))/6<1,"adjacent equal nonzero")
    return [str(u),str(v)]


def moments():
    out=[]
    for k in (0,1,2):
        from math import comb
        ans=F(0)
        for j in range(0,k+1,2):
            # Integral of u^j(1-u)^2 on [0,1].
            poly=F(1,j+1)-F(2,j+2)+F(1,j+3)
            ans+=32*comb(k,j)*F(3,2)**(k-j)*F(1,4)**(j+1)*poly
        out.append(ans)
    check(out==[F(8,3),F(4),F(361,60)],"canonical moments")
    return [str(a) for a in out]


def endpoint_prefactor():
    """Exact geometry of the terminal clocks and geometric tail identity."""
    def coeff(u, q):
        return u*u/(1-q)+2*u*q/(1-q)**2+q*(1+q)/(1-q)**3
    edge_checks = tail_checks = 0
    for N in range(5, 151, 2):
        top=F(7*N,4)
        topm=top//1
        u=top-topm
        check(u==(F(3,4) if N%4==1 else F(1,4)), "odd endpoint residue")
        for m in range(1+5*N//4,topm+1):
            t=F(m,N)
            w=16*(1-4*abs(t-F(3,2)))**2
            edge=256*(u+topm-m)**2/N**2
            check(w <= edge, "endpoint majorant")
            if t >= F(3,2):
                check(w == edge, "endpoint exact right branch")
            edge_checks+=1
    for u,q,M in product((F(1,4),F(3,4)), (F(1,2),F(1,3),F(3,4)), range(1,25)):
        partial=sum((u+j)**2*q**j for j in range(M))
        check(partial+q**M*coeff(u+M,q)==coeff(u,q), "closed geometric quadratic tail")
        tail_checks+=1
    return dict(edge_checks=edge_checks, geometric_tail_checks=tail_checks)


if __name__=="__main__":
    print(json.dumps(dict(rigidity=rigid_guard(),pulse=lift_and_pulse(),
                          local_green_lower=local_bounds(),canonical_moments=moments(),
                          pressure_edge=endpoint_prefactor()),
                     sort_keys=True))
