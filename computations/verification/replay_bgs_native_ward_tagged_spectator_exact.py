"""Exact modular midpoint and clock normalization controls (no operator bounds)."""
from fractions import Fraction as F
from itertools import product

def require(test, text):
    if not test:
        raise RuntimeError(text)

def modular(N):
    inv8=pow(8,-1,N)
    S=lambda x,y: (2*x*y-3*x*x-3*y*y)*inv8 % N
    def Phi(xc,x,xn,yc,y,yn):
        return S(xc,x) + S(x,xn)-S(yc,y)-S(y,yn)
    for xc,x,xn,yc,y,yn in product(range(3),repeat=6):
        r=(xc-yc)-6*(x-y)+(xn-yn)
        p0=Phi(xc,x,xn,yc,y,yn)
        for t in range(N):
            p1=Phi(xc,x+4*t,xn,yc,y+4*t,yn)
            require((p1-p0-r*t)%N==0,"common translate")
    print(f"N={N}: exact paired midpoint identity")

def int_poly(coef,a,b):
    return sum(c*(b**(j+1)-a**(j+1))/F(j+1) for j,c in enumerate(coef))
def moments():
    a,m,b = F(5,4),F(3,2),F(7,4)
    coeff = ((400,-640,256),(784,-896,256))
    z=sum(int_poly(c,x,y) for c,(x,y) in zip(coeff,((a,m),(m,b))))
    o=sum(int_poly((0,)+c,x,y) for c,(x,y) in zip(coeff,((a,m),(m,b))))
    require(z==F(8,3) and o==4,"tent moments")
    print(f"canonical tent moments: {z}, {o}")

if __name__=="__main__":
    for n in (17,41,97): modular(n)
    moments()
