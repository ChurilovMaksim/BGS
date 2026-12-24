#!/usr/bin/env python3
"""Exact modular controls for the half-Pell root; not a replay of analytic freeness."""
from math import gcd


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def mul(a,b,q):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%q
                 for i in range(2) for j in range(2))


def mpow(a,m,q):
    r=(1,0,0,1)
    while m:
        if m&1:
            r=mul(r,a,q)
        a=mul(a,a,q)
        m//=2
    return r


def main():
    C=(3,2,4,3); B=(2,1,2,2); I=(1,0,0,1)
    q=41; s=17; prev=None
    for n in range(1,17):
        require((s*s-2)%q==0 and s%41==17,'root lift')
        k=pow(s,-1,q)
        if prev is not None:
            require(k%(q//41)==prev,'compatible inverse digits')
        prev=k
        T=5*q//41; J=(T+1)//2
        R=tuple(k*b%q for b in B)
        require(mul(R,R,q)==C and R==mpow(C,J,q),'half-root equality')
        require(mpow(C,T,q)==I,'arithmetic period')
        require(J%5==3 and gcd(R[1],q)==gcd(R[2],q)==1,'half-root residue')
        for d in range(1,5):
            H=mpow(C,d,q)
            require(gcd(H[1],q)==gcd(H[2],q)==1,'offdiagonal valuation')
        # omega(e2, B e2)=-1 in stated raw label order.
        require(B[1]==1,'axis symplectic charge')
        new=q*41
        lift=[s+d*q for d in range(41) if ((s+d*q)**2-2)%new==0]
        require(len(lift)==1,'unique Hensel lift')
        s=lift[0];q=new
    print('PASS: 16 exact Hensel half-root levels, compatible digits and primitive offdiagonal residues')


if __name__=='__main__':
    main()
