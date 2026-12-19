"""Exact bare affine gluing and derivative alias multiset controls."""
from itertools import product
from fractions import Fraction as F
def require(v,label):
    if not v:raise RuntimeError(label)
def S(r,x,y):
    return -(3*x*x-2*x*(y+r)+3*(y+r)**2)/8
def d(a,b,c,e,X,Y,x,y,u,v):
    return ((X-Y)+(x-y)-6*(u-v)+b-3*a-e+3*c)/4
for r,x,y in product(range(-4,8),(F(-5,17),F(2,7)),(F(3,8),F(-1,15))):
    require(S(r+4,x,y)-S(r,x,y)==x-3*y-3*r-6,'r deck')
    require(S(r,x+1,y)-S(r-3,x,y)==-2*r-2*y+3,'x deck')
    require(S(r,x,y+1)==S(r+1,x,y),'y deck')
def aliases(coords):
    return sorted(d(*r,*coords)%1 for r in product(range(4),repeat=4))
coords=[F(j,11) for j in (-3,-2,-1,1,2,3)]
ref=aliases(coords)
for j in range(6):
    for t in range(-2,3):
        q=coords.copy();q[j]+=t
        require(aliases(q)==ref,'deck shift permutes alias set')
for r in product(range(4),repeat=4):
    q=coords.copy();q[2]+=F(1,17)
    require(d(*r,*q)-d(*r,*coords)==F(1,68),'earliest mixed derivative')
print('48 affine gluing instances, 30 alias multiset shifts, 256 free-coordinate derivative checks')
