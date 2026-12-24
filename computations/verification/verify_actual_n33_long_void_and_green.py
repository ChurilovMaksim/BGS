from fractions import Fraction as F
import math
import sys

def need(ok, what):
    if not ok:
        raise ArithmeticError(what)

def atan_bracket(x):
    lo = sum(((-1)**j)*x**(2*j+1)/F(2*j+1) for j in range(20))
    return lo, lo+x**41/41

def main():
    pl=F("3.141592653589793")
    ph=F("3.141592653589794")
    al,ah=atan_bracket(F(1,5))
    bl,bh=atan_bracket(F(1,239))
    need(pl<16*al-4*bh<16*ah-4*bl<ph,"Machin pi")
    D=F(41,5); a=F(7,20); c=F(39,100); d0=F(7,10)
    kl,kh=2*pl/D,2*ph/D
    sl,sh=d0*kl,d0*kh
    F0=sl**2/2-sh**4/24-c*(d0-a)
    dl=kl*(sl-sh**3/6)-c
    dh=kh*(sh-sl**3/6+sh**5/120)-c
    tang=F0-max(abs(dl),abs(dh))*max(d0-a,D/4-d0)
    need(0<sl<sh<1 and tang>F(".001783437"),"tangent of convex part")
    need(1-c*(D/4-a)>0 and 2-c*(D/2-a)>0,"concave endpoints")
    delta=F(".03585")
    h2=1-(2*a+2)/D-delta/c
    h65=1-(2*a+F(13,2))/D-delta/c
    need(h2==F(61701,106600)>F(".5788"),"length two native")
    need(h65==F(3201,106600)>F(".03"),"length 6.5 native")
    a0=F(401,16)
    b0=F(1936,49)
    def Df(x):
        return (2-x)*(a0+b0*x*x)
    t0=F(23,20)
    deriv=-a0+4*b0*t0-3*b0*t0*t0
    mhigh=max(Df(0),Df(F(2,3)),Df(t0)+abs(deriv)*max(t0-F(2,3),2-t0))
    need(mhigh<66,"Green triangle coefficient")
    g5=F(5,33)*(4/(1-h2)-2)
    need(g5==F(1683010,1481667)>F("1.135"),"native Green >1.135")
    xg=F(9,5); ell=F(5,8)
    A=xg*xg+xg**4/10000; B=F(1936,49)
    def Dg(d):
        return (ell-d)*(A+B*d*d)
    t0=F(1,3)
    dg=-A+2*B*ell*t0-3*B*t0*t0
    mg=max(Dg(0),Dg(ell/3),Dg(t0)+abs(dg)*max(t0-ell/3,ell-t0))
    need(mg<F(9,4),"Green 9/5 triangle")
    psmall=(ell+2*a)/D+delta/c
    gsmall=F(8,5)*(4*ell-6*psmall)
    need(gsmall>F("1.566"),"native Green 9/5 >1.566")
    exp18=sum(xg**j/math.factorial(j) for j in range(13))
    exp18+=xg**13/math.factorial(13)/(1-xg/14)
    need(exp18<F(200,33),"e^-1.8>.165")
    cuegreen=1-2/xg+2*(1-F(33,200))/xg**2
    need(cuegreen<F(".405"),"CUE Green 9/5 <.405")
    need(4+2*(2/xg+F(".01"))<F("6.25"),"CUE variance")
    need(F("6.25")<5*(F("1.566")-F(".405"))**2,"CUE Green 9/5 tail")
    p=F(".022")**3
    x=F(23,10)
    upper=sum(x**j/math.factorial(j) for j in range(13))
    upper+=x**13/math.factorial(13)/(1-x/14)
    need(upper<10,"log(1000)>6.9")
    need(F(".015")*F("6.9")-999*p>F(".092"),"Chernoff exponent")
    need(F(66)*F(3,197)>1,"tiling conditional factor")
    print(f"PASS optimize={sys.flags.optimize}; certified lower tangent > .001783437; H(2) > .5788; H(6.5) > .03; p < .000010648; G(5) > 1.135; G(9/5) > 1.566")
if __name__=="__main__":
    main()
