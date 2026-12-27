if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
from itertools import product
# exact square density recurrence, all residues up to 7^6
prev=[]
for r in range(7):
 m=7**r; p=F(len({x*x%m for x in range(m)}),m)
 if r>=2:assert p==F(3,7)+prev[r-2]/49
 prev.append(p)
 assert p>=F(7,16)
print('square densities',prev)
# exact matrix detector constraints and support character separation
def mul(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
S=((3,4),(2,3)); inv=((3,-4),(-2,3));w=(156,187);d=mul(S,(100,116))
assert d==(764,548)
assert mul(inv,w)==tuple(95*w[i]-151*(100,116)[i] for i in range(2))
ks=[(0,0)]+[(i,0) for j in (1,2,5,6,7,8,9) for i in (-j,j)]+[(i,j) for i in (0,1,-1,6,-6,7,-7,8,-8) for j in (-1,1)]
assert len({(156*i-187*j)%151 for i,j in ks})==33
print('detector residues',len(ks))
# exact finite coercivity independent Fraction rather than recurrence
def b(i,x,y):
 if not(x or y):return F(0)
 return F((y*y-x*x-2*x*y,y*y-x*x+2*x*y,x*x-y*y)[i],2*(x*x+y*y))
mx=None;arg=[];n=0
for x,y in product(range(-99,100),repeat=2):
 if not 0<x*x+y*y<10000:continue
 h=sum((a*y-c*x)*(b(i,x+a,y+c)-b(i,x,y)) for i,(a,c) in enumerate(((1,0),(0,1),(1,1))))
 assert h<=F(-2,5)
 if mx is None or h>mx:mx=h;arg=[(x,y)]
 elif h==mx:arg.append((x,y))
 n+=1
print('coercivity',n,mx,arg)
# folded norm HS via rational binomial series
q=F(3,13); a=F(39,392);b0=F(9,392);x=F(1);s=x
for k in range(1,20):
 x*=F(3-2*k,2*k)**2*q*q;s+=x
upper=s+x*q*q/(1-q*q)
assert 2*(a+b0)-2*a*upper>F('0.20799')**2
print('HS strict rational lower verified')
assert w[0]**2-2*w[1]**2==-2*151**2
assert ((w[0]+3*w[1])*pow(151*3,-1,7))%7 in (1,2,4)
print('detector split norm and tame color pass')
