#!/usr/bin/env python3
"""Independent exact rational FM-001 coefficient, period-three and margin replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import defaultdict
from math import factorial
from functools import lru_cache
Z=(Q(0),Q(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,b):return a[0]*b,a[1]*b
def poly_add(*terms):
    z=defaultdict(lambda:Z)
    for p in terms:
        for k,v in p.items(): z[k]=add(z[k],v)
    return {k:v for k,v in z.items() if v!=Z}
def poly_mul(a,b):
    z=defaultdict(lambda:Z)
    for (i,j),x in a.items():
        for (k,l),y in b.items(): z[i+k,j+l]=add(z[i+k,j+l],mul(x,y))
    return {k:v for k,v in z.items() if v!=Z}
def smul(a,k): return {v:scale(c,k) for v,c in a.items()}
one={(0,0):(Q(1),Q(0))}
def cos(k,l):return {(k,l):(Q(1,2),Q(0)),(-k,-l):(Q(1,2),Q(0))}
def sin(k,l):return {(k,l):(Q(0),Q(-1,2)),(-k,-l):(Q(0),Q(1,2))}
r=poly_mul(poly_add(one,smul(cos(7,0),-1)),poly_add(one,cos(1,0)))
diagonal=poly_add(cos(7,0),smul(r,Q(1,10)),smul(poly_mul(r,sin(1,0)),Q(1,100)),smul(one,Q(-1,10)))
phase=poly_add(smul(cos(0,1),Q(-3,5)),smul(sin(0,1),Q(4,5)))
raw=poly_add(diagonal,smul(poly_mul(r,phase),Q(1,100)))
g={v:scale(c,(-1)**(v[0]*v[1]%2)) for v,c in raw.items()}
assert len(g)==32 and (0,0) not in g

def arctan_inv(n):
    x=sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(60))
    return x,x+Q(1,121*n**121)
p,q=arctan_inv(5),arctan_inv(239)
pi=(16*p[0]-4*q[1],16*p[1]-4*q[0])
assert Q(314159265358979323846,10**20)<pi[0]<pi[1]<Q(314159265358979323847,10**20)
pim=(pi[0]+pi[1])/2
perr=(pi[1]-pi[0])/2
def trig(z,sine=False):
    z=Q(z)-((Q(z)+Q(1,2))//1)
    return trig_centered(z,sine)
@lru_cache(None)
def trig_centered(z,sine):
    a=2*pim*z
    e=2*abs(z)*perr
    if sine:
        mid=sum((-1)**j*a**(2*j+1)/factorial(2*j+1) for j in range(21))
        e+=Q(4**42,factorial(42))
    else:
        mid=sum((-1)**j*a**(2*j)/factorial(2*j) for j in range(21))
        e+=Q(4**41,factorial(41))
    return mid-e,mid+e
def iadd(a,b):return a[0]+b[0],a[1]+b[1]
def imul(a,c):return min(c*a[0],c*a[1]),max(c*a[0],c*a[1])
def coeff(orbit):
    result=(Q(0),Q(0))
    for a,b in orbit:
        for (k,l),(re,im) in g.items():
            z=Q(k*a+l*b,7)
            result=iadd(result,imul(iadd(imul(trig(z),re),imul(trig(z,True),-im)),4*(140*k*k-70*l*l)))
    return result
def main():
    assert len(g)==32 and sum((abs(re)+abs(im))*(k*k+l*l) for (k,l),(re,im) in g.items())==Q(51451,1000)
    assert all(0<k*k+l*l<100 for k,l in g)
    for a,b,z in [(0,0,-19606),(0,1,-19594),(1,0,24306),(1,1,24894)]:
        grad=[sum((-1)**((k*a+l*b)%2)*im*v for (k,l),(re,im) in g.items() for v in [k if j==0 else l]) for j in range(2)]
        hess=[[sum(-4*(-1)**((k*a+l*b)%2)*re*(k if j==0 else l)*(k if h==0 else l) for (k,l),(re,im) in g.items()) for h in range(2)] for j in range(2)]
        assert grad==[0,0] and hess==[[Q(z,125),0],[0,0]]
    O=[(1,2),(4,1),(2,4)]
    assert [((3*a+4*b)%7,(2*a+3*b)%7) for a,b in O]==O[1:]+O[:1]
    base=coeff(O)
    enclosures=[]
    for sa,sb in [(-1,-1),(1,-1),(-1,1)]:
        z=iadd(base,imul(coeff([(sa*a,sb*b) for a,b in O]),-1))
        assert z[0]>500 or z[1]<-500
        enclosures.append(tuple(str(v.numerator*10**9//v.denominator+(1 if i else 0)) for i,v in enumerate(z)))
    t=Q(1,10**12); L=3000; e0=1800000000
    assert 4*7**3*(3*e0+3*(L+e0*t)**2+(L+e0*t)**3*t)<8*10**12
    # exp(L t) <= 1/(1-Lt) for 0<=Lt<1.
    assert 8400*200000+Q(200000*400+L*L,2)/(1-L*t)<e0
    print("FM001 exact independent Fourier weight, four Hessians, period-three signs and remainder bounds: PASS")
    print("Scaled outward interval endpoints:",enclosures)
if __name__=="__main__":
    main()
