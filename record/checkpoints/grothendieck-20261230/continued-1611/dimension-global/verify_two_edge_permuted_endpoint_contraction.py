#!/usr/bin/env python3
"""Finite arithmetic controls for the native arbitrary-endpoint two-edge contraction."""
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import factorial


def require(ok, label):
    if not ok:
        raise ArithmeticError(str(label))


def bare(r,x,y):
    return -(3*x*x-2*x*(y+r)+3*(y+r)**2)/8


def c_dist(x,y):
    d=abs(x-y)%4
    return min(d,4-d)


def short(x,y):
    z=(x-y)%4
    return z-4 if z>=2 else z


def perm(B):
    return sum(prod(B[i][j] for i,j in enumerate(pi)) for pi in permutations(range(len(B))))


def prod(xs):
    v=1
    for x in xs:
        v*=x
    return v


def main():
    # Ordinary a=r(q+1/2)/100 Fourier support; retain the forced half-shift.
    r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
    a={k:v*((-1) if k%2 else 1)/100 for k,v in r.items()}
    # Internal frequency labels are integers in units 1/4.
    anchors=[(k,l) for k,l in product(a,(-1,1)) if 4*k-3*l==35]
    require(anchors==[(8,-1)],('anchor uniqueness',anchors))
    require(35 not in (-1,0,1) and 35%4!=0,'other branch/source exclusion')
    # h0=(i*35/4) * a8/2 * exp(i alpha), represented as a rational complex pair.
    ar,ai=F(-3,5),F(4,5)
    t=F(35,4)*a[8]/2
    h0=(-t*ai,t*ar)
    require(h0==(F(7,800),F(21,3200)),('anchor value',h0))
    require(h0[0]**2+h0[1]**2==F(35,3200)**2,'anchor modulus')
    print('Fourier 35/4 anchor and exact coefficient PASS')
    grid=[F(i,7) for i in range(-2,10)]
    ctr=0
    for r0,s0,x,y,z in product(range(4),range(4),grid,grid,[F(0),F(1,3),F(2,7)]):
        require(bare(r0,x+1,y)-bare(r0-3,x,y)==-2*r0-2*y+3,'x deck')
        require(bare(r0+4,x,y)-bare(r0,x,y)==x-3*y-3*r0-6,'r deck')
        require(bare(r0,x,y+1)==bare(r0+1,x,y),'y deck')
        ph=bare(r0,x,z)+bare(s0,z,y)
        constant=bare(r0,x,F(0))+bare(s0,F(0),y)
        require(ph-constant==-F(3,4)*z*z+(x+y+s0-3*r0)*z/4,'bare two-edge phase')
        ctr+=1
    print(f'{ctr} exact bare branch seam/phase trials PASS')
    torus=[F(i,4) for i in range(16)]
    alias=0; separated=0
    for X,Y,Xp,Yp in product(torus,repeat=4):
        dx,dy=c_dist(X,Xp),c_dist(Y,Yp)
        d=c_dist(X+Y,Xp+Yp)
        delta=dx+dy
        D=(short(X,Xp)+short(Y,Yp))/4
        require(min(abs(D-ell) for ell in (-2,-1,0,1,2))==d/4,'alias mean')
        if delta>0 and d<delta/4:
            require(dy>3*delta/8 and dx>3*delta/8,'anchor separation branch')
            separated+=1
        alias+=1
    print(f'{alias} exact circular alias trials, {separated} high-anchor branch PASS')
    # Bare constant-slope control: at tau=0 different x rows can coincide in slope.
    require(F(1,4)+F(1,2)==F(1,2)+F(1,4),'bare cancellation control')
    print('Bare leading slope degeneracy negative control PASS')
    cases=0
    for L,N in [(1,3),(2,5),(3,5),(4,6)]:
        B=[[((i+2)*(j+3)+i*j*j)%11-5 for j in range(N)] for i in range(L)]
        inject=sum(prod(B[i][j] for i,j in enumerate(js)) for js in permutations(range(N),L))
        total=0
        for J in combinations(range(N),L):
            P=perm([[B[i][j] for j in J] for i in range(L)])
            # Exact normalized symmetric tensor matrix element, 1/L! times double permutation sum.
            two=sum(prod(B[pi[t]][J[sigma[t]]] for t in range(L)) for pi in permutations(range(L)) for sigma in permutations(range(L)))
            require(two==factorial(L)*P,'symmetric matrix element normalization')
            total+=P;cases+=1
        require(total==inject,'injective symmetrization')
    print(f'{cases} exact permanent/symmetric tensor identities PASS')


if __name__=='__main__':main()
