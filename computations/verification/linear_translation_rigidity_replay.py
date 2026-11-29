"""Symbolic checks for the drift/shear inputs, not a proof of time-map rigidity."""
import sympy as sp


def check(c, msg):
    if not c:
        raise ValueError(msg)


def main():
    q,c,s=sp.symbols("q c s", real=True)
    r=lambda q: (1-sp.cos(14*sp.pi*q))*(1+sp.cos(2*sp.pi*q))
    R=r(q+sp.Rational(1,2))
    G=sp.cos(14*sp.pi*q)-sp.Rational(1,10)+r(q)/10+r(q)*sp.sin(2*sp.pi*q)/100
    table=[]
    for x in (0,sp.Rational(1,2)):
        rr=sp.simplify(sp.diff(R,q,2).subs(q,x)/sp.pi**2)
        check(sp.simplify(R.subs(q,x))==0,"hopping vanishes")
        check(sp.simplify(sp.diff(R,q).subs(q,x))==0,"hopping derivative vanishes")
        check(sp.simplify(sp.diff(G,q).subs(q,x))==0,"equilibrium")
        table.append(rr)
    check(table==[8,392],"shear amplitude")
    g=sp.expand(sp.diff(G,q)*100/(2*sp.pi)).subs(
        {sp.sin(14*sp.pi*q):0,sp.cos(14*sp.pi*q):-1,
         sp.sin(2*sp.pi*q):s,sp.cos(2*sp.pi*q):c}, simultaneous=True)
    check(sp.Poly(sp.expand(g+20*s-4*c*c-2*c+2),s,c).rem(
        sp.Poly(s*s+c*c-1,s,c)).is_zero,"literal drift polynomial")
    print("symbolic drift polynomial and two distinct shear harmonics verified")


if __name__=="__main__":
    main()
