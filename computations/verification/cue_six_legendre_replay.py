"""Exact projection arithmetic for the CUE and sine unit-window void."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial

from return_void_rounding_replay import check, arctan


def polynomials(k):
    # P_j(2x) via (j+1)P_{j+1}=(2j+1)(2x)P_j-jP_{j-1}.
    p=[[Q(1)],[Q(0),Q(2)]]
    for j in range(1,k-1):
        nxt=[Q(0)]+[2*(2*j+1)*c/(j+1) for c in p[-1]]
        for m,c in enumerate(p[-2]):
            nxt[m]-=j*c/(j+1)
        p.append(nxt)
    return p


def moment(n):
    return Q(0) if n%2 else Q(1,2**n*(n+1))


def determinant(m):
    n=len(m)
    ans=Q(0)
    for a in permutations(range(n)):
        s=Q((-1)**sum(a[i]>a[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(a):
            s*=m[i][j]
        ans+=s
    return ans


def main():
    p=Q(3141592653589793,10**15); pi_err=Q(1,10**15)
    a,b=arctan(Q(1,5),20)
    c,d=arctan(Q(1,239),8)
    check(p-pi_err<16*a-4*d<16*b-4*c<p+pi_err,"pi error")
    check(Q(8,5)**21/factorial(21)<pi_err/2,"Taylor error")
    check(4*Q(22,7)**2<40,"kernel second derivative")
    check(3*pi_err+Q(40,24*10**12)<Q(2,10**12),"entry error")
    poly=polynomials(6)
    cols=[]
    # Strip the constant i^j parity phase before real polynomial integration.
    for i,f in enumerate(poly):
        cols.append([Q(0) if n%2!=i%2 else
                     (-1)**(n//2)*(2*p)**n/factorial(n)*
                       sum(c*moment(n+j) for j,c in enumerate(f))
                     for n in range(21)])
    A=[[Q(0) if i%2!=j%2 else sum(c*d*moment(m+n)
          for m,c in enumerate(a) for n,d in enumerate(b) if c and d)
          for j,b in enumerate(cols)] for i,a in enumerate(cols)]
    trace=sum((2*i+1)*A[i][i] for i in range(6))
    det=Q(1)
    for block in ((0,2,4),(1,3,5)):
        M=[[Q(i==j)-(2*j+1)*A[i][j] for j in block] for i in block]
        det*=determinant(M)
    e=Q(132,10**12); det_err=Q(8,10**10)
    check(6*e*(1+e)**5<det_err,"determinant error")
    low=det-det_err-(1-trace+e); hi=det+det_err
    check(Q(170217412,10**9)<low<hi<Q(170217426,10**9),"two-sided void")
    s=Q(2236,1000)
    check(s*s<5 and Q(22,7)**2*(1/s+Q(1,3))/12<Q(65,100),"finite-to-limit coefficient")
    print(f"proxy determinant={float(det):.14f}, omitted trace={float(1-trace):.7g}")
    print(f"verified lower={float(low):.14f}, upper={float(hi):.14f}")


if __name__=="__main__":
    main()
