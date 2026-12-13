"""Exact 7-adic replay of the noncanceling two-saddle phase gap."""
from fractions import Fraction as Q
def req(b):
    if not b:
        raise ArithmeticError("protected active block")
def vp(x):
    req(x != 0)
    k=0
    while x%7==0:
        k+=1
        x//=7
    return k
def ratmod(z, M):
    return z.numerator*pow(z.denominator,-1,M)%M

def root2(n):
    v=3; mod=7
    for _ in range(1,n):
        v=next(v+j*mod for j in range(7) if ((v+j*mod)**2-2)%(mod*7)==0)
        mod*=7
    return v
runs=0
for h in range(1,9):
    for n in (6*h+3,6*h+4):
        M=7**n
        d=root2(n)
        for q in (1,8,6):
            a=d*q%M
            b=q*pow(2,-1,M)%M
            for z in (1,2,3,8,12,100):
                req(z%7!=0)
                D=7**h*z
                c=(D*D-2*q*q)*pow(8*d,-1,M)%M
                r0=(-a-D)*pow(2,-1,M)%M
                r1=(-a+D)*pow(2,-1,M)%M
                req(c%7==4 and r0%7 and (r0+a)%7)
                req(all((b*x*(x+a)-c*a)%M==0 for x in (r0,r1)))
                delta=(r1-r0)%M
                req(vp(delta)==h)
                # Compute quadratic Gauss relative residue and exact
                # integral expansion modulo p^n.
                total=0
                for j in range(n+5):
                    coeff=sum(Q((-1)**j, r0**(i+1)*(r0+a)**(j-i+1)) for i in range(j+1))
                    term=-b*delta**(j+3)*coeff/Q((j+2)*(j+3))
                    total=(total+ratmod(term,M))%M
                req(vp(total)==3*h)
                lead=ratmod(Q(-b*delta**3,6*r0*(r0+a)),M)
                req((total-lead)%7**(3*h+1)==0)
                runs+=1
print(f'PASS: exact 7-adic saddle phase valuation 3h in {runs} two-saddle cases')
