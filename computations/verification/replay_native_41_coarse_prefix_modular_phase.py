from random import Random
from math import gcd
p=41
rows=((24,5,34,40,26,30),(24,7,34,40,22,30),(29,1,3,18,33,28),(29,4,3,18,5,28),(30,1,30,16,2,7),(30,4,30,16,9,7))
rng=Random(81620261217)
ncheck=0
def check(ok,s):
    if not ok: raise ArithmeticError(s)
def logdiv(z,ex):
    check(z%p==1,'log branch')
    a=(z-1)//p
    mod=p**ex
    return sum((-1)**(j+1)*p**(j-1)*pow(a,j,mod)*pow(j,-1,mod) for j in range(1,ex+1))%mod
for h,c in [(3,1),(4,1),(6,2)]:
    q=h-c; N=p**(2*h); Q=5*p**q; P=p**(h+c-1); L=p**(2*c)
    rho=17
    for j in range(1,2*h+1):
        dj=p**j
        rho+=dj*((((2-rho*rho)//dj)*pow(2*rho,-1,p))%p)
    lam=3+2*rho
    eta=logdiv(pow(lam,5,p*N),2*h)
    einv=pow(eta,-1,N)
    raw=[]
    for a in (-1,0,1):
        for b in range(-9,10):
            u=(-a-rho*b)%N;v=((a-rho*b)*pow(-2*rho,-1,N))%N
            raw.append((u,v))
    for res,port,ur,vr,start,exclude in rows:
        rr=[(u,v) for u,v in raw if u%p==ur and v%p==vr]
        check(len(rr)==1,'native rail')
        u,v=rr[0]
        def stationary(ri,rj):
            b=(v*u+(ri-rj)*einv)%N; d=(-rj*u*einv)%N
            x=start
            for j in range(1,2*h):
                dj=p**j
                fx=v*x*x+b*x+d
                check(fx%dj==0,'Hensel input')
                x+=dj*(((-fx//dj)*pow(2*v*x+b,-1,p))%p)
            check((v*x*x+b*x+d)%N==0,'Hensel output')
            return x
        for anchor in (0,1,8,19,40):
            if anchor==exclude: continue
            r0=res+p*anchor
            x=stationary(r0,r0); y=(x+u)%N
            ix=pow(x,-1,N);iy=pow(y,-1,N)
            K=(r0*einv*(ix*ix-iy*iy))%N
            check(gcd(K,p)==1,'simple stationary branch')
            ai=5*einv*iy; aj=5*einv*ix
            for _ in range(35):
                i,j=rng.randrange(P),rng.randrange(P)
                ri,rj=r0+Q*i,r0+Q*j
                X=stationary(ri,rj);Y=(X+u)%N
                dlx=logdiv(X*ix%N,2*h-1)*einv%(N//p)
                dly=logdiv(Y*iy%N,2*h-1)*einv%(N//p)
                actual=(v*(X-x)+p*(ri*dly-rj*dlx))%N
                expected=p**(2*q)*(-(ai*i-aj*j)**2*pow(2*K,-1,L)%L)
                check((X-x)%p**q==0,'root coarsening')
                check(actual==expected,(h,c,res,port,i,j,actual,expected))
                ncheck+=1
check(ncheck==3150,ncheck)
print(f'{ncheck} exact modular saddle-phase checks, 6 literal rails, (h,c)=(3,1),(4,1),(6,2), all pass')
