from math import isqrt
from fractions import Fraction as Q
N=41**28; T=5*N//41; h=8*T
sqrtN=isqrt(N)
if sqrtN**2!=N: raise ValueError('dimension')
def wsum(f,d):
 values=[f(j) for j in range(d+2)]
 q=Q(4,5); out=Q(0)
 for k in range(d+1):
  out+=values[0]*q**k/(1-q)**(k+1)
  values=[b-a for a,b in zip(values,values[1:])]
 if values!=[0]: raise ValueError('degree')
 return out
def caps(j):
 k=j+2
 return 7*10**9+6*10**9*(j+1), 33*10**6*k+40*k*k, Q(k*k,10**24)
def work(j):
 A,R,L=caps(j)
 # K^2 <= 3N*l^4+3(2*A*R)^2+3R^4, l^2<=L sqrt(g).
 return 88*sqrtN*A+20*225*A*A+4*(3*N*225*L*L+3*(2*A*R)**2+3*R**4)
Rad=wsum(work,8)
A,R,L=caps(0)
BP2=18*(4*A*20*sqrtN+6*A*A*450+4*A**3*6+8*(N*225*L*L+R**4))
# Riemann sum A_peak <= h*2.21, total derivative var <33.6 with e^2<7.4.
taylor=sum(Q(2)**k/__import__('math').factorial(k) for k in range(12))
e2=taylor+Q(2)**12/__import__('math').factorial(12)/(1-Q(2,13))
if not (e2<Q(37,5) and h>10000 and Q(221,100)*Q(168,5)<Q(87,10)**2 and
        Q(87,10)+Q(51,100)*8*Q(221,100)/Q(157,50)<12):
 raise ValueError('kernel')
BH=Q(638,10**6)*N
phase=Q(h,N)*(16*BH/N+4*12*(8*Rad/N+8*BP2/N))
final=Q(-1197,10000)+phase
if not (Rad/N<Q(208,10**6) and BP2/N<Q(6,10**10) and final<Q(-7,100)):
 raise ValueError(tuple(map(float,(Rad/N,BP2/N,phase,final))))
print('conditional chronological exact guard',*[float(z) for z in (Rad/N,BP2/N,phase,final)])
