#!/usr/bin/env python3
"""Exact seven-adic convolution, diagonal, and resonant matching controls."""
from fractions import Fraction as F


def require(good, label):
    if not good:
        raise ArithmeticError(label)


def weight(v,u):
    return F(16*max(0,u-2*abs(6*v-3*u))**2,u*u)


def grid_sum(u):
    r=(u+6)//12
    return 32*(r-F(12*r*r,u)+F(12*r*(4*r*r-1),u*u))


def finite_grid_weights(e):
    return [(F(48,49) if i<e-1 else F(1))*F(1,49**i) for i in range(e)]


def convolution_finite(e):
    s=[grid_sum(7**(i+1)) for i in range(e)]
    a=finite_grid_weights(e)
    x=F(0)
    for i in range(e):
        for j in range(e):
            r,t=sorted((i,j))
            x+=a[i]*a[j]*((7**(r+1)-1)*s[t]-s[r])/2
    return x


def scaled_mass(a,e):
    if a%3:
        return 1
    x=a//3
    k=1
    while x%7==0 and k<e:
        x//=7
        k+=1
    return 7**(2*k)


def direct(e):
    n=7**e
    lo,hi=(5*n+3)//4,7*n//4
    mass=[scaled_mass(j,e) if j%3==0 else 0 for j in range(1,hi)]
    conv=diag=0
    clocks=0
    for m in range(lo,hi+1):
        wn=16*max(0,n-2*abs(2*m-3*n))**2
        conv+=wn*sum(mass[a-1]*mass[m-a-1] for a in range(1,m))
        clocks+=m-1
        if m%2==0:
            diag+=wn*mass[m//2-1]**2
    return F(conv,n**6), F(diag,n**6),clocks


def grid_diagonal_finite(e):
    total=F(0)
    for i in range(e):
        factor=F(1,7**(4*i))
        if i<e-1:
            factor*=1-F(1,7**4)
        u=7**(i+1)
        total+=factor*grid_sum(u)/2
    return total


def verify_match(e,r):
    n=7**e
    q=7**r
    L=3*7**(e-1-r)
    checked=0
    for m in range((5*n+3)//4,7*n//4+1):
        if m%L:
            continue
        all_dates=list(range(L,m,L))
        halves=([x for x in all_dates if 2*x<=m+1],
                [x for x in all_dates if 2*x>m+1])
        seen=[]
        for i,the_half in enumerate(halves):
            rm=[]
            if len(the_half)%2:
                rm=[the_half.pop(0 if i==0 else -1)]
                require(rm==([L] if i==0 else [m-L]),(e,r,m,rm))
                require(F(scaled_mass(L,e),n*n)==F(1,q*q),(e,r,L))
            seen.extend(rm)
            for x,y in zip(the_half[::2],the_half[1::2]):
                require(y-x==L and (2*x<=m+1)==(2*y<=m+1),
                        (e,r,m,x,y))
                seen.extend((x,y))
                checked+=1
        require(sorted(seen)==all_dates and len(seen)==len(set(seen)),(e,r,m))
    return checked


def B(z):
    return F(56,9)/(1-7*z)-F(32,7)/(1-z/7)+(-80/(1-z/49)-360/(1+z/49))/441


def verify_star_arithmetic():
    examples=0
    for e in range(1,8):
        n=7**e
        b,m=6*n//7,12*n//7
        def mul(x,y):
            return tuple((x[2*a]*y[c]+x[2*a+1]*y[c+2])%n
                         for a in range(2) for c in range(2))
        def power(k):
            a,x=(1,0,0,1),(3%n,2%n,4%n,3%n)
            while k:
                if k%2:
                    a=mul(a,x)
                x=mul(x,x);k//=2
            return a
        require(power(b)==power(m)==(1,0,0,1),(e,b,m))
        canonical = F(16)*(1-4*abs(F(12,7)-F(3,2)))**2
        require(canonical==F(16,49) and m*canonical/n==F(192,343),(e,m))
        require(len(range(m+1))-1==m,(e,m))
        examples+=1
    for n in range(2,10):
        full=(1<<n)-1
        F0=[(3*a*a+5*a+11*a.bit_count())%117 for a in range(full+1)]
        for b in range(n):
            total=0
            for D in range(full+1):
                if not (D>>b)&1:
                    continue
                B=D
                while True:
                    total+=(-1)**((D^B).bit_count())*F0[B]
                    if B==0:
                        break
                    B=(B-1)&D
            require(total==F0[full]-F0[full^(1<<b)],(n,b,total))
            examples+=1
    return examples


def main():
    clocks=0
    for e in range(1,5):
        cx,dx,num=direct(e)
        require(cx==convolution_finite(e),(e,cx,convolution_finite(e)))
        require(dx==grid_diagonal_finite(e),(e,dx,grid_diagonal_finite(e)))
        clocks+=num
    checks=sum(verify_match(e,r) for e,r in ((3,1),(4,1),(5,2),(6,2),(6,3)))
    C=F(48,49)**2*(F(343,48)*B(F(1,49))-F(14,3)*B(F(1,343)))
    D=(1-F(1,7**4))*B(F(1,7**4))/2
    require(C==F(80600387828744,10071566693925),C)
    require(D==F(48755638960,145385420427),D)
    require(F(8002,1000)<C<F(8003,1000) and F(335,1000)<D<F(336,1000),(C,D))
    star=verify_star_arithmetic()
    print(f"PASS exact bare convolution {C}, diagonal {D}; {clocks} finite gap pairs, {checks} matched supports, {star} return/star controls")


if __name__=="__main__":
    main()
