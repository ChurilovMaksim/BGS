if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from math import ceil
from fractions import Fraction as F
from random import Random
import numpy as np
rng=Random(2026122903)

def val(x,p):
    if x==0:return 10**6
    n=0
    while x%p==0:n+=1;x//=p
    return n

def logmod(y,p,m):
    q=p**m;y%=q;assert y%p==0
    s=0
    for j in range(1,2*m+5):
        d=val(j,p)
        num=pow(y,j,q*p**d)//p**d
        den=j//p**d
        s+=(1 if j%2 else -1)*num*pow(den,-1,q)
    return s%q

# Exact multiplicative-to-additive p-adic log modulo prime powers.
logchecks=0
for p,m in [(5,4),(5,5),(7,4),(7,5),(41,2),(41,3)]:
    q=p**m
    logs={logmod(y,p,m) for y in range(0,q,p)}
    assert logs==set(range(0,q,p));logchecks+=len(logs)
    for _ in range(140):
        x=p*rng.randrange(q//p);y=p*rng.randrange(q//p)
        assert logmod(x+y+x*y,p,m)==(logmod(x,p,m)+logmod(y,p,m))%q
        assert val(logmod(x,p,m),p)==val(x,p)
        logchecks+=1

# Exact phase differences for the actual rational derivative family: b unit,
# c and ctilde arbitrary or chosen large p-adic content; a unit.
def phase_diff(v,v0,p,m,r,a,b,c,e):
    q=p**m;qr=p**(m+r); x=v-v0
    y1=x*pow(v0,-1,q)%q
    y2=p**r*x*pow(a+p**r*v0,-1,qr)%qr
    assert y1%p==0 and y2%p**(r+1)==0
    z2=logmod(y2,p,m+r);assert z2%p**r==0
    return (b*x+c*logmod(y1,p,m)+e*(z2//p**r))%q

def coeffs(p,r,a,b,c,e):return (b*p**r,b*a+c*p**r+e,c*a)
def primitive(P,p):
    d=min(val(z,p) for z in P);return d,tuple(z//p**d for z in P)
def pol(P,x):return P[0]*x*x+P[1]*x+P[2]
def derivative(P,x):return 2*P[0]*x+P[1]
def gd(P,v,p,r,a,q):
    D=v*(a+p**r*v);Dp=a+2*p**r*v
    g1=pol(P,v)*pow(D,-1,q)%q
    g2=(derivative(P,v)*D-pol(P,v)*Dp)*pow(D*D,-1,q)%q
    return g1,g2

taylor_checks=0
for p in [5,7,41]:
    for m in [3,5,7,9,12]:
        for r in range(5):
            for _ in range(10):
                a=rng.randrange(1,p);b=rng.randrange(1,p);dmin=rng.randrange(r+1)
                c=p**dmin*rng.randrange(-p*p,p*p);e=-b*a-c*p**r+p**dmin*rng.randrange(-p*p,p*p)
                d,P=primitive(coeffs(p,r,a,b,c,e),p);assert d<=r
                M=m-d
                if M<1:continue
                h=(M+2)//3;q=p**M
                v0=rng.randrange(1,p**h)
                if v0%p==0 or (a+p**r*v0)%p==0:continue
                g1,g2=gd(P,v0,p,r,a,q)
                for _ in range(4):
                    t=rng.randrange(p**(M-h));x=p**h*t
                    z=phase_diff(v0+x,v0,p,m,r,a,b,c,e)
                    assert z%p**d==0
                    assert z//p**d==(x*g1+x*x*g2*pow(2,-1,q))%q
                    taylor_checks+=1

# Exact quadratic Gauss sum root-of-unity modulus and nonzero criterion,
# by direct finite complex sum over t independently from completing square.
gauss_checks=0
for p in [5,7,41]:
    for L in range(1,(6 if p<10 else 4)):
        q=p**L; t=np.arange(q,dtype=np.int64)
        for _ in range(25):
            vv=rng.randrange(L+1);a=(p**vv*rng.randrange(1,p))%q;b=rng.randrange(q)
            if _%3==0:b=b//p**vv*p**vv
            v=min(val(a,p),L)
            expected=0. if b%p**v else p**(-(L-v)/2)
            got=abs(np.mean(np.exp(2j*np.pi*((a*t*t+b*t)%q)/q)))
            assert abs(got-expected)<1e-8
            gauss_checks+=1

# Exact center counting for primitive quadratic derivative P over a unit D.
# Full p^h centers; tests include genuine double stationary roots, simple,
# nonunit-leading linear, nonunit-leading/unit-constant, and random degeneracies.
center_checks=0; maxlow=0;maxhigh=0
for p in [5,7,41]:
    for M in ([7,8,9,10,11,12] if p<10 else [7,8,9]):
        h=(M+2)//3; B=M-2*h;L=M-h
        z=np.arange(p**h,dtype=np.int64)
        pols=[(1,-2*x,x*x-delta) for x in range(1,min(p,9)) for delta in [0,1,p,p*p,p**4]]
        pols.extend([(p,1,1),(p,p,1),(1,0,0)])
        pols.extend([tuple(rng.randrange(-p*p,p*p) for _ in range(3)) for _ in range(50)])
        for P in pols:
            if all(x%p==0 for x in P):continue
            # D(v)=v(a+p^r v), with allowed residue conditions independently included.
            a=1;r=rng.randrange(3);Pv=P[0]*z*z+P[1]*z+P[2];Pp=2*P[0]*z+P[1]
            D=z*(a+p**r*z); Dp=a+2*p**r*z
            modB=p**B
            Q=((Pp%modB)*(D%modB)-(Pv%modB)*(Dp%modB))%modB
            allowed=(z%p!=0)&((a+p**r*z)%p!=0)
            # b0<B exactly; p-adic denominator unit so valuation Q suffices.
            for b0 in range(B):
                hit=allowed&(Q%p**b0==0)&(Q%p**(b0+1)!=0)&(Pv%p**(h+b0)==0)
                num=int(hit.sum());assert num<=2;maxlow=max(maxlow,num)
                assert np.all(Pp[hit]%p**b0==0) and np.all(Pp[hit]%p**(b0+1)!=0)
                center_checks+=1
            hit=allowed&(Q%p**B==0)&(Pv%p**L==0)
            num=int(hit.sum());assert num<=p**(h-B)<=p*p;maxhigh=max(maxhigh,num)
            assert np.all(Pp[hit]%p**B==0)
            center_checks+=1

# Direct character-phase sums, including cubic stationary derivative (v−1)^2
# and content d=r. Independent direct summation versus block quadratic expansion.
sum_checks=0;maxratio=0.
for p in [5,7]:
    for m in [5,6,7]:
        if p==7 and m==7:continue
        for r in [0,1,2]:
            a=b=1; c=p**r; e=-1-c*p**r-2*p**r
            d,P=primitive(coeffs(p,r,a,b,c,e),p); assert d==r and P==(1,-2,1)
            M=m-d;h=(M+2)//3;q=p**M
            direct=[];block=[]
            for v in range(1,q,p):
                z=phase_diff(v,1,p,m,r,a,b,c,e); assert z%p**d==0
                direct.append(z//p**d)
                v0=v%p**h;t=(v-v0)//p**h;x=p**h*t
                z0=phase_diff(v0,1,p,m,r,a,b,c,e);g1,g2=gd(P,v0,p,r,a,q)
                block.append((z0//p**d+x*g1+x*x*g2*pow(2,-1,q))%q)
            assert direct==block
            ans=abs(np.sum(np.exp(2j*np.pi*np.array(direct)/q)))/q
            ratio=ans*p**(M/3);maxratio=max(maxratio,ratio);assert ratio<4*p*p
            sum_checks+=1

# Exact algebraic exponents for the improved depth interpolation.
exponent_checks=0
for n in range(1,81):
    for k in range(2,20):
        for r in range(n+1):
            mm=F(r)+F(2,3)*max(0,n-2*r)
            exp=mm*(1-F(1,k))+F(r,k)
            if k in [2,3]:assert exp>=F(2*(k-1)*n,3*k)
            else:assert exp>=F(n,2)
            exponent_checks+=1
print(f'PASS: {logchecks} exact p-adic log/bijection checks; {taylor_checks} exact mixed conductor Taylor controls; {gauss_checks} finite quadratic Gauss sums; {center_checks} exact primitive center bounds (max low {maxlow}, high {maxhigh}); {sum_checks} direct cubic stationary sums (max normalized {maxratio:.3g}); {exponent_checks} exact depth exponents.')
print('Finite arithmetic/numerical controls only; full p-adic stationary phase and spectral limit require the analytic proof.')
