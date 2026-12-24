#!/usr/bin/env python3
"""Independent exact finite controls for the arithmetic Smith-comb law.

Counts fixed vectors directly on each 2D modular block. Tests a nonsimple
p=3 reduction of p-divisible order with unequal depths, a four-dimensional
block sum, and the p=7 full canonical tent statistic. The limit itself is
proved in the linked analytic source, not inferred from these checks.
"""
from fractions import Fraction as F
from math import gcd,lcm

def require(c,msg):
    if not c: raise RuntimeError(msg)

def matmul(a,b,q):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%q for i in range(2) for j in range(2))

def period(a,q):
    z=(1,0,0,1); u=matmul(z,a,q); t=1
    while u!=z:
        u=matmul(u,a,q);t+=1
        require(t<=q**4,'period guard')
    return t

def count_fixed(u,q):
    a,b,c,d=u; a=(a-1)%q; d=(d-1)%q
    # For every x solve b*y=-a*x mod q exactly, then test second equation.
    g=gcd(b,q); q1=q//g
    inv=pow(b//g,-1,q1) if q1>1 else 0
    out=0
    for x in range(q):
        rhs=(-a*x)%q
        if rhs%g: continue
        y0=((rhs//g)*inv)%q1 if q1>1 else 0
        for k in range(g):
            y=y0+k*q1
            if (c*x+d*y)%q==0:out+=1
    return out

def valuation(x,p):
    v=0
    while x%p==0:x//=p;v+=1
    return v

def validate(blocks,p,depths,D,exponents):
    checks=0
    for n in depths:
        q=p**n; dim=q**len(blocks); s=min(exponents); T=D*p**(n-s)
        require(lcm(*(period(a,q) for a in blocks))==T,'projective period mismatch')
        data=[]; us=[(1,0,0,1)]*len(blocks)
        for m in range(T):
            f=1
            for u in us:f*=count_fixed(u,q)
            if m==0:require(f==dim**2,'identity fixed count')
            elif m%D==0:
                k=m//D; v=valuation(k,p)
                expect=p**sum(min(n,e+v) for e in exponents)
                require(f==expect,'D-divisible clock mismatch')
            else:require(f<dim**2,'nonidentity clock false period')
            data.append(f);checks+=1
            us=[matmul(u,a,q) for u,a in zip(us,blocks)]
        if p==7 and len(blocks)==1:
            def w(t): return 16*max(F(0),1-4*abs(t-F(3,2)))**2
            V=sum(w(F(m,dim))*F(data[m%T],dim**2) for m in range(1,2*dim+1))
            expected={1:F(2368,2401),2:F(8947072,5764801),3:F(22558718912,13841287201)}[n]
            require(V==expected,'canonical finite scalar mismatch')
            print('p=7 n=%d T=%d V=%s'%(n,T,V))
    return checks

def resonant_S(Q):
    return sum(16*max(F(0),1-4*abs(F(3*k,Q)-F(3,2)))**2 for k in range(1,Q+1))


def homometry():
    p=7; A=(29,70,70,169); B=(2521,5432,16296,35113)
    for a in (A,B):
        require((a[0]*a[3]-a[1]*a[2])==1,'hyperbolic determinant')
        require(a[0]+a[3]>2 and all((v-u)%14==0 for u,v in zip((1,0,0,1),a)),'physical parity and depth')
        x,y,z,t=((v-u)//p for u,v in zip((1,0,0,1),a))
        require((x*t-y*z)%p!=0,'depth invertibility')
    pairs=0
    for n in range(1,7):
        T=p**(n-1);N=p**n
        plus=[(p-1)*n+1]+[(p-1)*(1+valuation(j,p)) for j in range(1,T)]
        minus=[p if n%2 else 1]+[p+1 if valuation(j,p)%2==0 else 0 for j in range(1,T)]
        require(sum(plus)==sum(minus)==N,'profile normalization')
        if n<=5:
            require(period(A,N)==period(B,N)==T,'split inert period')
            for h in range(T):
                f=sum(a*plus[(j+h)%T] for j,a in enumerate(plus))
                g=sum(a*minus[(j+h)%T] for j,a in enumerate(minus))
                require(f==g,'pair homometry')
                pairs+=1
        if n>=3:
            atoms=[F(T*T*sum(a*d[(j+p)%T]*d[(j+2*p)%T] for j,a in enumerate(d)),N**3)
                   for d in (plus,minus)]
            require(atoms==[F(3456,2401),F(3072,2401)],'distinct cubic atom mismatch')
    print('PASS: split/inert homometry %d complete pair shifts; distinct cubic atoms 3456/2401 and 3072/2401'%pairs)

def main():
    count=validate([(1,1,3,4)],3,[1,2,3,4],3,[1,2])
    count+=validate([(1,1,3,4),(2,1,1,1)],3,[2,3,4],12,[1,2,2,2])
    count+=validate([(1,2,2,5)],7,[1,2,3],3,[1,1])
    for k in range(6):
        Q=7**k; v=F(8,9)*Q-F(32,Q)+F(-80+360*(-1)**k,9*Q**2)
        require(resonant_S(Q)==v,'tent polynomial identity finite check')
    formula=sum(A*(r-1)/(1-r/F(49)) for A,r in [(F(8,9),F(7)),(F(-32),F(1,7)),(F(-80,9),F(1,49)),(F(40),F(-1,49))])
    require(formula==F(187432,114095) and formula<F(8,3),'exact weighted limit mismatch')
    print('PASS: %d complete clocks; exact limit %s'%(count,formula))
    homometry()

if __name__=='__main__':main()
