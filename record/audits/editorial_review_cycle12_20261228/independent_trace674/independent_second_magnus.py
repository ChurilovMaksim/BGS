#!/usr/bin/env python3
"""Independent finite 7^4 protected second Magnus block enclosure (TRACE674).
No mpmath, NumPy or repository imports; fixed-integer outward intervals,
independent DIF Fourier factorization, explicit raw symbol. The finite
second-Magnus formula and native chart convention remain mathematical inputs.
"""
from fractions import Fraction as F
from math import factorial,isqrt
from functools import lru_cache
import json,argparse
S=10**32

def check(ok,msg):
    if not ok:raise ArithmeticError(msg)

def ceil(a,b):return -((-a)//b)
class I:
    __slots__=('l','u')
    def __init__(self,x=0,y=None,raw=False):
        if raw:self.l,self.u=x,y
        else:
            a=F(x);b=F(x if y is None else y);self.l=a.numerator*S//a.denominator;self.u=ceil(b.numerator*S,b.denominator)
        check(self.l<=self.u,'ordered interval')
    def __add__(a,b):
        if not isinstance(b,I):b=I(b)
        return I(a.l+b.l,a.u+b.u,True)
    __radd__=__add__
    def __neg__(a):return I(-a.u,-a.l,True)
    def __sub__(a,b):return a+(-b if isinstance(b,I) else I(-b))
    def __mul__(a,b):
        if not isinstance(b,I):
            q=F(b);v=[a.l*q.numerator,a.u*q.numerator]
            return I(min(v)//q.denominator,ceil(max(v),q.denominator),True)
        p=[x*y for x in (a.l,a.u) for y in (b.l,b.u)]
        return I(min(p)//S,ceil(max(p),S),True)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,I):
            q=F(b);check(q>0,'strict positive rational divisor');return a*(1/q)
        check(b.l>0,'strict positive divisor interval')
        xs=[(S*x,y) for x in (a.l,a.u) for y in (b.l,b.u)]
        return I(min(x//y for x,y in xs),max(ceil(x,y) for x,y in xs),True)
    def sqrt(a):
        check(a.l>=0,'nonnegative sqrt interval')
        l=isqrt(a.l*S);u=isqrt(a.u*S)
        return I(l,u+(u*u<a.u*S),True)
    def text(a):return [str(F(a.l,S)),str(F(a.u,S))]
    def inside(a,l,u):return F(a.l,S)>l and F(a.u,S)<u

def atan_inv(b,n):return sum(F((-1)**j,(2*j+1)*b**(2*j+1)) for j in range(n))
# Alternating exact rational bounds for Machin identity.
pi_lo=16*atan_inv(5,40)-4*atan_inv(239,21)
pi_hi=16*atan_inv(5,41)-4*atan_inv(239,20)
check(F(3)<pi_lo<pi_hi<F(4),'Machin bounds')
pi=I(pi_lo,pi_hi)

@lru_cache(None)
def sincos(r,M):
    check(0<=r<=M,'angle in [0,pi]')
    if r==0:return I(0),I(1)
    if r==M:return I(0),I(-1)
    x=pi*r/M;xx=x*x;s=I(0);c=I(0);ps=x;pc=I(1)
    for j in range(28):
        s+=ps*F((-1)**j,factorial(2*j+1));c+=pc*F((-1)**j,factorial(2*j))
        ps=ps*xx;pc=pc*xx
    rs=I(F(4**56,factorial(56))).u;rc=I(F(4**55,factorial(55))).u
    return s+I(-rs,rs,True),c+I(-rc,rc,True)

class Z:
    __slots__=('re','im')
    def __init__(self,re=0,im=0):
        self.re=re if isinstance(re,I) else I(re);self.im=im if isinstance(im,I) else I(im)
    def __add__(self,other):return Z(self.re+other.re,self.im+other.im)
    def __mul__(self,other):
        if isinstance(other,Z):return Z(self.re*other.re-self.im*other.im,self.re*other.im+self.im*other.re)
        return Z(self.re*other,self.im*other)
    def __truediv__(self,other):return Z(self.re/other,self.im/other)
    def conj(self):return Z(self.re,-self.im)
    def abs2(self):return square(self.re)+square(self.im)
    def text(self):return {'real':self.re.text(),'imag':self.im.text()}

def square(a):
    lo=0 if a.l<=0<=a.u else min(a.l*a.l,a.u*a.u)
    hi=max(a.l*a.l,a.u*a.u)
    return I(lo//S,ceil(hi,S),True)

def overlap(a,b):return a.l<=b.u and b.l<=a.u

@lru_cache(None)
def root(k,n):
    """Enclose exp(2 pi i k/n); reduce angle to [0,pi] by conjugation."""
    k%=n
    if 2*k>n:return root(n-k,n).conj()
    s,c=sincos(2*k,n)
    return Z(c,s)

fft_calls=0

def dft_dif(x):
    """DFT X_{c+f d}: y_a=w_l^{ac} sum_b x_{a+mb} w_f^{bc}; DFT_m(y)_d.
    This is decimation-in-frequency, rather than author's decimation-in-time.
    """
    global fft_calls
    l=len(x);fft_calls+=1
    if l==1:return x
    f=7 if l%7==0 else 3
    check(l%f==0,'mixed radix factorization');m=l//f;out=[None]*l
    for c in range(f):
        y=[]
        for a in range(m):
            z=Z()
            for b in range(f):z=z+x[a+m*b]*root(-b*c,f)
            y.append(z*root(-a*c,l))
        z=dft_dif(y)
        for d in range(m):out[c+f*d]=z[d]
    check(all(isinstance(z,Z) for z in out),'full output indexing')
    return out

# Independent direct DFT comparison and Parseval enclosure at small mixed radices.
small_checks=0
for n in (3,7,9,21,49):
    xs=[Z(j*j%7-3,(j*3)%5-2) for j in range(n)];ys=dft_dif(xs)
    lhs=sum((z.abs2() for z in ys),I(0));rhs=sum((z.abs2() for z in xs),I(0))*n
    check(overlap(lhs,rhs),'small DFT Parseval enclosure')
    for k,z in enumerate(ys):
        direct=Z()
        for j,x in enumerate(xs):direct=direct+x*root(-j*k,n)
        check(overlap(z.re,direct.re) and overlap(z.im,direct.im),'small direct versus DIF DFT');small_checks+=1

N,T,j=7**4,3*7**3,99
d=next(r for r in range(3,N,7) if r*r%N==2);u=(3+2*d)%N
check(pow(u,T,N)==1 and pow(u,T//3,N)!=1 and pow(u,T//7,N)!=1,'exact order')
# Independent orbit construction from the permutation; disjoint complete partition.
seen=set();orbits=[]
for a in range(N):
    if a in seen:continue
    o=[];k=a
    while k not in seen:
        o.append(k);seen.add(k);k=k*u%N
    check(k==a,'permutation cycle closes at its own start');orbits.append(o)
check(len(seen)==N and sum(map(len,orbits))==N,'all orbit sites')
units=[o for o in orbits if len(o)==T]
check(len(units)==2 and units[0][0]==1,'two primitive unit orbits')
# Exact logarithmic label check, independent modular arithmetic.
w=(pow(u,3,N)-1)//7;logcoef=0
for r in range(1,11):
    t=0;k=r
    while k%7==0:t+=1;k//=7
    if r-1-t<3:logcoef+=(-1)**(r-1)*7**(r-1-t)*pow(w,r,T//3)*pow(k,-1,T//3)
check(logcoef%7!=0 and 25*logcoef%(T//3)==j,'protected character label')

def raw_coeff(a,b):
    r=lambda k:{0:4,1:2,6:-1,7:-2,8:-1}.get(abs(k),0)
    if a==0:return 2000*(abs(b)==7)+100*r(b)-400*(b==0),5*(r(b+1)-r(b-1))
    return -3*r(b),-4*a*r(b)
G={(a,b):raw_coeff(a,b) for a in (-1,0,1) for b in range(-9,10) if raw_coeff(a,b)!=(0,0)}
check(len(G)==32 and all(G[-a,-b]==(x,-y) for (a,b),(x,y) in G.items()),'explicit Hermitian symbol')
# Reconstruct A|j,color> independently by summing shifted basis vectors, exact chart.
normalization=I(T).sqrt();inv2=pow(2,-1,N);inv2d=pow(2*d,-1,N);zs=[]
for o in units:
    row=[Z() for _ in range(N)]
    for l,k in enumerate(o):
        v=root(j*l,T)/normalization
        for (a0,b0),(cr,ci) in G.items():
            a=(a0+d*b0)%N;b=((d*b0-a0)*inv2d)%N
            m=(k-a)%N
            c=Z(F(cr,4000),F(ci,4000))
            row[m]=row[m]+c*root(b*(m+a*inv2)%N,N)*v
    zs.append(row)
# Independently transformed Fourier blocks; exact Parseval checked for every orbit/color.
diag=[I(0),I(0)];off=Z();weights={};count=0;parseval=0
for o in orbits:
    l=len(o);check(T%l==0,'orbit length divides T');stride=T//l
    X=[[zz[k] for k in o] for zz in zs];Y=[dft_dif(x) for x in X]
    for x,y in zip(X,Y):
        lhs=sum((z.abs2() for z in y),I(0));rhs=sum((z.abs2() for z in x),I(0))*l
        check(overlap(lhs,rhs),'orbit DFT Parseval enclosure');parseval+=1
    for idx,(f,g) in enumerate(zip(*Y)):
        k=(idx*stride-j)%T
        if k==0:continue
        if k not in weights:
            s,c=sincos(k,T);check(s.l>0,'positive cotangent denominator');weights[k]=c/s
        weight=weights[k]/l
        diag[0]+=f.abs2()*weight;diag[1]+=g.abs2()*weight
        off=off+(f.conj()*g)*weight;count+=1

ap=argparse.ArgumentParser();ap.add_argument('--negative-control',action='store_true');args=ap.parse_args()
first_upper=F(-2704167,10**7) if args.negative_control else F(-270416,1000000)
check(diag[0].inside(F(-270417,1000000),first_upper),'first protected Magnus diagonal')
check(diag[1].inside(F(-270258,1000000),F(-270256,1000000)),'second protected Magnus diagonal')
abs2=off.abs2();check(F(abs2.u,S)<F(6,1000)**2,'offdiagonal strict modulus')
radius=abs2.sqrt();lo=min(F(x.l-radius.u,S) for x in diag);hi=max(F(x.u+radius.u,S) for x in diag)
check(F(-277,1000)<lo<hi<F(-264,1000),'Gershgorin strict spectrum')
print(json.dumps({'status':'PASS','N':N,'T':T,'j':j,'sqrt_lift':d,'generator':u,'scale':S,'orbit_lengths':[len(o) for o in orbits],'small_direct_dft_controls':small_checks,'parseval_orbit_color_controls':parseval,'DIF_calls':fft_calls,'spectral_terms':count,'diagonal':[x.text() for x in diag],'offdiagonal':off.text(),'offdiagonal_abs2':abs2.text(),'gershgorin':[str(lo),str(hi)],'scope':'finite protected second-Magnus block only; exact formula/chart retained, no native asymptotic or full theorem promotion'},indent=2))
