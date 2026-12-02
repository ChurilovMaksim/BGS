"""Exact raw-Weyl signed labels, centered velocity weights, and void margins."""
from fractions import Fraction as Q
from itertools import product

def ck(p):
    if not p:
        raise ArithmeticError("u207 velocity proof gate failed")

s=207;N,v=1,0
for _ in range(s): N,v=N+2*v,N+v
ck(N==8580979595478143954656616202175343242743343779428011232600606964941898988567007)
R={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
coef={}
for l,k in product(range(-1,2),range(-9,10)):
    r,i=(2000*(abs(k)==7)+100*R.get(k,0)-400*(k==0),
          -5*(R.get(k-1,0)-R.get(k+1,0))) if l==0 else (-3*R.get(k,0),-4*l*R.get(k,0))
    if (r,i)!=(0,0):
        coef[l,k]=(r,i)
ck(len(coef)==32 and (0,0) not in coef)
pairs=[]
S=[];a,b=1,0
for j in range(s):
    S.append((a,b)); a,b=3*a+4*b,2*a+3*b
ck((a%N,b%N)==(1,0))
for j,(a,b) in enumerate(S):
    r=i=hits=0
    for (x,y),(u,v) in coef.items():
        p=((a*x+2*b*y)%N,(b*x+a*y)%N)
        for (z,w),(a0,b0) in coef.items():
            if p==((-z)%N,(-w)%N):
                hits+=1
                r+=u*a0-v*b0;i+=u*b0+v*a0
    ck(i==0)
    pairs.append(Q(r,4000**2))
ck(pairs[0]==Q(66033,160000) and pairs[1]==pairs[-1]==-Q(7,2000000))
ck(all(x==0 for x in pairs[2:-1]))

# Sum of coefficient moduli: use an upper rational contribution with exact squares.
from math import isqrt
L1=Q(sum(isqrt((r*r+i*i)*10**12)+1 for r,i in coef.values()),4000*10**6)
pi_lo=Q(3141592653589793,10**15);pi_hi=Q(3141592653589794,10**15)
# Prove the pi bracket by Machin's identity with alternating series.
def at_bounds(x,n):
    y=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    z=y+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(y,z),max(y,z)
a,b=at_bounds(Q(1,5),18);c,d=at_bounds(Q(1,239),8)
ck(pi_lo<16*a-4*d<16*b-4*c<pi_hi)
rt2=Q(14142135623731,10**13);ck(rt2*rt2>2)
lam=3+2*rt2
ck(all(x*x+y*y<=82 for x,y in coef))
ck(2*pi_hi*rt2*82*L1**2<1100)

weights={j:(Q(1) if abs(j)<=98 else Q(1,2))/198 for j in range(-99,100)}
ck(sum(weights.values())==1)
C2=sum(x*y*pairs[(i-j)%s] for i,x in weights.items() for j,y in weights.items())
E=sum(x*Q(1100,N)*sum(lam**k for k in (range(1,i+1) if i>=0 else range(-i)))
      for i,x in weights.items())
C=Q(456,10**4)
ck(C*C>C2)
# Tighter rounding of sqrt(C2) by upward integer approximation.
D=10**12
C=Q(isqrt((C2.numerator*D**2)//C2.denominator)+1,D);ck(C*C>C2)
nu=Q(N,10**80)
R_unit=s*nu/(2*pi_lo)*(C+nu*E/2)+Q(s,N)
ck(12*R_unit**2 < (1-Q(414,1000))**3)
q=Q(3,4); a=pi_hi*pi_hi/6
integral=q-q*q/2-2*a*(q**3/3-q**4/4)+a*a*(q**5/5-q**6/6)
ck(Q(1,2)-integral<Q(186,1000))
print("PASS: all 207 raw-Weyl correlation lags, normalized velocity window, exact commutator and Pi budgets, void >.414 versus Sine2 <.186")
