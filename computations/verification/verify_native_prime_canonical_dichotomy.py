if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import gcd,isqrt,ceil,log,exp,pi,sqrt
import mpmath as mp
import numpy as np
from collections import defaultdict
import json

def pairpower(k,p):
    x,y,a,b=1,0,3,2
    while k:
        if k%2:x,y=(x*a+2*y*b)%p,(x*b+y*a)%p
        a,b=(a*a+2*b*b)%p,(2*a*b)%p;k//=2
    return x,y
def pr(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def pell_order_small(p):
    u,v=1,0
    for j in range(1,p+2):
        u,v=(3*u+4*v)%p,(2*u+3*v)%p
        if (u,v)==(1,0):return j
    assert False
def weight(m,p):
    return max(0,4-16*abs(F(m,p)-F(3,2)))**2
def lookup(p,h):
    return sum(weight(m,p)*(p*p if m%h==0 else 1) for m in range(5*p//4,7*p//4+1))/(p*p)
def prime_examples():
    q=10025078*3**83+1;lo=2*q-1;hi=7559*2**143+1
    assert lo==80016932374245658812190653187706987442750845413
    assert hi==84285666477846490163434247211474482311852982273
    for n,a in ((q,2),(lo,3)):
        assert (n-1)%3**83==0 and 3**166>n and pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//3,n)-1,n)==1
    assert lo%8==5 and pairpower(q,lo)==(lo-1,0) and pairpower(2,lo)!=(1,0)
    assert (hi-1)%2**143==0 and 2**286>hi and pow(3,(hi-1)//2,hi)==hi-1
    assert hi%8==1 and pairpower((hi-1)//4,hi)==(hi-1,0) and pairpower((hi-1)//2,hi)==(1,0)
    assert 2**142*10**160>=10*hi**4
    return str(lo),str(hi)
def constants():
    # Rational outward enclosures: sqrt(10)>3.162, b<0.003163, sqrt(s)<1e-16,
    # pi<22/7 and exp(11/10)<3.005 for the short/long constant.
    a=F(1,10);C=F(6,5);b=F(3163,10**6);z=F(1,10**16);u=F(1001,1000);lim=F(122,10000)
    assert F(3162,1000)**2<10 and b*b>F(1,10**5) and F(173,100)**2<3
    # positive rational majorant of exp(11/10) by exponential-series tail ratio
    s=t=F(1)
    for k in range(1,21):t*=F(11,10*k);s+=t
    assert s+(t*F(11,210))/(1-F(11,220))<F(3005,1000)
    assert F(1001,1000)**2>u and F(3465,1000)**2>10+2*u
    amp=4*F(1001,1000)*(F(3005,1000)-1)/a+44*F(3465,1000); assert amp<240
    assert (2*C+C*C*(1+z))*b<lim
    assert C/F(3162,1000)+C*C*(F(58,100)+z)*b<F(383,1000)
    assert C*C*(F(58,100)+z)*b+F(7,10**10)<lim
    assert F(9,100)**2>F(8,1000)+F(16,10**6)
    assert (F(9,100)+240*lim/4)**2<F(7,10)
    r=lambda x:(1-(F(7,4)*x)**2/2)**2
    assert 32*(F(1,3)-F(7,1000))**2*r(lim)>F(34,10)
    assert 32*(F(3,5)-F(7,1000))**2*r(F(383,1000))>F(67,10)
    assert 16*(1-F(6,1000))**2*r(F(383,1000))>F(67,10)
    X=10**45;Y=10**21;assert log(X/2)>100 and log(3+2*sqrt(2))<2
    mass=X*log(2)-log(X+1)-sqrt(X)*log(X)-(2*(X//3)+ceil(log(X,2)))*log(2)
    assert mass>0.23*X and mass/log(X)>2*10**42 and Y*(Y-1)<10**42
    return float(amp)
def all_small_primes():
    out=defaultdict(int);lo=F(999);hi=F(0);direct=[]
    for p in (q for q in range(1000,3501)if pr(q)):
        h=pell_order_small(p);chi=1 if p%8 in(1,7) else -1;d=(p-chi)//h;assert h*d==p-chi;out[('max','three','even','odd')[0 if d==1 else 1 if d==3 else 2 if not d%2 else 3]]+=1
        assert d!=1 or chi==-1
        # Exact bare grid traces; elementary full-band kick error:
        # |normal trace(U^m)-normal trace(M^m)|<=m*C*p*tau.
        # Hence |V(U)-V(M)|<=32*(p/2+1)*(7p/4)*C*p*tau.
        if len(direct)<18 or p%17==1:
           v=lookup(p,h);dv=32*(F(p,2)+1)*F(7*p,4)*F(6*p,5*10**80)
           assert v+dv<F(7,10) if d==1 else v-dv>F(34,10)
           direct.append(p)
        if d%2:
           if d>1:
              m1,m2=((3*d-1)//2)*h,((3*d+1)//2)*h
              assert weight(m1,p)+weight(m2,p)>=32*(1-F(2,d)-F(7,p))**2
        else:assert weight(3*d*h//2,p)>=16*(1-F(6,p))**2
    return out,len(direct)
def frame():
    rng=np.random.default_rng(4137); cases=0;worst=0
    for p in (7,13,19,43,101):
        h=p+1;g=np.arange(h-1)/h;ms=np.arange((5*p+3)//4,7*p//4+1);w=16*np.maximum(0,1-4*np.abs(ms/p-1.5))**2
        for sign in (-1,1):
         for draw in range(6):
            dis=rng.uniform(-1,1,p)*rng.choice([0,.01,.15,1,7],p)/p
            dis=np.clip(dis*(sign if draw%2 else np.sign(dis)*sign),-.5,.5);rho=p*sqrt(np.mean(dis**2));four=np.array([np.sum(np.exp(2j*pi*m*g)*np.expm1(2j*pi*m*dis))for m in ms]);obs=sqrt(np.sum(w*abs(four/p)**2))
            assert obs<=245*rho+1e-11
            # Exact integral on arc partition up to floating arithmetic, wrapping preserved.
            off=[(i,x)for i,x in enumerate(dis)if abs(x)>.1/p];ends=sorted({0.,1.}|{float(g[j])for j,x in off}|{float((g[j]+x)%1)for j,x in off})
            E=0
            for b,c in zip(ends,ends[1:]):
                z=(b+c)/2;load=sum(1 if x>0 and (z-g[j])%1<x else -1 if x<0 and (g[j]-z)%1<-x else 0 for j,x in off);E+=(c-b)*load**2
            assert E<=sum(abs(x)+2*h*x*x for j,x in off)+1e-12
            worst=max(worst,obs/max(rho,1e-32));cases+=1
    return cases,worst
def native_matrices():
    c=defaultdict(lambda:[0,0])
    for u,a in ((-7,-1),(0,2),(7,-1)):
      for v,b in ((-1,1),(0,2),(1,1)):
       for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
        z=c[k+u+v,l];z[0]+=a*b*r;z[1]+=a*b*i
    c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
    mp.mp.dps=112;count=0
    for p in (5,7,11,13,17):
        h=pell_order_small(p);M=mp.matrix(p);A=mp.matrix(p);tau=mp.mpf('1e-80');ii=pow(8,-1,p)
        for j in range(p):
         for k in range(p):
            M[j,k]=mp.exp((2j*mp.pi/p)*((-ii*(3*j*j-2*j*k+3*k*k))%p))/mp.sqrt(p)
        for (k,l),(r,i) in c.items():
         if r or i:
          for x in range(p):
           A[x,(x+l)%p]+=mp.mpc(r,i)*mp.exp((2j*mp.pi/p)*((k*(x+l*pow(2,-1,p)))%p))/4000
        U=mp.expm(1j*p*tau*A)*M;L=mp.eye(p);T=mp.eye(p);e=mp.mpf(0)
        for m in range(1,7*p//4+1):
            L=L*M;T=T*U
            if 4*m>=5*p:
                tr=sum(L[j,j]for j in range(p));trU=sum(T[j,j]for j in range(p));bb=p*p if m%h==0 else 1
                assert abs(abs(tr)**2-bb)<mp.mpf('1e-100')
                assert abs(trU-tr)<=m*p*p*mp.mpf('1.2e-80')+mp.mpf('1e-100')
                w=weight(m,p);e+=mp.mpf(w.numerator)/w.denominator*abs(trU/p)**2;count+=1
        want=lookup(p,h);assert abs(e-mp.mpf(want.numerator)/want.denominator)<=mp.mpf('1e-73')
    return count
def main():
    lo,hi=prime_examples();co=constants();o,d=all_small_primes();f,r=frame();n=native_matrices()
    return dict(p_minus=lo,p_plus=hi,prime_certificates=3,prime_dimensions_1000_through_3500=sum(o.values()),prime_branch_counts=dict(o),exact_complete_band_enclosures_below_3500=d,absolute_amplitude_constant_majorant=co,oriented_mixed_arc_tests=f,largest_observed_amplitude_to_rms_ratio=r,physical_112_digit_unnormalized_power_trace_checks=n,claim='Finite actual fixed-tau ranges/prime dichotomy, two opposed 47-digit witnesses. No infinite fixed coupling conclusion.')
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
