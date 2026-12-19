"""Exact 41-adic classical return valuation and bare canonical rational limit."""
from fractions import Fraction as F

def check(ok):
    if not ok:
        raise ArithmeticError("bare canonical control")

def mul(X,Y,p):
    return tuple(sum(X[2*i+k]*Y[2*k+j] for k in (0,1))%p
                 for i in (0,1) for j in (0,1))
I=(1,0,0,1)
L=(3,-4,-2,3)

def powm(k,p):
    a=tuple(v%p for v in L);r=I
    while k:
        if k&1:
            r=mul(r,a,p)
        a=mul(a,a,p);k//=2
    return r
check(powm(5,41)==I and powm(1,41)!=I)
c=0
for n in range(2,13):
    p=41**n
    for e in range(n-1):
        for k in (1,2,11,40,42,83):
            A=tuple((a-b)%p for a,b in zip(powm(5*41**e*k,p),I))
            lev=41**(e+1)
            check(all(a%lev==0 for a in A))
            a,b,c0,d=(x//lev for x in A)
            check((a*d-b*c0)%41!=0)
            c+=1
for Q in (41,41**2,41**3):
    u=(Q-1)//20
    a=sum(16*(Q-2*abs(10*j-3*Q))**2 for j in range(5*u+1,7*u+1))
    check(15*a==8*(Q**3-52*Q+51))
V=(1-F(1,41**2))*F(8,15)*(F(41)/(1-F(1,41))-F(52,41)/(1-F(1,41**3))+F(51,41**2)/(1-F(1,41**4)))
check(V==F(157511996,7245215) and V-4==F(128531136,7245215))
print(f'exact bare return tests {c}; shell-rational plateau {V}; marked complement {V-4}')
