#!/usr/bin/env python3
"""All-degree rationality checks on an actual cubic toral example.
Stdlib only. No numerical limits or nonlinear quantum conclusion."""
from fractions import Fraction as Q
import hashlib,json
from pathlib import Path


def need(x,message):
    if not x:raise ArithmeticError(message)


A=lambda n:(7*n[0]+n[1],n[0])

def direct_poly_product(f,g):
    h={}
    for (k,l),x in f.items():
        for (p,s),y in g.items():
            n=k+p,l+s
            h[n]=h.get(n,0)+x*y
    return h


def finite_window(r,M):
    L={};n=(1,0)
    for j in range(M):
        L[n]=L[-n[0],-n[1]]=r**j/2
        n=A(n)
    B=direct_poly_product(direct_poly_product(L,L),L)
    need((0,0) not in B,'centered odd observable')
    # gamma(k) direct Haar Fourier integral, including two omitted-lag tests.
    sz=len(B);v=B.copy();direct=[]
    for j in range(M+2):
        direct.append(sum((x*B.get((-a,-b),0) for (a,b),x in v.items()),Q(0)))
        v={A(n):x for n,x in v.items()}
    def mom(K):
        T=lambda d:sum((r**(j*d) for j in range(K)),Q(0))
        v2=T(2)/2;k4=-3*T(4)/8;k6=5*T(6)/4
        return v2,3*v2*v2+k4,15*v2**3+15*v2*k4+k6
    theory=[]
    for j in range(M):
        a,b=r**j,r**(M-j)
        mH=mom(j)[0];m2,m4,m6=mom(M-j)
        theory.append(a**3*m6+3*a*mH*(1+a*a*b*b)*m4+9*a*b*b*mH*mH*m2)
    need(direct==theory+[Q(0),Q(0)],'direct native nonzero & zero-lag correlations')
    total=direct[0]+2*sum(direct[1:])
    return dict(M=M,rho=str(r),cubed_fourier_labels=sz,
                checked_lags=len(direct),variance_exact=str(total))


def nfun(r):
    return 95*r**6+54*r**5+94*r**4+72*r**3+58*r**2+18*r+5

def forms(r):
    m2=1/(2*(1-r**2));m4=3*m2**2-3/(8*(1-r**4))
    m6=15*m2**3-45*m2/(8*(1-r**4))+5/(4*(1-r**6))
    v=3*m2*m4*(1+r)/(1-r)+(m6-3*m2*m4)*(1+r**3)/(1-r**3)
    v2=nfun(r)/(16*(1-r)**4*(1+r)**2*(1+r*r)*(1+r+r*r)**2)
    return v,v2


def main():
    rows=[finite_window(r,M) for r in (Q(1,3),Q(1,2),Q(3,4)) for M in (3,5,8)]
    # 41 distinct rational points certify the polynomial identity after clearing
    # denominators: a common denominator for the unsimplified form divides
    # (1-r²)^3(1-r⁴)(1-r⁶)(1-r)(1-r³), degree 20; reduced candidate
    # denominator degree 12. The two cross products have degree <40.
    for j in range(1,42):
        r=Q(j,43);a,b=forms(r);need(a==b,'cubic exact rational function')
    need(Q(nfun(1),16*4*2*9)==Q(11,32),'fourth-order real pole')
    # Pair arithmetic mod i²+1, compute the value after removal of 1+r².
    def mult(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    x=(0,0)
    for a in (95,54,94,72,58,18,5):
        h=mult(x,(0,1));x=h[0]+a,h[1]
    d=(16,0)
    for z in [(1,-1)]*4+[(1,1)]*2+[(0,1)]*2:
        d=mult(d,z)
    need(mult((0,Q(27,64)),d)==x and d!=(0,0),'actual pole at i')
    print(json.dumps(dict(status='PASS',native_toral_matrix=[[7,1],[1,0]],
              native_seed=[1,0],total_degree=6,number_of_rational_interpolation_points=41,
              leading_real_pole='11/32',after_cancelling_at_i='27i/64',
              actual_finite_fourier_window_receipts=rows,
              exclusions='The general theorem is analytic/combinatorial, and no quantum statistic is proved by this replay.',
              self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))
if __name__=='__main__':main()
