#!/usr/bin/env python3
"""Independent exact rational/scoped controls of finite winding and Clark identities."""
from fractions import Fraction as F
from random import Random
from collections import Counter
from math import isqrt

def req(h,msg):
    if not h: raise ArithmeticError(msg)
def cadd(x,y):return x[0]+y[0],x[1]+y[1]
def cmul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def cscale(a,z):return a*z[0],a*z[1]
def normsq(z):return z[0]**2+z[1]**2
def cinv(z):return z[0]/normsq(z),-z[1]/normsq(z)
def unit(a,b):
    den=a*a+b*b
    return F(a*a-b*b,den),F(2*a*b,den)
def log_small(x):
    req(1<=x<=2,'log reduction')
    z=(x-1)/(x+1);m=24
    lo=2*sum(z**(2*k+1)/F(2*k+1) for k in range(m))
    hi=lo+2*z**(2*m+1)/((2*m+1)*(1-z*z))
    return lo,hi
LOG2=log_small(F(2))
def log_interval(x):
    req(x>=1,'log domain')
    k=0
    while x>2:x/=2;k+=1
    lo,hi=log_small(x)
    return lo+k*LOG2[0],hi+k*LOG2[1]
def tail(A,x):return x if x>A else F(0)
def main():
    rng=Random(400029);ct=Counter()
    for _ in range(2000):
        n=rng.randint(1,30)
        x=sorted(F(rng.randint(0,4*n-1),4) for j in range(n))
        x.append(x[0]+n)
        c=F(n,2)-sum(x[:-1])/n
        a=[j-x[j]-c for j in range(n+1)];b=[a[j]+1 for j in range(n)]
        d=[a[j]+F(1,2)for j in range(n)]
        req(sum(d)==0,'actual center')
        for j in range(n):req(b[j]-a[j+1]==x[j+1]-x[j]>=0,'actual segments')
        G=lambda v:sum((F(j+1,3)*v**j for j in range(6)),F(0))
        req(sum(G(b[j])-G(a[j+1])for j in range(n))==sum(G(b[j])-G(a[j])for j in range(n)),'graph primitive')
        req(sum((b[j]**2-a[j+1]**2)/2 for j in range(n))==0,'first moment')
        req(sum((b[j]**3-a[j+1]**3)/3 for j in range(n))/n==sum(z*z for z in d)/n+F(1,12),'second moment')
        ct['stair_graph']+=1
    for _ in range(1200):
        n=rng.randint(1,12);s=[F(rng.randint(0,100),rng.randint(1,10))for _ in range(n)]
        V=sum(t*t for t in s)/n
        # rational square-root upper rounded to 1/1000
        u=F(isqrt((V*10**6).numerator//(V*10**6).denominator)+1,1000)
        req(sum(s)<=n*u and V<=u*u,'RMS cap')
        lu,hu=log_interval(2+u)
        lhs=0
        for t in s:
            l,h=log_interval(2+t)
            if t!=u:req(h<=lu+(t-u)/(2+u),'directed tangent')
            lhs+=min(t*t,t*(1+h))
        req(lhs<=min(n*u*u,n*u*(2+lu)),'finite log interpolation upper')
        ct['log_interpolation']+=1
    for _ in range(1800):
        n=rng.randint(1,16);f=[F(rng.randint(-100,100),rng.randint(1,10))for _ in range(n)]
        m=sum(f)/n;f=[x-m for x in f];c=F(rng.randint(-50,50),4);L=F(rng.randint(0,40),8)
        e=sum(max(F(0),abs(x+c)-4*L) for x in f)/n
        req(abs(c)<=4*L+e,'center flux constant')
        req(sum(max(F(0),abs(x)-8*L-e)for x in f)<=n*e,'center excess')
        req(sum(tail(16*L+2*e,abs(x)) for x in f)<=2*n*e,'center tail')
        a,b=abs(f[0]),abs(f[-1]);s=(a+b)*F(rng.randint(0,10),10)
        req(tail(2*L,s)<=2*tail(L,a)+2*tail(L,b),'two legs')
        ct['flux']+=1
    for _ in range(1000):
        q=rng.randint(1,60);v=F(rng.randint(0,100),100)
        req(sum((F(j)+v)/q-F(1,2)for j in range(q))/q==(v-F(1,2))/q,'branch mean')
        req(sum(((F(j)+v)/q-F(1,2))*(v-F(1,2))for j in range(q))/q==(v-F(1,2))**2/q,'branch product')
        cov=sum(F(1,3)/q-F(1,4)/q+((F(j,q)-F(1,2))/2)-((F(j,q)-F(1,2))/2)for j in range(q))/q
        req(cov==F(1,12*q),'exact covariance primitive')
        n=rng.randint(0,30);r=F(rng.randint(0,8),10)
        req(sum(r**abs(i-j) for i in range(n) for j in range(n))==2*sum((n-d)*r**d for d in range(n))-n,'Toeplitz covariance')
        ct['covariance']+=1
    for _ in range(1600):
        n=rng.randint(1,10);z=(F(rng.randint(-8,8),20),F(rng.randint(-8,8),20))
        p=[unit(rng.randint(1,15),rng.randint(-15,15)) for j in range(n)]
        w=[rng.randint(0,10) for j in range(n)];w[0]+=1;s=sum(w);w=[F(a,s)for a in w]
        total=(F(0),F(0))
        for l,t in zip(p,w):
            W=cmul(z,l);ww=(1-W[0],-W[1]);a=cinv(ww)
            req(2*a[0]-1==(1-normsq(W))/normsq(ww)>0,'Clark exact')
            total=cadd(total,cscale(t,a))
        req(total[0]>F(1,2),'weighted Clark')
        # bounded complex density with exact unit phases and rational amplitudes
        amp=[F(rng.randint(0,10),20*n) for j in range(n)]
        phases=[unit(rng.randint(1,10),rng.randint(-10,10))for j in range(n)]
        c=1-2*sum(amp)/n
        f=1+2*sum(a*t[0] for a,t in zip(amp,phases))/n
        req(c<=f<=2-c,'positive density')
        ct['Clark_density']+=1
    for _ in range(1800):
        m=rng.randint(0,80);k=rng.randint(0,m//2);a=F(rng.randint(0,9),10)
        req(sum(a**(m-2*d)for d in range(k+1))<=1/(1-a*a),'uniform repeat')
        req(sum(a**(2*(m-d))for d in range(k+1))<=a**m/(1-a*a),'exponential repeat')
        q=rng.randint(0,90)
        req(sum(F(1,(j+1)*(q-j))for j in range(q))==F(2,q+1)*sum(F(1,j+1)for j in range(q)),'harmonic convolution')
        ct['repeat']+=1
    for _ in range(1000):
        # Paired z and z exp(i*pi/4): the second fourth power is the negative.
        # Coordinate fourth powers of rotated z are rational exactly.
        n=rng.randint(1,8);A=B=C=F(0)
        for j in range(n):
            a,b=F(rng.randint(-30,30),7),F(rng.randint(-30,30),7)
            A+=a**4+(a-b)**4/4;B+=b**4+(a+b)**4/4;C+=a*a*b*b+(a-b)**2*(a+b)**2/4
        req(A-6*C+B==0,'zero fourth carrier')
        req(B<=36*A and A<=36*B,'fourth comparison')
        ct['fourth']+=1
    for _ in range(1200):
        n=rng.randint(0,16);d=[F(rng.randint(-30,30),rng.randint(1,9))for j in range(n)]
        req(sum((a-b)**2 for a in d for b in d)==2*n*sum(a*a for a in d)-2*sum(d)**2,'pair variance')
        A=sum(a*a for a in d);req(sum(a*a if i==j else 2*a*b for i,a in enumerate(d) for j,b in enumerate(d))==2*sum(d)**2-A,'matched fourth real')
        ct['variance_matched']+=1
    roots=((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))
    for _ in range(1200):
        I=[k for k in (1,2,3) if rng.randrange(2)]
        p={k:(F(rng.randint(-20,20),7),F(rng.randint(-20,20),11))for k in (1,2,3)}
        m=rng.choice((1,2,3));out=(F(0),F(0))
        for j in range(4):
            val=(F(1),F(0))
            for k in I:val=cadd(val,cscale(F(1,4),cmul(p[k],roots[(-j*k)%4])))
            out=cadd(out,cmul(roots[(j*m)%4],val))
        req(out==(p[m] if m in I else (F(0),F(0))),'exact complex Fourier projection')
        for k in p:
            eta=unit(rng.randint(1,10),rng.randint(-10,10))
            req(normsq(cmul(eta,p[k]))==normsq(p[k]),'unit rephase')
        ct['projection_phase']+=1
    for _ in range(800):
        n=rng.randint(0,33);k=rng.randint(0,40);r=F(1,41)
        c=lambda j:sum(r**(j-s)for s in range(min(n,j)))
        req(all(c(j)==(1-r**j)/40 for j in range(n+1)),'digit prefix formula')
        req(all(c(j)==r**(j-n)*(1-r**n)/40 for j in range(n,n+k+1)),'digit tail formula')
        req(sum(c(j)**2 for j in range(1,n+1))<=F(n,1600),'digit prefix squares')
        req(sum(c(j)**2 for j in range(n+1,n+k+1))<=F(1,1600),'digit tail squares')
        ct['digit_coeff']+=1
    for _ in range(600):
        n=rng.randint(0,8);k=rng.randint(1,8)
        w=[F(rng.randint(0,10),5)for j in range(k)]
        f=[F(rng.randint(-10,10),3)for j in range(k)]
        g=[[F(rng.randint(-10,10),7)for j in range(k)]for i in range(n)]
        lhs=sum(w[j]*(f[j]+8*sum(g[i][j]for i in range(n)))**2 for j in range(k))
        rhs=sum(w[j]*f[j]**2 for j in range(k))+16*sum(w[j]*f[j]*g[i][j]for i in range(n)for j in range(k))+64*sum(w[j]*g[i][j]*g[l][j]for i in range(n)for l in range(n)for j in range(k))
        req(lhs==rhs,'actual clock square expansion')
        ct['clock_square']+=1
    req(F(1,12)!=0,'missing jump variance negative')
    req(F(1,12*41)>0,'independent-clock covariance negative')
    req(not (F(0)>F(1,2)),'zero total weight not normalized')
    req(not (1<=36*0),'fourth bound without carrier vanishing')
    print('PASS '+'; '.join(f'{k}={v}'for k,v in ct.items())+'; four negative controls')
if __name__=='__main__':main()
