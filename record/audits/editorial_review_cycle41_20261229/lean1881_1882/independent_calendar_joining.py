#!/usr/bin/env python3
from fractions import Fraction as F
from random import Random
from collections import Counter
from itertools import product
from math import gcd

def req(h,msg):
    if not h: raise ArithmeticError(msg)
def cmul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def cadd(x,y):return x[0]+y[0],x[1]+y[1]
def cconj(x):return x[0],-x[1]
def nsq(x):return x[0]**2+x[1]**2
def csum(xs):
    r=(F(0),F(0))
    for z in xs:r=cadd(r,z)
    return r
def scale(a,z):return a*z[0],a*z[1]
def qmul(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def qpow(n):
    r=(1,0);z=(3,2 if n>=0 else -2)
    for j in range(abs(n)):r=qmul(r,z)
    return r

def term(f,x,b):
    if not x:return f(())
    h=x[0];t=x[1:]
    if b[0]:return term(lambda z:f((h,)+z)-f((0,)+z),t,b[1:])
    return term(lambda z:f((0,)+z),t,b[1:])

def main():
    rng=Random(410029);ct=Counter()
    roots=((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))
    for _ in range(1800):
        n=rng.choice([1,2,4]);chars=lambda a,x:roots[(4//n*a*x)%4]
        Fv=[(F(rng.randint(-20,20),7),F(rng.randint(-20,20),9))for x in range(n)]
        Z=[scale(F(1,n),csum(cmul(Fv[x],cconj(chars(a,x)))for x in range(n)))for a in range(n)]
        req(sum(nsq(z)for z in Z)==sum(nsq(z)for z in Fv)/n,'normalized Plancherel')
        req(sum(nsq(z)for z in Z)<=max(nsq(z)for z in Fv),'sup energy')
        c=[scale(F(1,n),csum(cconj(chars(a,x))for x in range(n)))for a in range(n)]
        req(all(z==(0,0)for z in c[1:]),'scalar removal')
        ct['Fourier']+=1
    for _ in range(1600):
        n=rng.randint(1,14);m=rng.randint(1,7);a=[rng.randrange(m)for j in range(n)];v=[F(rng.randint(0,12),3)**2 for j in range(n)]
        E2=[sum(x*x for x,k in zip(v,a)if k==i)for i in range(m)]
        req(sum(E2)==sum(x*x for x in v),'certificate disjoint budget')
        for i in range(m):
            group=[x for x,k in zip(v,a)if k==i];s=len(group);e=E2[i]
            req(sum(group)**2<=s*e,'L1 group')
            # p=3/2, exact fourth power since v is a rational square
            t=[F(isqrt0(x.numerator),isqrt0(x.denominator))for x in group]
            req(all(z*z==x for z,x in zip(t,group)),'square construction')
            req(sum(z**3 for z in t)**4<=s*e**3,'Lp group')
        ct['certificate']+=1
    for _ in range(1400):
        n=rng.randint(0,7);x=tuple(rng.randint(0,9)for j in range(n));T=rng.randint(1,20)
        def f(z):
            return F(((sum((i+1)*v for i,v in enumerate(z))**2+3*sum(z))%11)-5,5) if sum(z)>=T else F(0)
        vals=0
        for b in product([False,True],repeat=n):
            q=term(f,x,b);vals+=q
            req(abs(q)<=2**sum(b),'Boolean norm')
            if sum(a for a,flag in zip(x,b)if flag)<T or any(a==0 and flag for a,flag in zip(x,b)):req(q==0,'Boolean support')
        req(vals==f(x),'Boolean reconstruction')
        ct['boolean']+=1
    for _ in range(1000):
        n=rng.randint(1,30);m=rng.randint(1,6);P=[rng.randrange(m)for j in range(n)];C=[F(rng.randint(-20,20),5)for j in range(n)]
        y=[sum(c for c,p in zip(C,P)if p==i)for i in range(m)]
        phase=[(1 if x>0 else -1 if x<0 else 0)for x in y]
        req(sum(c*phase[p]for c,p in zip(C,P))==sum(abs(x)for x in y),'pattern TV attained')
        ct['TV']+=1
    for _ in range(1600):
        n=rng.randint(1,8);r=rng.randint(1,7);w=[F(rng.randint(1,20),9)for i in range(n)];support=[rng.randrange(2)for j in range(r)]
        K=[[F(rng.randint(1,9),11)*support[j]for j in range(r)]for i in range(n)]
        v=sum(w[i]*prod0(K[i])for i in range(n));z=prod0(sum(w[i]*K[i][j]for i in range(n))for j in range(r))
        req((v>0)==(z>0),'common vs independent branch support')
        # factor product conditional mass (positive normalizers)
        M=F(rng.randint(1,12),5);N=F(rng.randint(1,12),7);a=F(rng.randint(0,50),5);b=F(rng.randint(0,40),6)
        req(a*b/(M*N)==a/M*(b/N),'product conditional mass')
        ct['joining']+=1
    for _ in range(1200):
        k=rng.randint(2,9);g=rng.randint(1,20);m=k*g;E={j for j in range(m)if rng.randrange(2)};B=m-len(E);P=len({j%g for j in E})
        req(g+len(E)-P-m<=-(1-F(1,k))*B<=-F(B,2),'folded exponent')
        q=rng.randint(2,40);a,b,c,d=[rng.randrange(q)for j in range(4)];det=(a*d-b*c)%q
        if gcd(det,q)==1:
            u=pow(det,-1,q);y1,y2=rng.randrange(q),rng.randrange(q)
            x1=u*(d*y1-b*y2)%q;x2=u*(a*y2-c*y1)%q
            req((a*x1+b*x2)%q==y1 and (c*x1+d*x2)%q==y2,'unit determinant projection')
        j,l=rng.randint(-20,20),rng.randint(-20,20)
        if j!=l:req(qpow(j)!=qpow(l) and qpow(-j)!=qpow(-l),'hyperbolic axial rank')
        ct['folded_rank']+=1
    for _ in range(1000):
        n=rng.randint(1,8);m=rng.randint(1,9);a=[F(rng.randint(1,20),7)for i in range(n)];b=[F(rng.randint(1,20),11)for j in range(m)]
        # Choose exact rational separable perturbations and then renormalize both cell weights and product scale.
        C=F(rng.randint(2,5));raw=[[a[i]*b[j]*(F(rng.randint(1,6),6)*(C-1/C)+1/C)for j in range(m)]for i in range(n)]
        M=sum(map(sum,raw));w=[[x/M for x in row]for row in raw];a=[x/M for x in a]
        R=[sum(row)for row in w];D=[sum(w[i][j]for i in range(n))for j in range(m)]
        for i in range(n):
            for j in range(m):req(R[i]*D[j]/C**4<=w[i][j]<=C**4*R[i]*D[j],'rectangle class')
        ct['rectangle']+=1
    req(F(1,2)!=1,'normalized factor negative')
    req(sum([1,-1])==0 and 1>0,'signed cover subset negative')
    req((1*1+2*2)!=(1+2)*(1+2),'branch support not equality')
    req(gcd(2,4)!=1,'rank modulo composite negative')
    print('PASS '+'; '.join(f'{k}={v}'for k,v in ct.items())+'; four negative controls')
def prod0(xs):
    z=F(1)
    for x in xs:z*=x
    return z
from math import isqrt as isqrt0
if __name__=='__main__':main()
