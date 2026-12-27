#!/usr/bin/env python3
"""Exact rational Pell norm check on assigned cyclic characters, not a
formal/numerical proof of actual holonomy or higher-copy spectral gap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from random import Random

def need(ok,msg):
    if not ok: raise ArithmeticError(msg)

def matmul(a,b):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def mv(a,b):return tuple(sum(x*y for x,y in zip(row,b)) for row in a)
def matminus(a,b):return tuple(tuple(x-y for x,y in zip(u,v))for u,v in zip(a,b))
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def inv(a):
    x,y=a[0];z,w=a[1];t=det(a);return ((F(w,t),F(-y,t)),(F(-z,t),F(x,t)))
def center(v):return tuple(x-((x+F(1,2))//1) for x in v)
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def form(v):return v[0]**2-2*v[1]**2
def sup(v):return max(map(abs,v))
def isint(v):return all(x.denominator==1 for x in v)
L=((3,-4),(-2,3));I=((1,0),(0,1));Linv=((3,4),(2,3))

def main():
    rng=Random(471131);P=[I];C={};pts={};counts={'form':0,'center':0,'same':0,'distinct':0,'informative':0,'predecessor':0,'norm_drift':0}
    for p in range(1,65):
        P.append(matmul(L,P[-1]));C[p]=matminus(P[-1],I)
        detp=det(C[p]);need(detp<0,'hyperbolic determinant')
        B=inv(C[p]);out=[]
        for _ in range(15):
            v=center(mv(B,(rng.randint(-10**8,10**8),rng.randint(-10**8,10**8))));out.append(v)
            need(center(mv(P[p],v))==v and isint(mv(C[p],v)),'exact centered periodic lift');counts['center']+=1
            need(form(mv(C[p],v))==detp*form(v),'det multiplier rational');counts['form']+=1
            orbit=[v]
            for j in range(1,p):orbit.append(center(mv(L,orbit[-1])))
            need(center(mv(L,orbit[-1]))==v,'true cycle closure');counts['center']+=1
            if v!=(0,0):need(max(map(sup,orbit))>F(1,20),'nonzero periodic informative date');counts['informative']+=1
            for j in range(p):
                need(center(mv(Linv,orbit[j]))==orbit[(j-1)%p],'predecessor stays assigned cycle');counts['predecessor']+=1
                d=center(minus(orbit[j],v));
                if d==(0,0):continue
                n=mv(C[p],d);need(isint(n) and n!=(0,0) and abs(form(n))>=1,'same-cycle integer nonzero Pell')
                need(form(n)==detp*form(d),'same-cycle multiplier')
                need(3*abs(detp)*sup(d)**2>=1,'same-cycle sup separation squared');counts['same']+=3
        pts[p]=out
    for p in range(1,65):
        for q in range(1,65):
            B=matmul(C[p],C[q]);de=det(B)
            need(de==det(C[p])*det(C[q]),'product determinant')
            for _ in range(5):
                v=center(minus(center(mv(Linv,rng.choice(pts[p]))),rng.choice(pts[q])))
                if v==(0,0):continue
                n=mv(B,v);need(isint(n) and n!=(0,0),'different-cycle integer product')
                need(form(n)==de*form(v) and abs(form(n))>=1,'different-cycle anisotropic norm')
                need(3*abs(de)*sup(v)**2>=1,'different-cycle sup spacing squared');counts['distinct']+=3
    for p in range(1,100):
        for _ in range(20):
            # Arbitrary cyclic nonnegative norm sequences; maximum neighbor
            # difference controls propagation from a minimizer.
            a=[F(rng.randint(0,100),37)for j in range(p)];d=max(abs(a[(j+1)%p]-a[j])for j in range(p));mi=min(a);need(max(a)<=mi+p*d,'norm drift');counts['norm_drift']+=1
    print('PASS',counts,'total',sum(counts.values()))
if __name__=='__main__':main()
