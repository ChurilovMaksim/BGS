"""Exact native Fourier grouping and certified full-band endpoint coefficient."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial


def require(x):
    if not x:
        raise ArithmeticError("bare canonical curvature replay")


def add(d,k,a,b):
    x,y=d[k]
    d[k]=x+a,y+b


def fixed_symbol():
    R={0:4}
    for k,v in ((1,2),(6,-1),(7,-2),(8,-1)):
        R[k]=R[-k]=v
    D={}
    for k in range(-9,10):
        for l in (-1,0,1):
            if l==0:
                re=2000*(abs(k)==7)+100*R.get(k,0)-400*(k==0)
                im=5*(R.get(k+1,0)-R.get(k-1,0))
            else:
                re=-3*R.get(k,0)
                im=-4*l*R.get(k,0)
            if (re,im)!=(0,0):
                D[k,l]=re,im
    require(len(D)==32 and (0,0) not in D)
    return D


def L(x,y):
    return 3*x+2*y,4*x+3*y


def bcoeff(e,q):
    # L=3+2J and J^2=2 in this representation.
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+2*y*v)%(q*q),(x*v+y*u)%(q*q)
    a=(1,0)
    b=(3,2)
    while e:
        if e%2:
            a=mul(a,b)
        e//=2
        b=mul(b,b)
    require(a[1]%q==0)
    return a[1]//q


def arctan_bounds(d):
    x=F(1,d)
    lo=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(24))
    return lo,lo+x**49/49


def cosine_numerators(q,P):
    vals=[]
    for i in range(q//2+1):
        x=2*P*i/q
        t=F(1)
        s=t
        for j in range(1,21):
            t=-t*x*x/((2*j-1)*2*j)
            s+=t
        vals.append(s*10**12//1)
    return [vals[min(j,q-j)] for j in range(q)]


def shell(q,beta,nqs,P):
    c=cosine_numerators(q,P)
    inv2=pow(2,-1,q)
    f=[sum(v*c[(beta*Q*inv2*j)%q] for Q,v in nqs.items()) for j in range(q)]
    S=W=0
    for r0 in range(q):
        if r0%41==0:
            continue
        inv=pow(r0,-1,q)
        A=B=0
        for h in range(q):
            a=f[(h*(h-r0)*inv)%q]
            A+=a
            if h<r0:
                B+=a
        for j0 in range(10,15):
            r=j0*q+r0
            u=max(0,41*q-2*abs(10*r-123*q))
            J=80*r*u*u
            S+=J*(j0*A+B)
            W+=J*r
    d=q*q*(41*q)**3*10**12
    return F(-2*S,d*16000000),F(4*W*sum(nqs.values()),d*16000000)


def main():
    D=fixed_symbol()
    by_norm=defaultdict(lambda:(0,0))
    by_orbit=defaultdict(lambda:(0,0))
    entries=defaultdict(list)
    for (x,y),(a,b) in D.items():
        Q=y*y-2*x*x
        require(Q%41!=0)
        t=(x,y)
        orb=[]
        for _ in range(5):
            orb.append((t[0]%41,t[1]%41))
            t=L(*t)
        require((t[0]%41,t[1]%41)==orb[0])
        key=(Q,min(orb))
        add(by_norm,Q,a,b)
        add(by_orbit,key,a,b)
        entries[key].append((x,y))
    require(sorted(sorted(v) for v in entries.values() if len(v)>1)==
            [[(-1,-1),(-1,1)],[(1,-1),(1,1)]])
    rhoQ=defaultdict(int)
    for (Q,_),(a,b) in by_orbit.items():
        rhoQ[Q]+=a*a+b*b
    require([rhoQ[k] for k in sorted(rhoQ)]==
            [50,20200,100,6480000,400,20200,100,50,200,80800,288,800])
    gamma=F(sum(a*a+b*b for a,b in by_norm.values()),16000000)
    rho=F(sum(rhoQ.values()),16000000)
    require(gamma==F(13202016,16000000) and rho==F(6603188,16000000))
    P=F(3141592653589793238462643383279,10**30)
    B=P+F(1,10**30)
    l5,u5=arctan_bounds(5)
    l239,u239=arctan_bounds(239)
    require(P<16*l5-4*u239<16*u5-4*l239<B)
    require(B**41/factorial(41)+F(1,10**30)<F(1,10**12))
    require((bcoeff(5,41),bcoeff(5*41,1681))==(17,58))
    a1,e1=shell(41,17,rhoQ,P)
    a2,e2=shell(1681,58,rhoQ,P)
    lo1,hi1=F(-8232171,10**6),F(-8232169,10**6)
    lo2,hi2=F(99,10**6),F(100,10**6)
    require(lo1<a1-e1<=a1+e1<hi1)
    require(lo2<a2-e2<=a2+e2<hi2)
    c=F(5,41)
    r=F(5,32)
    require(r*r*41>1)
    # e^(15/4)>41 by a finite positive exponential sum, so log 41<15/4.
    require(sum(F(15,4)**j/factorial(j) for j in range(19))>41)
    tail=2/c*rho*52*((1+F(4,41))*r**3/(1-r)+
          F(15,41)*(3*r**3/(1-r)+r**4/(1-r)**2))
    require(tail<F(3600703,10**6))
    L1=F(134572000,2825761)
    require(L1==sum((c*k)**2*16*(1-4*abs(c*k-F(3,2)))**2
                    for k in range(11,15)))
    base=F(8,5)*gamma*F(361,60)-2/c*rho*L1
    require(F(-326218,1000)<base+lo1+lo2-tail)
    require(base+hi1+hi2+tail<F(-319014,1000))
    print("Native Fourier norm and Cartan mass: 32 exact entries, 12 norm classes")
    print("Two nonscalar shells and convergent tail: exact enclosure (-326.218, -319.014)")


if __name__=="__main__":
    main()
