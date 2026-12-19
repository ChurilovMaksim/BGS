"""Finite exact torsion arithmetic and circulant Gram spectrum."""
from fractions import Fraction as F
from math import gcd


def require(x):
    if not x:
        raise ArithmeticError("macroscopic torsion Gram replay")


def mm(a,b,d):
    return tuple(tuple(sum(x*y for x,y in zip(row,col))%d for col in zip(*b)) for row in a)


def mpow(a,t,d):
    z=((1,0),(0,1))
    while t:
        if t&1:
            z=mm(z,a,d)
        a=mm(a,a,d)
        t//=2
    return z


def main():
    p=41
    L=((3,2),(4,3))
    I=((1,0),(0,1))
    checks=0
    for n in range(2,14):
        N=p**n
        T=5*N//p
        require(mpow(L,T,N)==I)
        for e in range(1,n//2+1):
            d=p**e
            for a in (0,1,2,d-1,d//p,p,p*p,p*p+1):
                a%=d
                q=d//gcd(a,d)
                z=mpow(L,a*T//d,N)
                diff=tuple(tuple((x-y)%N for x,y in zip(r,s)) for r,s in zip(z,I))
                if q==1:
                    require(z==I)
                else:
                    require(all(x%(N//q)==0 for r in diff for x in r))
                    (x,y),(u,v)=tuple(tuple(x//(N//q) for x in r) for r in diff)
                    require((x*v-y*u)%p!=0)
                checks+=1
    modes=0
    for e in range(1,7):
        d=p**e
        require(sum(F(p**j-p**(j-1),p**(2*j)) for j in range(1,e+1))+1
                ==F(42,41)-F(1,41*d))
        for r in range(e+1):
            nu=0 if r==e else p**r
            val=F(1)+sum(F(p**j*int(nu%p**j==0)-p**(j-1)*int(nu%p**(j-1)==0),p**(2*j))
                          for j in range(1,e+1))
            require(val==1+F(1,p)*(1-F(1,p**r))-(0 if r==e else F(1,p**(r+2))))
            require(val>=1-F(1,p**2))
            modes+=1
    for n in range(2,14):
        N=p**n
        require(F(5*N,p*p)/N==F(5,p*p))
    print(f"Native arithmetic torsion image and Weyl support: {checks} exact cases")
    print(f"Ramanujan eigenvalues and uniform inverse Gram: {modes} rational modes")


if __name__=="__main__":
    main()
