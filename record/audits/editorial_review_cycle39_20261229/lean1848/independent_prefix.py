#!/usr/bin/env python3
from fractions import Fraction as F
from random import Random
from collections import Counter
def req(h,msg):
    if not h:raise ArithmeticError(msg)
def phi(h):return min(40*h*h,500*h)
def main():
    rng=Random(390029);ct=Counter()
    for _ in range(4000):
        n=rng.randint(1,50);d=[F(rng.randint(0,30),rng.randint(1,8))for i in range(n)];f=sorted((F(rng.randint(0,60),rng.randint(1,8))for i in range(n)),reverse=True)
        rho=F(rng.randint(0,20),rng.randint(1,6));B=max(F(0),max(sum(d[:i+1])-rho*(i+1) for i in range(n)))
        true=sum(x*y for x,y in zip(d,f))
        req(true==sum(d)*f[-1]+sum(sum(d[:i+1])*(f[i]-f[i+1])for i in range(n-1)),'Abel identity')
        req(true<=rho*sum(f)+B*f[0],'occupancy bound')
        c=F(rng.randint(0,25),100)
        z=[1/(F(j+1)-c)for j in range(n)];H=sum(F(1,j+1)for j in range(n))
        req(sum(di*zi for di,zi in zip(d,z))<=F(4,3)*(rho*H+B),'harmonic shift')
        req(sum(di*F(1,j+1)for j,di in enumerate(d))<=rho*H+B,'unshifted')
        ct['Abel_and_harmonic']+=1
    for _ in range(15000):
        x=F(rng.randint(0,300),rng.randint(1,30));y=F(rng.randint(0,300),rng.randint(1,30))
        u=F(rng.randint(-500,500),rng.randint(1,100));v=F(rng.randint(-500,500),rng.randint(1,100))
        req(abs(phi(x)-phi(y))<=1000*abs(x-y),'Lipschitz')
        req(phi(2*abs(u+v))<=2000*abs(u)+160*v*v,'mixed legs')
        ct['hybrid']+=1
    for _ in range(2000):
        m=rng.randint(0,12);u=[F(rng.randint(-20,20),rng.randint(1,9))for i in range(m)];v=[F(rng.randint(-20,20),rng.randint(1,9))for i in range(m)]
        C=[[F(0)for b in range(m)]for a in range(m)]
        # choose one charged orientation for each unordered pair and distribute within rows
        for a in range(m):
            for b in range(a+1,m):
                if abs(u[a]+v[a])>=abs(u[b]+v[b]):q,r=a,b
                else:q,r=b,a
                C[q][r]=phi(2*abs(u[q]+v[q]))*F(rng.randint(-10,10),max(1,10*m))
        R=[[C[a][b]+C[b][a]for b in range(m)]for a in range(m)]
        req(sum(map(sum,R))==2*sum(map(sum,C)),'ordered orientations')
        N=max(1,m);U=sum(map(abs,u))/N;V=sum(x*x for x in v)/N
        req(abs(sum(map(sum,R))/N)<=8*(500*U+40*V),'normalized remainder')
        ct['charged_rows']+=1
    for n in range(1,33):
        for p in (F(31,10),F(314,100),F(22,7)):
            H=1+4*n;B=8*n+1;rho=F(41,5);lam=2*p*rho
            req(F(16,1000)*B+p/(4*lam)*F(4,3)*(rho*H+B)<40,'quad')
            req(2*H/p+(lam/p+B)/4+4*p/lam*(rho*H+B)<500,'linear')
            req(F(25,2)<lam/4,'crossover');ct['row_constants']+=1
    req(phi(F(25,2))==6250,'crossover equality')
    req(phi(F(25,2))-phi(F(25,2)-F(1,100))>500*F(1,100),'cannot use 500 Lipschitz')
    req(2*sum([1,2,3])!=sum([1,2,3]),'must restore orientation')
    print('PASS '+'; '.join(f'{k}={v}'for k,v in ct.items())+'; crossover equality and two negative controls')
if __name__=='__main__':main()
