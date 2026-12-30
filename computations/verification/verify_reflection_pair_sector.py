#!/usr/bin/env python3
"""Independent exact finite-field alternants, rational ratio, and numerical continuum edge controls.
No numerical test proves asymptotics, the cited interlacing theorem, or native stationarity."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import random,itertools,math
from collections import defaultdict
P=1000003
def det(M):
    a=[list(r) for r in M]; n=len(a); d=1
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]%P),None)
        if k is None:return 0
        if k!=i:a[k],a[i]=a[i],a[k];d=-d
        v=a[i][i]%P;d=d*v%P;iv=pow(v,-1,P)
        for k in range(i+1,n):
            c=a[k][i]*iv%P
            for j in range(i+1,n):a[k][j]=(a[k][j]-c*a[i][j])%P
    return d%P
def alt(S,z):return det([[pow(x,s,P) for x in z] for s in S])
def sign(row):
    return (-1)**sum(a>b for i,a in enumerate(row) for b in row[i+1:])
def w(t):return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def qmod(x):return x.numerator*pow(x.denominator,-1,P)%P
rng=random.Random(652139)
field_checks=ratio_checks=assignment_checks=dimensions=0
for N in (3,5,7,9,11,15,21):
    h=N//2; sea=list(range(-h,h+1))
    clocks=[m for m in range(N+1,2*N+1) if w(Q(m,N))]
    for m in range(N+1,2*N+1):
        for a,b in itertools.combinations(sea,2):
            u,v=a+m,b-m
            assert u>h and v<-h
            row1=[u if z==a else v if z==b else z for z in sea]
            row2=[v if z==a else u if z==b else z for z in sea]
            assert sign(row1)==-sign(row2) and sorted(row1)==sorted(row2)
            assignment_checks+=1
    coeff=defaultdict(Q)
    for a,b in itertools.combinations(sea,2):
        for u in range(h+1,3*N):
            v=a+b-u
            if v>=-h:continue
            d=w(Q(u-a,N))-w(Q(u-b,N))
            if not d:continue
            row=[u if z==a else v if z==b else z for z in sea]
            S=tuple(sorted(row))
            assert S not in coeff
            coeff[S]=sign(row)*d
            for c in (Q(1,10),Q(1),Q(5)):
                r2=(c*c*N*N+a*a)*(c*c*N*N+b*b)/((c*c*N*N+u*u)*(c*c*N*N+v*v))
                kap=(c*c+Q(1,4))/(c*c+Q(9,16))
                assert r2<=kap*kap
                ratio_checks+=1
            denom=Q(math.factorial(a+h)*math.factorial(h-a)*math.factorial(b+h)*math.factorial(h-b),b-a)
            prod=abs(u-v)
            for x in sea:
                if x not in (a,b):prod*=abs(u-x)*abs(v-x)
            dim=Q(prod,1)/denom
            assert dim.denominator==1 and dim>=1
            dimensions+=1
    # Direct determinant definition, not the row shift implementation.
    for j in range(8):
        z=rng.sample(range(1,P),N)
        base=alt(sea,z)
        lhs=sum(qmod(w(Q(m,N)))*((sum(pow(x,m,P) for x in z)*sum(pow(x,-m,P) for x in z)-N)%P) for m in clocks)*base%P
        rhs=sum(qmod(v)*alt(s,z) for s,v in coeff.items())%P
        assert lhs==rhs
        field_checks+=1
# Exact scalar coefficient check for the Laplace constant.
assert 256**2*math.factorial(4)==1572864

# Independent numerical continuum integral via composite Gauss-Legendre on
# [a,b,t] using two possible assignment windows, and sharp scaled corner directly.
import numpy as np
from numpy.polynomial.legendre import leggauss
nodes,weights=leggauss(64)
x=(nodes+1)/2; wx=weights/2
a=-.5+x[:,None,None]
b=a+(0.5-a)*x[None,:,None]
t=1.25+1.5*x[None,None,:] # union supports t and t-(b-a), max 2.75
u=a+t;v=b-t
W=lambda t:16*np.maximum(0,1-4*abs(t-1.5))**2
C=.25
A=C+.25;B=C+9/16;kap=A/B;alpha=1/A+1.5/B;beta=3/B
r2=(C+a*a)*(C+b*b)/((C+u*u)*(C+v*v))
dif=(W(t)-W(t-(b-a)))**2
wgt=wx[:,None,None]*wx[None,:,None]*wx[None,None,:]*(0.5-a)*1.5
normal=float(np.sum(wgt*dif))
assert normal>0
vals=[]
for k in (4,8,16,32):
    val=float(np.sum(wgt*dif*r2**k))
    assert 0<val<=normal*kap**(2*k)*(1+1e-10)
    vals.append(val)
assert all(a>b for a,b in zip(vals,vals[1:]))
# Laplace-scaled corner integration with explicit finite-domain bounds.
# Use Laguerre quadrature on scaled positive X,Y,S, avoiding any overflow at large k.
xg,wg=np.polynomial.laguerre.laggauss(28)
X=xg[:,None,None]/alpha;Y=xg[None,:,None]/alpha;S=xg[None,None,:]/beta
e=X+Y+S
factor=wg[:,None,None]*wg[None,:,None]*wg[None,None,:]/alpha**2/beta
constant=1572864/alpha**2/beta**5
ratios=[]
for k in (32,128,512,2048):
    aa=-.5+X/k;bb=.5-Y/k;tt=1.25+S/k
    uu=aa+tt;vv=bb-tt
    rr=(C+aa*aa)*(C+bb*bb)/((C+uu*uu)*(C+vv*vv))
    mask=(aa<bb)&(tt<=1.5)
    logterm=np.minimum(k*(np.log(rr)-2*np.log(kap))+xg[:,None,None]+xg[None,:,None]+xg[None,None,:],700)
    val=float(np.sum(np.where(mask,65536*S**4*np.exp(logterm)*factor,0)))
    ratios.append(val/constant)
assert abs(ratios[-1]-1)<.02
print(f"PASS: {field_checks} exact finite-field determinant identities, {assignment_checks} assignment sign cases, {ratio_checks} rational gap ratios, {dimensions} exact dimension quotients; 4 continuum contractions; edge ratios {ratios}.")
