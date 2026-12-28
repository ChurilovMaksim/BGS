"""Exact rational controls for the improved geometric pressure cutoff."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from math import lcm


def cutoff(n,x,upper):
    """Floor or ceil of x log_4 n by integer comparison."""
    a,b=x.numerator,x.denominator
    bound=n**a
    k=0
    while 4**(b*(k+1))<=bound:
        k+=1
    return k+int(upper and 4**(b*k)<bound)


def check_radius(r, beta, c):
    d=lcm(2,beta.denominator,c.denominator)
    x=4**int(d*(F(1,2)-beta))*r**int(d*(1-beta))
    y=4**(d//2)*r**int(d*c)
    return x<1 and y<1, x,y


def main():
    # c=1+aP. Each test has a radius above .5 that satisfies both
    # improved exponent inequalities. The limiting constraint changes
    # between the two fixtures.
    reports=[]
    regimes=[(F(1,4),F(5,4),F(11,20),F(3,5)),
             (F(1,10),F(2),F(53,100),F(3,5)),
             (F(1,2),F(4),F(4,5),F(9,10))]
    for beta,c,r,bad in regimes:
        good,x,y=check_radius(r,beta,c)
        badpass,xb,yb=check_radius(bad,beta,c)
        assert r>F(1,2) and good and not badpass
        step=lcm(2,beta.denominator)
        values=[]
        for scale in (2,4,8,16):
            n=41**(step*scale)
            sqrt_n=41**(step*scale//2)
            n_beta=41**int(beta*step*scale)
            k0=cutoff(n,1-beta,True)
            k1=cutoff(n,c,False)
            q=cutoff(n,F(1),False)
            assert k0<q<k1
            prev=4**(k0-1)
            assert F(prev,n)<=F(1,n_beta)
            assert F(4**k0,n)>=F(1,n_beta)
            base=F(1,sqrt_n)*sum(4**m*r**(m-1) for m in range(1,k0))
            middle=F(sqrt_n,n_beta)*sum(r**(m-1) for m in range(k0,k1+1))
            late=sqrt_n*r**k1/(1-r)
            # Independent termwise clipped geometric bound on entire
            # improved prefix, plus exact full unitary tail.
            exact=sqrt_n*sum(min(F(4**m,n),F(1,n_beta))*r**(m-1)
                             for m in range(1,k1+1))+late
            assert base+middle+late==exact
            values.append(exact)
        assert values[-1]<values[0]
        reports.append((str(beta),str(c),str(r),float(values[0]),float(values[-1]),
                        "intersection" if xb>=1 else "last-cutoff"))
    assert {v[-1] for v in reports}=={"intersection","last-cutoff"}
    print("Exact three-term envelopes, both limiting exponents and extended radii:",reports)


if __name__=="__main__":
    main()
