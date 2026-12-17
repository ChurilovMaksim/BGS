from fractions import Fraction as F
from math import comb,isqrt
from decimal import Decimal,localcontext
p=41
def guard(ok,detail):
    if not ok: raise ArithmeticError(detail)
def bound(n,k,g):
    N=p**n;H=N//p**2;q=k*p;J=q*H
    beta2=F(N*N*g,(4000**2)*10**160)
    x2=H*beta2
    low=1+3*(n-2); hi=1+4*(n-2) # 3 < ln(41) < 4
    ene=F(q,16*low)
    E=1/(1-ene) if ene<1 else F(3)**(-(-ene.numerator//ene.denominator))
    r2=4096*hi*hi*x2
    guard(0<=r2<1,'angle within explicit Cauchy disk')
    coef=F(q*q*(q*q-1),24)
    B=(F(J*(3*J-2),24)+F((3*J-4)*H*comb(q,2),6)+H*comb(q,4)
        +F(comb(H,2)*q*q*(q-1)*(q-2),6)+coef*(-H*H+H))
    simplified=F(q*q*H*((q*q+2)*H-2),24)
    guard(B==simplified,'exact signed quartic center simplification')
    defect=2*H*(isqrt(H)-1)*(F(q)**4+coef)
    Cauchy=8*q*q*x2*E*r2*r2/(1-r2)
    quadratic=F(q*q,2)*x2
    quartic=B*beta2**2
    rad=defect*beta2**2+Cauchy
    return (quadratic,quartic,rad)
total=0
for n in range(2,33,2):
    for k in range(1,17):
        for g in (40400,10100):
            q4,c4,rad=bound(n,k,g)
            guard(0<q4<F(1,2) and abs(c4)+rad < q4/30000,(n,k,g,'strongly signed disk'))
            total+=1
guard(total==512,total)
def show(f):
    with localcontext() as c:
        c.prec=22
        return str(Decimal(f.numerator)/Decimal(f.denominator))
a=bound(32,13,40400);b=bound(32,13,10100)
fac=F(40,p*p)
ctr=fac*(a[0]-a[1]+b[0]-b[1]);rad=fac*(a[2]+b[2])
guard(F(42635,10**12)<ctr-rad<ctr+rad<F(42637,10**12),'literal n=32 strict interval')
guard(rad<F(32040,10**17),'literal n=32 exact upper disk radius')
print(f'{total} exact literal certified disks with Re deficit > 0, even n<=32, k<=16')
print(f'n=32, k=13 selected normalized deficit center {show(ctr)}, complex radius {show(rad)}')
print(f'selected zero-generator baseline {show(F(80,p*p))}')
