"""Finite exact circle minorant and rigorous constants."""
from fractions import Fraction as F

def require(v,label):
    if not v:raise RuntimeError(label)
def verify(d,r):
    a={j:F(d-abs(j),d) for j in range(1-d,d)}
    L=sum(f*r**j for j,f in a.items())
    H=lambda n:r**abs(n)-sum(f*r**abs(n-j) for j,f in a.items())/L
    require(all(H(n)>=0 for n in range(d-1)), 'negative Fourier coefficient')
    require(all(H(n)==0 for n in range(d-1,2*d+1)), 'polynomial degree')
    P0=(1+r)/(1-r)
    H0=H(0)+2*sum(H(n) for n in range(1,d-1))
    require(H(0)+(P0-H0)/d==(1+r**d)/(1-r**d),'regular polygon equality')

def expm2(N):return sum(F((-2)**j,fac(j)) for j in range(N+1))
def fac(n):
    v=1
    for j in range(2,n+1):v*=j
    return v
def atan(x,N):return sum((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(N+1))
def li2(x,y,n):
    L=sum(x**j/F(j*j) for j in range(1,n+1))
    U=sum(y**j/F(j*j) for j in range(1,n+1))+y**(n+1)/((n+1)**2*(1-y))
    return L,U

if __name__=="__main__":
    for d in range(2,17):
        for r in (F(1,2),F(3,5),F(99,100)):verify(d,r)
    pi_lo=16*atan(F(1,5),25)-4*atan(F(1,239),24)
    pi_hi=16*atan(F(1,5),24)-4*atan(F(1,239),25)
    x,y=expm2(49),expm2(48)
    l2,u2=li2(x,y,28);l4,u4=li2(x*x,y*y,20)
    q_lo=pi_lo*pi_lo/24-u2/2+l4/4
    q_hi=pi_hi*pi_hi/24-l2/2+u4/4
    ln2_lo=2*sum(F(1,3)**(2*j+1)/(2*j+1) for j in range(22))
    ln2_hi=ln2_lo+2*F(1,3)**45/(45*(1-F(1,9)))
    require(F("0.34572727435")<q_lo<q_hi<F("0.34572727436"),'Q* enclosure')
    require(F("-0.34741990621")<q_lo-ln2_hi<q_hi-ln2_lo<F("-0.34741990619"),'lower score enclosure')
    print('45 exact circle minorants attain the regular polygon value')
    print('0.34572727435 < Q* < 0.34572727436')
    print('-0.34741990621 < Q* - log(2) < -0.34741990619')
