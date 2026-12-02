#!/usr/bin/env python3
"""Exact finite checks of bare affine partners; not a fixed-pin asymptotic proof."""
from collections import deque
from fractions import Fraction as F


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def add(a,b):
    return (a[0]+b[0],a[1]+b[1])


def scale(n,a):
    return (n*a[0],n*a[1])


def coeff_audit():
    # r=(1-cos7q)(1+cos q), pure 1D real integer Laurent coefficients.
    r={}
    for i,c in [(-7,-F(1,2)),(0,1),(7,-F(1,2))]:
        for j,d in [(-1,F(1,2)),(0,1),(1,F(1,2))]:
            r[i+j]=r.get(i+j,0)+c*d
    def horizontal(k):
        return (F(r.get(k,0),10),F(r.get(k+1,0)-r.get(k-1,0),200))
    a=horizontal(1);b=scale(4,horizontal(2))
    check(a==(F(1,20),-F(1,200)) and b==(0,-F(1,100)), "horizontal jets")
    ac=(a[0],-a[1]); bis=mul(b,mul(ac,ac))
    check(bis==(F(20,4000000),-F(99,4000000)), "bispectrum")
    alpha=(F(-3,5),F(4,5))
    ratio=mul(alpha,alpha);power=mul(mul(ratio,ratio),mul(ratio,ratio))
    sqdist=(power[0]-1)**2+power[1]**2
    check(sqdist==F(672,625)**2, "fourth-root gap")
    # These four frequencies miss the original vertical slab for every iterate,
    # by Q=l^2-2k^2=2 and even l; test both signs of exponents exactly.
    n=0
    for p,q in [(1,2),(1,-2),(-1,2),(-1,-2)]:
        for sign in (-1,1):
            u,v=p,q
            for _ in range(49):
                check(v*v-2*u*u==2 and v%2==0 and abs(v)>=2, "orbit slab")
                u,v=3*u+sign*2*v,sign*4*u+3*v
                n+=1
    return n


def period(m):
    a,b=1,0
    for _ in range(m):
        a,b=3*a-4*b,3*b-2*a
    H=2*(a-1)
    def loc(q,p):return (q%H,p%H)
    def adv(x):q,p=x;return loc(3*q-4*p,3*p-2*q)
    def tform(x,B):
        q,p=x
        return loc(B[0]*q+B[1]*p,B[2]*q+B[3]*p)
    def nu(x):
        q,p=x;u=(a-1)*q+2*b*p; v=b*q+(a-1)*p
        check(u%H==0 and v%H==0,"winding")
        u//=H;v//=H
        return (u*p-v*q+u*v*H)%(2*H)
    # Columns of adj(L^m-I) mod its absolute determinant H.
    dis=[(a-1,-b),(-2*b,a-1)];seen={(0,0)};Q=deque(seen)
    while Q:
        q,p=Q.popleft()
        for u,v in dis:
            z=loc(q+u,p+v)
            if z not in seen:
                seen.add(z);Q.append(z)
    check(len(seen)==H,"full sector enumeration")
    I=(-1,0,0,-1);R=(1,0,0,-1);T=(-1,0,0,1)
    for x in seen:
        vx=nu(x)
        for B in (I,R,T):
            check(nu(tform(x,B))==vx,"bare inverse partner action")
    can={};size={}
    for x in seen:
        if x in can:continue
        z=x;o=[]
        while True:
            o.append(z);z=adv(z)
            if z==x:break
        q=min(o);size[q]=len(o)
        for z in o:can[z]=q
    acc=generic=nprim=0
    for z,sz in size.items():
        if sz!=m:continue
        parts={can[tform(z,B)] for B in (I,R,T)}-{z}
        nprim+=1;generic+=len(parts)==3;acc+=len(parts)
    check(acc>=3*generic and acc<=3*nprim,"once-counted multiplicity")
    return (m,H,nprim,generic,F(m*m*acc,H))


def main():
    checks=coeff_audit()
    actual=[period(m) for m in range(1,8)]
    expected=[(1,4,4,0,F(0)),(2,32,14,0,F(3,2)),(3,196,64,16,F(216,49)),
              (4,1152,280,168,F(76,9)),(5,6724,1344,1024,F(21200,1681)),
              (6,39200,6496,5744,F(4041,245)),(7,228484,32640,30736,F(1152872,57121))]
    check(actual==expected,"exact orbit table")
    print("PASS",checks,"slab checks;",3*sum(x[1] for x in actual),
          "bare partner phases; exact seven-period once-counted orbit table.")


if __name__=="__main__":
    main()
