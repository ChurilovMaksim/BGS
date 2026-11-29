from fractions import Fraction as Q
from math import factorial, comb, gcd

def check(ok, label):
    if not ok: raise ArithmeticError(label)

pi = Q(31415926536, 10**10)
def at(x, k):
    t=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(k))
    u=t+(-1)**k*x**(2*k+1)/(2*k+1)
    return min(t,u),max(t,u)
p,q=at(Q(1,5),12),at(Q(1,239),6)
check(pi-Q(2,10**11) < 16*p[0]-4*q[1] < 16*p[1]-4*q[0] < pi, "Machin enclosure")
coef=[Q((-1)**j,factorial(2*j+1))*pi**(2*j) for j in range(7)]
def triangle(i,j):
    return Q(factorial(i)*factorial(j),factorial(i+j+3))
A2,A3=Q(1,2),Q(1,6)
for i,x in enumerate(coef):
    for j,y in enumerate(coef):
        n=2*(i+j)
        A2-=x*y/Q((n+1)*(n+2))
        A3-=x*y*(2*triangle(n,0)+Q(1,(n+2)*(n+3)))
        for k,z in enumerate(coef):
            for u in range(2*k+1):
                A3+=2*x*y*z*comb(2*k,u)*triangle(2*i+u,2*j+2*k-u)
eps=Q(9,10**6)
check(Q(22,7)**14/factorial(15)+3*Q(2,10**11)+Q(1668,10**9)<eps, "kernel uniform error")
e2=(2+eps)*eps/2
e3=(3*(2+eps)+6*(1+eps)**2)*eps/6
check(Q(17018,100000)<A2-A3-e2-e3<A2+e2<Q(17211,100000), "reference Bonferroni bounds")
delta=Q(1265,10**6)
short=Q(1898,10**6)
check(16<delta**2*10**7 and 36<short**2*10**7, "transport bounds")
check(Q(1,6)+delta < Q(168,1000) < Q(17018,100000)-Q(2,1000), "inert full void margin")
check(Q(1,5)-delta > Q(198,1000)>Q(17211,100000)+Q(2,1000), "CRT void margin")
check((1-short**2/2)*Q(7,22)>Q(31,100), "short return void margin")
# Vanishing labels use the order-one modulus, not an implicit nonzero orbit.
def ordmod(n):
    if n==1:return 1
    a,b,r=1,0,0
    while True:
        a,b=(3*a+4*b)%n,(2*a+3*b)%n
        r+=1
        if (a,b)==(1,0):return r
        check(r<2*n,"order loop")
def multisupport(n):
    for p in range(3,n+1,2):
        if n%p==0:
            while n%p==0:n//=p
            return n>1
    return False
points=0
for n in range(3,2301,2):
    r=ordmod(n)
    check(3*r<=4*n,"global order")
    if multisupport(n):check(5*r<=4*n,"two prime ratio")
    for k in range(1,10):
        ell=ordmod(n//gcd(n,k))
        check(r%ell==0 and r<=12*ell,"global Weyl orbit")
        points+=1
check(ordmod(9)==12, "sharp orbit-loss factor")
print(f"{points} period checks; exact independent kernel and void margins passed")
