#!/usr/bin/env python3
"""Exact scalar / finite matrix checks; no spectrum at growing N is approximated.
A toy cone derivative recurrence and a finite permutation compression are labelled
as such, not replacements for the literal fixed-time semiclassical input.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import combinations
tau = F(1,10**80)
eps = 14000*tau
rt2lo, rt2hi = F(7,5), F(3,2)
assert rt2lo**2 < 2 < rt2hi**2
lamlo, lamhi = 3+2*rt2lo, 3+2*rt2hi
alphaLo, betaHi = lamlo*(1-eps),lamhi*(1+eps)
assert alphaLo>5 and betaHi<7 and alphaLo**2-betaHi>18
assert 3/lamhi >= F(4,9) and 4/(rt2hi*lamhi) >= F(4,9)
assert (1-eps)/(1+eps) * F(4,9)>F(1,3)
piHi=F(22,7)
assert 2*(2*piHi)*rt2hi*9**2 < 2000
assert 2*(2*piHi)**2*rt2hi*9**3 < 10**5
assert 4000*tau < F(1,2) and 10**5*2*lamhi**2<10**7
assert F(9*10**7,18)==5*10**6
print("literal cone, symbol and distortion rational guards passed; D=5000000")

# Only finite sanity: scaled adversarial positive Jacobians and signed
# second-derivative forcing (norm <= scale). Use rigorous rational
# upper/lower brackets for the sqrt(2)-weighted norm in each check.
scale,pert=F(1,10000),F(1,1000)
count=0
for seed in range(16):
    v=[F(0),F(1)]; w=[F(0),F(0)]
    for j in range(40):
        A=[[F(t)*(1+(1 if (seed>>(i%4))%2 else -1)*(-1)**j*pert)
            for i,t in enumerate(row,start=2*l)] for l,row in enumerate(((3,4),(2,3)))]
        def av(x):
            return [sum(c*v for c,v in zip(row,x)) for row in A]
        B=[scale*(-1)**(j+(seed&1))*(v[0]**2+v[1]**2)/3,
           scale*(-1)**(j//2+(seed>>1))*(v[0]*v[1])/3]
        w=[c+d for c,d in zip(av(w),B)]; v=av(v)
        vun=v[0]+rt2hi*v[1]; vlo=v[0]+rt2lo*v[1]
        whi=abs(w[0])+rt2hi*abs(w[1])
        assert all(y>0 for y in v) and 3*v[0]>=vun
        assert whi<=scale*vlo**2/18 and abs(w[0])<=scale*v[0]**2/2
        count+=1
print("toy positive-cone derivative/curvature checks",count)

# Gaussian rationals, used to eliminate numerical eigenvalue tests.
def ci(x=0,y=0): return (F(x),F(y))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def cnj(x): return (x[0],-x[1])
def sc(c,x): return (c*x[0],c*x[1])
def sq(x): return x[0]*x[0]+x[1]*x[1]
def inv(x): return sc(1/sq(x),cnj(x))
def power(x,n):
    y=ci(1)
    for _ in range(n): y=mul(y,x)
    return y
def total(xs):
    a=ci()
    for x in xs: a=add(a,x)
    return a

# Six-cycle on three equally populated position cells; P_a = compressed a-th
# permutation power, and P_2 != P_1^2. Fredholm/area preservation not needed
# for this finite check. Six rational t with known absolute values.
perm=(1,4,0,5,3,2)
def kernel(a):
    K=[[F(0) for _ in range(3)] for _ in range(3)]
    for y in range(6):
        x=y
        for _ in range(a): x=perm[x]
        K[x//2][y//2]+=F(1,2)
    return K
P=[kernel(a) for a in range(6)]
assert kernel(6)==P[0]
assert any(P[2][i][j]!=sum(P[1][i][k]*P[1][k][j] for k in range(3))
           for i in range(3) for j in range(3))
spec=((ci(3,4),F(1,10)),(ci(3,-4),F(19,100)),(ci(-3,4),F(9,50)),
      (ci(-1),F(99,100)),(ci(1),F(7,8)),(ci(0,1),F(1,3)))
nminor=0
for v,k in spec:
    t=sc(k,v); am=(5 if v[0] in (-3,3) else 1)*k
    assert sq(t)==am*am and am<1
    den=inv(sub(ci(1),power(t,6)))
    G=[[mul(den,total(sc(P[a][i][j],power(t,a)) for a in range(6)))
        for j in range(3)] for i in range(3)]
    H=[[sub(sc(F(1,2),add(G[i][j],cnj(G[j][i]))),ci(F(i==j)/(1+am)))
       for j in range(3)] for i in range(3)]
    d=[H[i][i][0] for i in range(3)]
    assert all(H[i][i][1]==0 and d[i]>=0 for i in range(3)); nminor+=3
    for i,j in combinations(range(3),2):
        assert d[i]*d[j]>=sq(H[i][j]); nminor+=1
    det=(d[0]*d[1]*d[2]-d[0]*sq(H[1][2])-d[1]*sq(H[0][2])-d[2]*sq(H[0][1])
         +2*mul(mul(H[0][1],H[1][2]),H[2][0])[0])
    assert det>=0; nminor+=1
print("exact toy compressed resolvent PSD principal minors",nminor)

# Literal small N: the bare M_3 is the Fourier matrix, its square reflection;
# K_12 has singular values 1/sqrt(3), not zero. At the positive literal pin,
# the tensor compression and ||U-M|| <= 2 N tau cost at most 18 tau.
n=3; h=pow(8,-1,n)
for x in range(n):
    for y in range(n):
        assert (-h*(3*x*x-2*x*y+3*y*y))%n == x*y%n
        hits=[sum((x*j+j*y)%n==r for j in range(n)) for r in range(n)]
        assert hits == ([3,0,0] if (x+y)%3==0 else [1,1,1])
assert (F(57,100)+18*tau)**2 < F(1,3)
print("literal N=3 unequal-gap alias control: norm(K_12) > 0.57")
