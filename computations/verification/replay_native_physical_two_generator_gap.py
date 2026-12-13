"""Finite exact guards for E1-E10, not a numerical spectral-gap extrapolation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def require(ok):
    if not ok:
        raise ArithmeticError("physical two-generator gap replay failed")


def add(v,w):
    return v[0]+w[0],v[1]+w[1]


def mul(c,v):
    return c*v[0],c*v[1]


def omega(v,w):
    return v[1]*w[0]-v[0]*w[1]


def S(w):
    x,y=w
    return 3*x+4*y,2*x+3*y


def Sinv(w):
    x,y=w
    return 3*x-4*y,-2*x+3*y


def literal():
    # Physical midpoint-corrected symbol; real and imaginary entries exact.
    a={}
    def plus(k,z):
        a[k]=add(a.get(k,(0,0)),z)
    for k in (-7,7):
        plus((k,0),(F(1,2),0))
    plus((0,0),(-F(1,10),0))
    r=Counter()
    for i,x in [(0,1),(7,-F(1,2)),(-7,-F(1,2))]:
        for j,y in [(0,1),(1,F(1,2)),(-1,F(1,2))]:
            r[i+j]+=x*y
    for i,x in r.items():
        plus((i,0),(F(x,10),0))
        for s in (-1,1):
            plus((i+s,0),(0,-s*F(x,200)))
            plus((i,s),mul((1-2*(i%2))*F(x,1000),(-3,-4*s)))
    return {k:z for k,z in a.items() if z!=(0,0)}


q=151
w=(156,187)
a=(873,1216)
modes=((1,0),(0,1),(1,1))


def L(k):
    return w[0]*k[0]-w[1]*k[1]


def source_and_filter(c):
    g=literal()
    require(len(g)==32 and all(abs(x)+abs(y)<=9 and abs(y)<=1 for x,y in g))
    require(sum(abs(x)+abs(y) for x,y in g.values())<2)
    require(g[1,0]==(F(1,20),-F(1,200)))
    require(g[0,1]==(-F(3,1000),-F(4,1000)))
    require(g[1,1]==(F(3,2000),F(4,2000)))
    require(all(x*x+y*y>=F(1,400)**2 for x,y in (g[k] for k in modes)))
    require(S(w)==(a[1],a[0]))
    require(Sinv(w)==add(mul(95,w),mul(-q,(100,116))))
    require(all((x-62*y)%q==0 for x,y in zip(S(w),w)))
    require((62*95)%q==1)
    require(w[0]**2-2*w[1]**2==-2*q*q)
    require(all(gcd(t,q)==1 for t in range(1,q)))
    require(all(6*abs(omega(k,a))>400 for k in modes[:2]))
    for t in range(1,q):
        residues={(t*L(l))%q for l in g}
        require(0 not in residues and len(residues)==32)
        for u,l in product(modes,g):
            b=(t*(L(l)-L(u)))%q
            require((b==0)==(u==l))
            require(gcd(q,b)==(q if u==l else 1))
            c["translated_mode_filters"]+=1
    return tuple(g)


def bare_phase(x,y):
    # Numerator in the physical kernel, with denominator 8.
    return -3*x*x+2*x*y-3*y*y


def label_checks(support,c):
    for N in sorted(set(range(3,1002,2))|{7**n for n in range(1,16)}):
        if gcd(N,q)!=1:
            continue
        v=tuple((x*pow(q,-1,N))%N for x in w)
        t=(-pow(N,-1,q))%q
        require(all((q*x-y)%N==0 for x,y in zip(v,w)))
        require(all((x-95*y+z)%N==0 for x,y,z in zip(Sinv(v),v,(100,116))))
        for k in support:
            n=v[0]*k[0]-v[1]*k[1]
            require((q*n-t*L(k)*N-L(k))%(q*N)==0)
            for h in (1,2,75,150):
                require((h*q*n-h*t*L(k)*N-h*L(k))%(q*N)==0)
                c["character_phases"]+=1
        for s,b in (w,v,Sinv(v)):
            X,Y=S((s,b))
            for x,y in product((0,1,N-1,N//2),repeat=2):
                lhs=bare_phase(x,y-s)+8*b*y-4*b*s
                rhs=bare_phase(x+X,y)+8*Y*x+4*Y*X
                require(lhs==rhs)
                c["metaplectic_phases"]+=1
    d=3
    for n in range(1,16):
        N=7**n
        if n>1:
            d,=(d+i*(N//7) for i in range(7) if ((d+i*(N//7))**2-2)%N==0)
        u=3+2*d
        x=(187+156*pow(d,-1,N))*pow(q,-1,N)%N
        y=(187-156*pow(d,-1,N))*pow(q,-1,N)%N
        require(x%7==2 and x*y%N==1 and pow(u,3*7**(n-1),N)==1)
        j=1
        for s in range(1,n):
            j,=(j+i*3*7**(s-1) for i in range(7)
                if pow(u,j+i*3*7**(s-1),7**(s+1))==x%7**(s+1))
        require(pow(u,j,N)==x and pow(u,-j,N)==y)
        c["seven_tower_orbits"]+=1


def angular(k,i):
    x,y=k
    r=x*x+y*y
    if not r:
        return F(0)
    return F((-(2*x*y+x*x-y*y),2*x*y-x*x+y*y,x*x-y*y)[i],2*r)


def formal_commutators(support,c):
    # d_l(k)/(iN) = z^[l,k]-z^(-[l,k]), z=e(1/(2N)).
    # Compare Laurent coefficients formally, before specializing N.
    def term(out,scale,l,k,m,v):
        x,y=omega(l,k),omega(m,v)
        for i,j in ((1,1),(-1,-1),(1,-1),(-1,1)):
            out[i*x+j*y]+=scale*(i*j)
    def comm(out,coef,l,k,m,v,i,neg_u):
        term(out,coef*angular(add(k,l),i),l,k,m,v)
        term(out,-coef*angular(k,i),l,add(k,neg_u),m,v)
    for i,u in enumerate(modes):
        neg_u=mul(-1,u)
        for l,m in product(support,repeat=2):
            for k in ((0,0),(1,0),(-1,-1),(-7,1),(81,-77),(12345,67890)):
                lhs=Counter()
                r,s=add(k,l),add(k,m)
                term(lhs,angular(add(s,l),i),l,s,m,k)
                term(lhs,-angular(s,i),l,add(s,neg_u),m,k)
                term(lhs,-angular(r,i),m,add(r,neg_u),l,k)
                term(lhs,angular(k,i),m,add(r,neg_u),l,add(k,neg_u))
                rhs=Counter()
                comm(rhs,1,l,s,m,k,i,neg_u)
                comm(rhs,-1,l,k,m,k,i,neg_u)
                comm(rhs,1,l,k,m,k,i,neg_u)
                comm(rhs,-1,l,k,m,add(r,neg_u),i,neg_u)
                require(lhs==rhs)
                c["formal_double_commutators"]+=1
    for x,y in product(range(-200,201),repeat=2):
        r=x*x+y*y
        if not r:
            continue
        co=x*x-y*y
        si=2*x*y
        require(y*y*(-co+si)+x*x*(co+si)-(y-x)**2*si==r*r)
        c["angular_identities"]+=1


def twist_and_filter(support,c):
    d=S((100,116))
    require(d==(764,548))
    def kap(k):
        return d[0]*k[0]-d[1]*k[1]
    require(add(w,mul(q,d))==mul(95,S(w)))
    # Exact inverse twist: M^-1 T_{-(v+d)} M = T_{-95v}.
    # A and [A,D_l] shift by -u and l-u, respectively. Test the
    # phase produced by D^h (...) D^{-h} on every Fourier column.
    for N in (7,55,343,100000001,7**10,7**15):
        v=mul(pow(q,-1,N),w)
        diff=add(Sinv(add(v,d)),mul(-95,v))
        require(all(x%N==0 for x in diff))
        t=(-pow(N,-1,q))%q
        for u,l in product(modes,support):
            j=add(l,mul(-1,u))
            chi=v[0]*l[0]-v[1]*l[1]
            rho=chi+kap(j)
            la=-kap(u)
            require(rho-la==(v[0]+d[0])*l[0]-(v[1]+d[1])*l[1])
            require((q*rho-t*L(l)*N-L(l)-q*kap(j))%(q*N)==0)
            for k in ((0,0),(1,0),(-97,53),(10**12,10**11)):
                require(chi+kap(add(k,j))-kap(k)==rho)
                require(kap(add(k,mul(-1,u)))-kap(k)==la)
                c["twist_shift_signs"]+=1
    require(156*(-249)-(-187)*(-280)==-4*q*q)
    require((3*156-4*187,2*156-3*187)==(-280,-249))


def finite_coercivity(c):
    winners=[]
    for x,y in product(range(-99,100),repeat=2):
        if not 0<x*x+y*y<10000:
            continue
        k=x,y
        value=sum((u[0]*y-u[1]*x)*(angular(add(k,u),i)-angular(k,i))
                  for i,u in enumerate(modes))
        require(value<=F(-2,5))
        if value==F(-2,5):
            winners.append(k)
        c["finite_angular_coercivity"]+=1
    require(c["finite_angular_coercivity"]==31396 and winners==[(1,1)])


def margins(c):
    tau=F(1,10**25)
    eps_over_tau=F(1,10**10)
    pi=F(1571,500)  # strict rational upper bound
    pi_low=F(3141,1000)
    N=10**8
    require(32*(2*pi*150*(F(187*9,151)+764*11)/N)**2 < F(46,100)**2)
    require(F(4,151)-2*pi*(F(187*2,151)+764*2)/N > F(1,50))
    require(2*pi*9<60)
    require(2*pi**2*9**2<1600)
    require(2*2*pi*9*2100 < 3*10**5)
    require(2100*2*3*10**5<10**10)
    require(2*2100*3*(3*10**5)**2<10**18)
    require(1+sum(a)+10**10*tau+10**18*tau**2<2200)
    require(2*10**18*2200+2*10**10*(10**10+10**18*tau)<10**24)
    require(F(4*873,200)>17)
    require(2*150+2*(q+2)==606)
    require(F(2*606)/(17-2*10**24*tau)<80)
    require(80*eps_over_tau<F(1,10**8))
    require(96*151+1<15000)
    require(3**2+4**2+2**2+3**2<49)
    require(F(1,4)+F(20,N)<F(1,2))
    require(8*30*F(1,4)**2==15 and 64*60*F(1,4)==960)
    require(2+F(15,4)<6)
    require(20+4*F(15,4)+F(960,16)+F(15,4)<100)
    require(2*60*42<6000)
    require(60*6*9*F(4,3)+60*2<6000)
    require(60*6*9*F(4,3)+60*100*9*F(4,3)**2+120*6<110000)
    require(1600*2<110000)
    require(9*110000*F(80,71)<2*10**6)
    require(2*10**6*(60+2)+6000*60*11<2*10**8)
    require(2*6000*60*91<2*10**8 and 4*2*10**8<10**9)
    require(2*400*50==40000)
    require(40000*(60000*eps_over_tau+10**9*tau)<F(1,4))
    rt=F(1415,1000)
    require(rt**2>2)
    require(10*(2+2*rt)*100/(100-rt)**2 < F(51,100))
    require(pi**3*rt**3/3<30 and 2*rt*3/(3-rt)<6)
    require(F(1,10)+rt/N<F(1,8))
    require((540+100*(18000+3))*F(49,8)<12*10**6)
    require(-4*pi_low/5+12*10**6*F(1,10**8)**2<-F(5,2))
    c["effective_margin_batches"]+=1


if __name__=="__main__":
    counts=Counter()
    support=source_and_filter(counts)
    label_checks(support,counts)
    formal_commutators(support,counts)
    twist_and_filter(support,counts)
    finite_coercivity(counts)
    margins(counts)
    print("PASS",dict(sorted(counts.items())))
