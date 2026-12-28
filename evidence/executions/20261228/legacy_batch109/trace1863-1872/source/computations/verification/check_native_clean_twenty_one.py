#!/usr/bin/env python3
"""Finite exact guards for the p21 type-separated contraction; no native spectral simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
D=12*10**17; tau=F(1,10**80); a=F(399,100); p=21
assert 176*F(11,4)**36 < D
assert 9*D*tau < F(1,2)
assert 24*20 <= 500 and 4*121 <=500
assert 24/F(56,10)<5 and 4*F(1032,1000)<5
assert 64*F(1032,1000)/F(56,10)<12 and 500*D*tau<F(1,100)
B1=500*D*tau*36**p*F(11,4)**4*(F(3*(p+1),8)/a)**(p+1)
B2=5*D*tau*12**p*(F(3*(2*p+1),8)/a)**(2*p+1)
n=sum(F(1,2**(j*p)) for j in (2,3,4))+F(1,2**(2*p))/(1-F(1,2**p))
assert B1<F(145,10**20) and B2<F(3324,10**16) and n<F(4548,10**16)
assert F(101,100)*n+B1+B2 < F(1,10**12)
print('PASS exact 12 rational cap/charge inequalities; contraction upper',float(F(101,100)*n+B1+B2))
# Surd pairs represent A+B sqrt(2), exactly. Coordinates below are scaled by four.
def sgn(ab):
    a,b=ab
    if a==0: return (b>0)-(b<0)
    if b==0: return (a>0)-(a<0)
    if (a>0)==(b>0): return (a>0)-(a<0)
    d=a*a-2*b*b
    assert d!=0
    return ((d>0)-(d<0)) * ((a>0)-(a<0))
def mulc(a,k): return (k*a[0],k*a[1])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return add(a,mulc(b,-1))
def mul(a,b): return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def le(a,b): return sgn(sub(a,b))<=0
def lt(a,b): return sgn(sub(a,b))<0
def absv(a): return a if sgn(a)>=0 else mulc(a,-1)
def maxs(a,b): return b if le(a,b) else a
def state(l):
    x,y=l; u=absv((2*x,y)); s=absv((2*x,-y)); r=maxs(u,s)
    stable=le(u,s); k=0
    assert le((1,0),r) and lt((4,0),mulc(r,3))
    while le((2**(k+1),0),r): k+=1
    return stable,r,k
counts={'near':0,'SS':0,'UU':0,'SU':0,'US':0}
for l1 in range(-18,19):
 for l2 in range(-18,19):
    if (l1,l2)==(0,0): continue
    stable,r,k=state((l1,l2))
    for u1 in range(-6,7):
     for u2 in range(-6,7):
      lnew=(3*l1+2*l2+u1,4*l1+3*l2+u2)
      if lnew==(0,0): continue
      stable2,r2,k2=state(lnew); x=maxs((4*abs(u1),0),(0,2*abs(u2)))
      typ=('S' if stable else 'U')+('S' if stable2 else 'U')
      if le(mulc(x,20),r):
       counts['near']+=1
       assert (typ=='SS' and -4<=k2-k<=-2) or (typ=='UU' and 2<=k2-k<=4) or (typ=='SU' and abs(k2-k)<=4)
       continue
      counts[typ]+=1
      assert lt(r,mulc(x,20)) and lt(r2,mulc(x,121))
      exponent=(k2+1 if stable2 else -k2-1)-(k+1 if stable else -k-1)
      ratio_num=2**max(exponent,0); ratio_den=2**max(-exponent,0)
      if typ=='US':
       assert lt(mulc(r,56),mulc(x,10)) and lt(mulc(r2,1000),mulc(x,1032))
       assert le(mulc(mul(r,r2),64),mulc(mul(x,x),12))
       assert le((16*ratio_num,0),mulc(mul(x,x),12*ratio_den))
      else:
       assert le((4*ratio_num,0),mulc(add((4,0),x),36*ratio_den))
print('PASS exact Q(sqrt2) dyadic classifications and every type ratio',counts)
assert counts['near'] and all(counts[t] for t in ('SS','UU','SU','US'))
