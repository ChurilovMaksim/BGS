"""Finite exact canonical carry and unstable-cone constants, not asymptotics."""
from fractions import Fraction as F
from itertools import product

def need(ok):
    if not ok:
        raise ArithmeticError("critical packet control")

def mat(k,v):
    a,b,c,d=k
    return (a*v[0]+b*v[1],c*v[0]+d*v[1])

L=(3,-4,-2,3)
I=(3,4,2,3)
for t in (F(-72,100),F(-70,100),F(-5,7)):
    a,b=mat(L,(1,t))
    need(a-F(1,100)>F(57,10))
    for k,j in product((-1,1),repeat=2):
        slope=(b+F(k,100))/(a+F(j,100))
        need(F(-72,100)<slope<F(-70,100))
need(F(302,100)/(F(57,10)-1)+F(218,100)/F(57,10)**2<F(72,100))
n=15;pad=5
basis=[(0,1)]
for _ in range(n-1):
    basis.append(mat(I,basis[-1]))
cnt=0
for core in product(range(-10,11,2),repeat=n-2*pad):
    v=[0]*pad+list(core)+[0]*pad
    orig=v[:]
    w=[0]*n
    while max(map(abs,v))>3:
        j=max(range(n),key=lambda j:abs(v[j]))
        s=-1 if v[j]>0 else 1
        w[j]+=s
        v[j]+=6*s
        if j: v[j-1]-=s
        if j<n-1: v[j+1]-=s
    need(max(map(abs,w))<=3 and w[0]==w[-1]==0)
    need(all(sum((v[t]-orig[t])*basis[t][k] for t in range(n))==0 for k in (0,1)))
    cnt+=1
print(f'exact integer carry/winding controls: {cnt}; cone and dominance inequalities passed')
