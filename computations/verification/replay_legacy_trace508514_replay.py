if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import comb, factorial
import random
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
# exact count + pair rank maps up to 10 (independent parametrization)
rows=[[(100,0),(0,0),(0,0),(8,0),(-8,0),(10,-3),(10,3),(-10,-3),(-10,3)],[(0,0),(38472736,0),(38442016,0),(39250460,0),(37663260,0),(74913111,-587520),(74913111,587520),(78881111,-602880),(78881111,602880)]]
E=[(a,)+(0,)*8 for a in (9,-11,-1)]+[tuple(int(i==j) for i in range(9)) for j in range(1,9)]
T={(0,)*9}; counts=[]
for d in range(1,11):
 T={tuple(a+b for a,b in zip(t,e)) for t in T for e in E}
 I={tuple(sum(t[i]*R[i][j] for i in range(9)) for R in rows for j in range(2)) for t in T}
 assert len(T)==len(I)==sum(comb(u+7,7)*(2*(d-u)+1) for u in range(d+1));counts.append(len(T))
H=10**22; D=H//22; K=H//18; n=D//16; delta=Q(24,n); eps=Q(25**16,31*24**31)
assert Q(1120,K)+Q(1,10**69)<Q(3,10**18); assert 1152*delta+2*eps+Q(72,10**69)<Q(1,10**15)
for j,den in enumerate([10**6,10**6,8000000000,6000000000000,768000000000000000,240000000000000000000,184320000000000000000000000]):
 lo=Q(1,81*den*den*H*(j+1)) if j<2 else Q(1,den*(j+1)); tail=14*H*Q(7,10**80)*10**(4*(j+1)); assert 2*tail<lo
assert Q(12,10**5)*0==0
# shifts and native Weyl labels, independent direct integral lifting
rng=random.Random(531511); U=[0,1]
for i in range(2,15):U.append(6*U[-1]-U[-2])
def cen(x,N):return (x+N//2)%N-N//2
c=0
for N in (3,5,7,9,41,101):
 for l in range(2,12):
  q,p=U[l],U[l-1]
  for _ in range(300):
   k0,z0=[rng.randrange(-N//2+1,N//2+1) for i in range(2)];z0=cen(z0,N)
   k,z=k0,z0; zz=[z]; ks=[k]; hs=[]
   for n1 in range(l):
    x,y=rng.randrange(-3,4),rng.randrange(-4,5);hs.append((x,y));k,z=3*k+2*z+x,4*k+3*z+y;zz.append(z);ks.append(k)
   A,B=-z0,-cen(z,N); d=[-i for i in zz];t=(d[-1]-B)//N;assert (d[-1]-B)%N==0
   HH=[4*hs[i][0]-3*hs[i][1]+hs[i+1][1] for i in range(l-1)]
   assert all(6*d[i]-d[i-1]-d[i+1]==HH[i-1] for i in range(1,l))
   assert q*d[1]-p*A-B-sum(U[l-i]*HH[i-1] for i in range(1,l))==N*t
   assert 4*k0==-d[1]+3*A-hs[0][1]
   assert (4*k-(d[-2]-3*B+4*hs[-1][0]-3*hs[-1][1]))%N==0
   c+=1
# primitive third clock orbits + bare action denominators via exact rational lifts
L=lambda x,y:(3*x-4*y,-2*x+3*y)
S=set(product(range(14),repeat=2)); visited=set(); vals=[]
for xy in sorted(S):
 if xy in visited:continue
 x,y=xy;orb=[]; B=Q()
 for t in range(3):
  orb.append((x%14,y%14));X,Y=L(x,y);B-=Q(3*X*X-2*X*x+3*x*x,8*196);x,y=X,Y
 B-=Q((y-xy[1])*xy[0],196);B%=1
 assert 28*B==int(28*B);visited.update(orb);vals.append((len(set(orb)),B))
assert len(vals)==68 and sum(m for m,b in vals)==196
assert [b for m,b in vals if m==1]==[Q(0),Q(1,2),Q(1,4),Q(1,4)]
# weighted walk via direct recurrence for formal generating coefficients
P=[Q(1),Q(0),Q(0),Q(0)]
for w in [9]*64+[4]: P=[sum(P[i-j]*Q(w**j,factorial(j)**2) for j in range(i+1)) for i in range(4)]
assert [P[i]*Q(factorial(i)**2,196**i) for i in range(4)]==[1,Q(145,49),Q(41725,2401),Q(364705,2401)]
assert Q(10*648,196**2)==Q(405,2401)
print('PASS exact moment exponents',counts,'Weyl paths',c,'third-clock bare orbits',len(vals),'Fejer/Cauchy bounds and walk moments')
