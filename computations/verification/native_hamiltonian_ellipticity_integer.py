"""Fixed-point integer replay for native Hamiltonian triple-zero exclusion.

The proof bounds the integer trial residuals and analytic contraction errors;
this script checks the finite diagnostics with explicit exceptions under -OO.
"""
from fractions import Fraction
D=10**40
P=31415926535897932384626433832795028841971
def div(n,d):
    if d<=0:raise ArithmeticError('positive denominator needed')
    return n//d if n>=0 else -((-n)//d)
def atan_interval(n):
    s=sum((Fraction((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(40)),Fraction())
    return s,s+Fraction(1,81*n**81)
alo,ahi=atan_interval(5);blo,bhi=atan_interval(239)
lo,hi=16*alo-4*bhi,16*ahi-4*blo
if not Fraction(P,D)<lo<hi<Fraction(P+1,D):raise ArithmeticError('pi enclosure')
def trig(x,odd):
    x=x%(2*P)
    if x>P:x-=2*P
    if x < -P:x+=2*P
    a=x if odd else D;s=a;xx=x*x
    for j in range(1,41):
        a=div(-a*xx,D*D*(2*j+(1 if odd else 0))*(2*j+(0 if odd else -1)))
        s+=a
    return s
def cs(t):return trig(t,False)
def sn(t):return trig(t,True)
def g(u,p):
    v=40*cs(u)-20*cs(6*u)+360*cs(7*u)-20*cs(8*u)+4*sn(u)+2*sn(2*u)+sn(5*u)+2*sn(6*u)-2*sn(8*u)-sn(9*u)
    a=div((D+cs(7*u))*(D-cs(u)),100*D)
    return div(v,400)+div(a*(-3*cs(p)+4*sn(p)),5*D)
n=0;minimum=2*D;maxres=0;maxdist=0
for i in range(14):
    for j in range(14):
        for h in range(4):
            u0=div((2*i+1)*P,14);v0=div((2*j+1)*P,14);u,v=u0,v0
            si=1 if i%2==0 else -1;sj=1 if j%2==0 else -1
            for _ in range(24):
                x=g(u,div(v-3*u,4)+div(h*P,2))
                y=g(v,div(3*v-u,4)+div(3*h*P,2))
                u+=div(si*x*10,63);v+=div(sj*y*10,63)
            maxres=max(maxres,abs(g(u,div(v-3*u,4)+div(h*P,2))),abs(g(v,div(3*v-u,4)+div(3*h*P,2))))
            maxdist=max(maxdist,abs(u-u0),abs(v-v0))
            minimum=min(minimum,abs(g(6*v-u,div(17*v-3*u,4)+div(9*h*P,2))))
            n+=1
if n!=784 or minimum<=29175*10**33 or maxres>=42*10**16 or maxdist>=19*10**37:
    raise ArithmeticError('exact certificate failed')
print(n,minimum,maxres,maxdist)
