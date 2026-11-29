"""Independent exact caps and simplified Haar Cauchy bounds."""
from fractions import Fraction as Q
from math import factorial, prod

from return_void_rounding_replay import check, pi_bracket


def cap_cost(p, power, lo, hi):
    if power==1:
        return p * sum((-1)**(j+1)*(p*(lo if j%2 else hi))**(2*j)/
                       factorial(2*j+1) for j in range(1,5))
    return sum((-1)**j*(2**(2*j+1)-8)*(lo if j%2==0 else hi)**(2*j)*
               p**(2*j+1)/factorial(2*j+1) for j in range(2,6))


def cauchy(k,b,pi):
    # The squared Vandermonde numerator ∏_{j=1}^{k-1}(j!)² cancels all but k!.
    denominator = factorial(k)**2 * prod(2*j+1 for j in range(1,k+1))
    denominator *= prod(i+j+3 for i in range(k) for j in range(k))
    return b**(k*(k+2))*pi**(k*(k+1))/denominator


def main():
    lo,hi=pi_bracket()
    comm=Q(2945,10**5)**2*49/2
    half=Q(2126,200000)
    check(2*(half-half**3/6)>comm,"2u205 angular chord")
    check(Q(2945,10**5)*Q(184,10)+2*half==Q(56314,10**5),"2u205 angular sum")
    rows=[
        (2,203,4,6,1,Q(402,1000),Q(1,10**21)),
        (2,203,4,8,1,Q(248,1000),Q(1,10**43)),
        (2,203,4,10,1,Q(101,1000),Q(1,10**73)),
        (2,203,4,11,1,Q(30,1000),Q(1,10**92)),
        (2,203,4,20,2,Q(101,1000),Q(1,10**242)),
        (8,201,4,3,1,Q(248,1000),Q(1,10**3)),
        (8,201,4,4,1,Q(55,1000),Q(1,10**7)),
        (8,201,4,8,2,Q(55,1000),Q(1,10**19)),
        (8,203,2,8,2,Q(11115,100000),Q(674,10**22)),
        (2,205,2,6,2,Q(3851,100000),Q(606,10**10)),
    ]
    for m,r,j,k,b,v,h in rows:
        u,f=1,0
        for _ in range(r):
            u,f=u+2*f,u+f
        z=hi*b*r/u
        check(Q(8,3)*z*z<Q(1,10**12) if j==4 else z*z/6<Q(1,10**8),
              "smoothing at exact Pell size")
        p=Q(b,k)*(1-v)
        check(0<p<=Q(1,3),"polynomial domain")
        if j==4:
            d=Q(18329 if r==203 else 48099,10**5)
            defect=d**4+Q(1,10**12)
        else:
            a=Q(377622,10**6) if r==203 else Q(56314,10**5)
            defect=a*a/2-a**4/24+a**6/720+Q(1,10**8)
        check(cap_cost(p,j//2,lo,hi)>Q(b,k)*defect,("capped literal",m,r,k,b))
        check(cauchy(k,b,hi)<h,("finite Haar",k,b))
        print(f"{m}u{r}, k={k}, b={b}: capped >{float(v):.5f}, Haar <{float(h):.4g}")


if __name__=="__main__":
    main()
