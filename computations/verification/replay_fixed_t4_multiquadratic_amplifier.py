#!/usr/bin/env python3
"""Exact finite controls for integer norm multipliers and affine-cube norm divisibility.
The separation, alias rigidity, all-order limit and process arguments are analytic.
"""
from math import gcd,isqrt
from fractions import Fraction


def require(c,label):
    if not c:raise RuntimeError(label)


def prime(k):
    return k>=2 and all(k%x for x in range(2,isqrt(k)+1))


def crt(a,m,b,n):
    return (a + m*((b-a)*pow(m,-1,n)%n))%(m*n)


def make_norms(p,J):
    norms=[]; witnesses=[]
    for j in range(J):
        ell=next(l for l in range(3,10000,2)
                 if l!=p and prime(l) and pow(8,(l-1)//2,l)==1 and
                 all(b%l for b in norms))
        mod=ell*ell
        root=next(x for x in range(ell) if (x*x-8)%ell==0)
        x0=next(root+k*ell for k in range(ell) if ((root+k*ell)**2-8)%mod)
        y=crt(1,mod,0,p)
        x=crt(x0,mod,1,p)
        while x*x<=8*y*y:x+=mod*p
        b=x*x-8*y*y
        require(b>0 and b%p==1 and b%ell==0 and b%mod!=0,'fresh prime witness')
        require(all(a%ell for a in norms),'independence from previous squareclasses')
        norms.append(b);witnesses.append((x,y,ell))
    return norms,witnesses


def roots(b,p,n):
    v=1;Q=p
    for _ in range(1,n):
        Q1=Q*p
        v=next(v+j*Q for j in range(p) if ((v+j*Q)**2-b)%Q1==0)
        Q=Q1
    return v


def prod_rad(A,B,norms):
    C={}
    for i,a in A.items():
        for j,b in B.items():
            factor=1
            for k,n in enumerate(norms):
                if (i&j)>>k&1: factor*=n
            C[i^j]=C.get(i^j,0)+a*b*factor
    return {i:a for i,a in C.items() if a}


def norm_prod(index,norms):
    b=1
    for i,x in enumerate(norms):
        if index>>i&1:b*=x
    return b


def check_affine_norm(norms,p,Q,n,d,g0):
    betas=[roots(b,p,n) for b in norms]
    def beta(g):
        v=1
        for i,b in enumerate(betas):
            if g>>i&1:v=v*b%Q
        return v
    H=list(range(4)) # linear H=<e0,e1>, D=4
    C=1
    for h in H:C*=norm_prod(h,norms)
    co={}
    for h in H:
        a=(d*beta(g0^h))%Q
        if a>Q//2:a-=Q
        A=norm_prod(g0&h,norms)*a
        co[h]=A*(C//norm_prod(h,norms))
    require(co[0]!=0,'nonzero trivial coefficient')
    total={0:1}
    for chi in H:
        total=prod_rad(total,{h:(-1 if (chi&h).bit_count()%2 else 1)*v
                             for h,v in co.items()},norms)
    require(set(total)=={0} and total[0]!=0 and total[0]%(Q**3)==0,
            'exact affine multiquadratic norm divisibility')


def main():
    p=11;norms,witnesses=make_norms(p,3)
    for n in range(1,5):
        Q=p**n
        for d in (1,2,Q//2,Q-1,p**(n-1)):
            for g0 in (0,1,4,5):check_affine_norm(norms,p,Q,n,d,g0)
    for r in range(2,31):
        V=0
        while p**(V+1)<=2*r:V+=1
        require(p**(V+1)>2*r,'depth alias support')
        epsilon=Fraction(1,100*r);gamma=epsilon
        require(Fraction(1,8)+4*r*epsilon<Fraction(1,2),'alias integrality separation')
        require(-1+gamma*(r-1)<0,'squared count exponent')
    print('PASS: independent integer norm witnesses, 80 exact affine cube norm divisibilities, all-order depth and exponent inequalities')


if __name__=='__main__':
    main()
