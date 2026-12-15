#!/usr/bin/env python3
"""Finite reflected-relative-deck proof guards; no large-N inference."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from collections import defaultdict

import mpmath as mp
from replay_native_pinned_cayley_pair_probe import native


def req(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def plus(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def sub(a,b): return plus(a,neg(b))
def scale(a,m): return a[0]*m,a[1]*m
def R(a,e): return e*a[0],-e*a[1]
def rot(a): return 3*a[0]+2*a[1],4*a[0]+3*a[1]
def center(a,n): return tuple((x+n//2)%n-n//2 for x in a)
def omega(a,b): return a[1]*b[0]-a[0]*b[1]


def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def negq(a): return -a[0],-a[1]
def sign(a):
    x,y=a
    if not x or not y or (x>0)==(y>0):
        v=x or y
        return (v>0)-(v<0)
    return ((x>0)-(x<0))*((x*x>2*y*y)-(x*x<2*y*y))
def aq(a): return a if sign(a)>=0 else negq(a)
def le(a,b): return sign(add(a,negq(b)))<=0
def uq(v): return v[0],Q(v[1],2)
def sq(v): return v[0],Q(-v[1],2)
def rq(v): return abs(v[0]),Q(abs(v[1]),2)
def powq(a,k):
    b=1,0
    while k:
        if k%2: b=mul(b,a)
        a=mul(a,a); k//=2
    return b


def ln_bounds(x,n):
    t=(x-1)/(x+1)
    req(0<=t<1,"log input")
    total=2*sum(t**(2*k+1)/(2*k+1) for k in range(n))
    return total, total+2*t**(2*n+1)/((2*n+1)*(1-t*t))


def exp_lo(x,n):
    return sum(x**j/factorial(j) for j in range(n))


def constants():
    sl,sh=Q(1414213562373095048,10**18),Q(1414213562373095050,10**18)
    req(sl**2<2<sh**2,"sqrt2 enclosure")
    # log(700)=9 log2+log(175/128); reduces log expansion arguments.
    log2lo,log2hi=ln_bounds(Q(2),45)
    lo,hi=ln_bounds(Q(5,4),45)
    lg10=3*log2lo+lo
    req(lg10>Q("2.30258") and 3*log2hi+hi<Q("2.30259"),"log10 enclosure")
    _,lg=ln_bounds(Q(175,128),45)
    lg700=9*log2hi+lg
    req(lg700<Q("6.56"),"log700 enclosure")
    lamlo, lamhi=3+2*sl,3+2*sh
    ll=2*log2lo+ln_bounds(lamlo/4,45)[0]
    lh=2*log2hi+ln_bounds(lamhi/4,45)[1]
    req(Q("1.76274")<ll<lh<Q("1.76275"),"log lambda enclosure")
    b=Q(16,5)
    delta=lg700-80*lg10+18*b
    ex1=delta-b*(2*sl+8)
    req(ex1<Q("-154.69") and 2*delta<-240,"four-step perturbations")
    req(b*48==Q("153.6") and exp_lo(Q("1.6"),8)>4 and
        exp_lo(Q("2.69"),9)>12 and exp_lo(Q(88),3)>1000 and
        Q(1,4)+Q(4,12)+Q(11,1000)<1,"four-step absolute bound")
    kuhi=Q(9,2)*(sh-1)
    main=Q("1.71")+2*b*kuhi/100-76*(1-Q("1.71")/ll)
    near=Q("1.71")-Q(3,4)*lg10
    far=2*Q("1.71")-4
    req(main<Q("-.44") and near<Q("-.0169") and far<Q("-.57"),"exponent margins")
    req(75*lg10/50>3 and 104*2*100*3<10**5,"factorial tail")
    print("rational exponent upper",float(main),float(near),float(far),
          "four-step one-delta exponent",float(ex1))
    return ll,lh,lg10


def modes():
    out = defaultdict(lambda:(0,0))
    def put(k,p,a,b): out[k,p]=plus(out[k,p],(a,b))
    for k,a in ((-7,-1),(0,2),(7,-1)):
        for l,b in ((-1,1),(0,2),(1,1)):
            for q,p,r,t in ((0,0,100,0),(1,0,0,-5),(-1,0,0,5),
                            (0,-1,-3,4),(0,1,-3,-4)):
                put(k+l+q,p,a*b*r,a*b*t)
    put(7,0,2000,0);put(-7,0,2000,0);put(0,0,-400,0)
    out={v:scale(c,(-1)**((v[0]*v[1])%2)) for v,c in out.items() if c!=(0,0)}
    req(len(out)==32 and all(le(rq(c),(9,0)) for c in out),"ordinary symbol support")
    return out


def path(start,words,n,modes):
    v=start
    out=[v]
    for ins in words:
        v=rot(v)
        for c in ins:
            req(c in modes and omega(c,v)%n,"genuine nonzero kick word")
            v=plus(v,c)
        out.append(v)
    return out


def parity(a,w,n):
    return (-1)**((a[0]*w[1]+a[1]*w[0]+n*w[0]*w[1])%2)


def aliases(x,y,e,n):
    a=center(x,n)
    req(center(y,n)==R(a,e),"paired finite labels")
    w=tuple(z//n for z in sub(x,a))
    d=tuple(z//n for z in sub(y,R(x,e)))
    z=plus(R(w,e),d)
    req(plus(a,scale(w,n))==x and plus(R(a,e),scale(z,n))==y,
        "relative winding lift")
    p=parity(a,w,n)*parity(R(a,e),z,n)
    # Product directly in original ordinary midpoint phases and in
    # reduced phases. Negative winding and both R signs are allowed.
    for i,k in ((0,0),(0,1),(n-1,n-1),(n//2,4)):
        phase=x[0]*(2*i+x[1])-y[0]*(2*k+y[1])
        repr_phase=a[0]*(2*i+a[1])-R(a,e)[0]*(2*k+R(a,e)[1])
        req((phase-repr_phase)%(2*n)==(0 if p==1 else n),"relative alias phase")
    if all(t%2==0 for t in d):
        req(p==1,"even-d reflection sign")
    return w,d,p


def modular_order(n,j):
    x,y=(1,0),(0,1)
    for _ in range(j):
        x=center(rot(x),n)
        y=center(rot(y),n)
    return x==(1,0) and y==(0,1)


def paired_caps(ll,lh,modes):
    n,j,tail=343,300,147
    J=(j+99)//100
    req(modular_order(n,tail),"bare suffix returns mod N")
    # For q=292, enclose log(2+2exp(1.71j)+2K_s J)
    # between 1.71 j and 1.71 j+1. D>exp(513)>100 here.
    q=292
    req((q-1)*lh<Q("1.71")*j and q*ll>Q("1.71")*j+1,"ceiling of cutoff")
    k=j-q
    ku=(1-Q(9,2)*J,Q(9,2)*J)
    ks=(1+Q(9,2)*J,Q(9,2)*J)
    crossings=phases=0
    for p,e,tail_case in product((1,-1),(1,-1),(0,1)):
        b=(0,p)
        b2=R(b,e)
        ins=(scale((-1,-1),p),)*2
        ins2=(scale((-1,-1),b2[1]),)*2
        t=tail*tail_case
        first=[ins]*(j-t)+[()]*t
        second=[ins2]*(j-t)+[()]*t
        u,v=path(b,first,n,modes),path(b2,second,n,modes)
        w,d,_=aliases(u[-1],v[-1],e,n)
        crossings+=int(w!=(0,0) and d!=(0,0))
        phases+=4
        req(max(map(len,first+second))<=J,"retained Taylor degree")
        req(le(rq(b),ku) and le(rq(b2),ku)
            and all(le(aq(uq(r[k])),ku) and le(aq(sq(r[k])),ks) for r in (u,v)),
            "paired P_in, P_out caps")
        # Certify retained r(Nd) <= exp(1.71 j) without approximate exp.
        # Each bare suffix satisfies r(lambda^tail b) <= lambda^tail r(b).
        req(Q(t)*lh+1 <Q("1.71")*j,"strict retained relative deck")
        req(le(rq(scale(d,n)),mul((2,0),powq((3,2),t))),"two-arm endpoint bound")
    req(crossings==4,"true retained wrapping fixtures")
    # Sample independent exact aliases, including odd d and negative phases.
    signs=set()
    for e,a,w,d in product((1,-1),((1,-2),(-2,1)),((0,0),(2,-3),(-1,-2)),
                           ((2,-4),(1,0),(0,1),(-1,3))):
        x=plus(a,scale(w,n))
        y=plus(R(x,e),scale(d,n))
        ww,dd,pp=aliases(x,y,e,n)
        req((w,d)==(ww,dd),"round trip")
        signs.add(pp);phases+=4
    req(signs=={-1,1},"alias fixtures cover signs")
    print("physical-support paired paths 8; nonzero w,d",crossings,
          "exact relative endpoint phase tests",phases)


def slabs():
    n,J=9,1
    counts=[]
    dmax=34
    ds=[(q,p) for q,p in product(range(-dmax,dmax+1),range(-2*dmax,2*dmax+1))
        if le(rq((q,p)),(dmax,0))]
    req(all(abs(q)<dmax+1 and abs(p)<2*dmax for q,p in ds),"disk enumeration")
    req(len(ds)<=8*(1+dmax)**2,"lattice disk bound")
    # Toy geometry (finite, not using the asymptotic cutoff). The wedge
    # radius in lattice units is dmax. One endpoint slab has half-width
    # width/N; count from either end via exact quadratic comparisons.
    width=11
    for e,z in product((1,-1),((0,1),(-9,33),(28,11),(30,148),(590,-189))):
        for direction in (0,1):
            count=0
            for d in ds:
                nd=scale(d,n)
                other=plus(R(z,e),nd) if direction==0 else R(sub(z,nd),e)
                key=sq(other)
                count+=le(aq(key),(width,0))
            req(count<=4*(1+dmax)*(1+Q(width,n)),"slab packing",e,z,direction)
            counts.append(count)
    # For each offset the far region is the translated complement of a
    # square in (u,s). Enumerate nested shell counts in a box containing
    # that translated square. The same unit-cell packing works off-origin.
    shell_checks=far=0
    for e,d in product((1,-1),((0,0),(1,-3),(-7,10))):
        nd=scale(d,n)
        c=-e*2*nd[0], e*nd[1]
        radii=(2,7,20,60)
        # Work in doubled coordinates, so all signs are integer checks.
        scope=2*(abs(nd[0])+abs(nd[1])+max(radii)+1)
        tally=[0]*len(radii)
        for q,p in product(range(-scope,scope+1),repeat=2):
            s=aq((2*q,-p))
            if not le(s,(2*max(radii),0)):
                continue
            u=aq((2*q-c[0],p-c[1]))
            for i,h in enumerate(radii):
                tally[i]+=le(u,(2*h,0)) and le(s,(2*h,0))
        for h,num in zip(radii,tally):
            req(num<=4*(1+h)**2,"off-origin shell packing")
            shell_checks+=1
    # K=floor(R_x/50) and K_s<11. The opposite-arm growth alone is
    # insufficient; impossibility is at the stable-heavy endpoint.
    for r in (201,299,301,410,789,2493,9002):
        K=r//50
        req(K>=J and 11*K+1<r and Q(K+1)>=Q(r,50),"far truncation")
        far+=1
    print("exact disk",len(ds),"slabs",len(counts),"slab min/max", min(counts),
          max(counts),"translated shell counts",shell_checks,"far cutoffs",far)


def bare_scope(ll,lh,lg10):
    samples=0
    for a in range(2,7):
        n=7**a
        j=6*n//7
        req(modular_order(n,j),"T^j=I finite",n)
        # r(b)>=1/sqrt2>1/2, and lambda^j-lambda^-j>lambda^j/2.
        # lambda^j/4 > exp(1.71j) is certified by log4<1.4.
        req((ll-Q("1.71"))*j>Q("1.4"),"bare return outside radius",n)
        ab=powq((3,2),j)
        delta=(0,2*ab[1])
        for b,e in product(((1,0),(0,1),(1,-2),(n//2,n//2-1)),(1,-1)):
            aa,bb=ab
            x,y=[(aa*q+bb*p,2*bb*q+aa*p) for q,p in (b,R(b,e))]
            w,d,_=aliases(x,y,e,n)
            req(le(rq(scale(d,n)),mul(delta,rq(b))) and
                le(mul(delta,rq(b)),rq(scale(d,n))),"bare exact reflected displacement")
            samples+=1
    print("bare 7-power clocks n=2..6: exact far reflected offsets",samples)


def numeric(n,modes):
    tau=mp.mpf("1e-80")
    K,M=native(n,tau)
    U=K*M
    I=list(product(range(-n//2+1,n//2+1),repeat=2))
    root=[mp.exp(mp.pi*mp.j*k/n) for k in range(2*n)]
    def weyl(A,a,b):
        q,p=a; k,c=b
        return mp.fsum(root[(k*(2*y+c)-q*(2*x+p))%(2*n)]*A[x,y]
                       *mp.conj(A[(x+p)%n,(y+c)%n])
                       for x,y in product(range(n),repeat=2))/n
    err=mp.mpf(0)
    for j in ((n+1)//2, n):
        A=U**j
        intens={ (q,p): abs(mp.fsum(root[-q*(2*x+p)%(2*n)]*A[x,(x+p)%n]
                         for x in range(n))/n)**2 for q,p in I }
        diag={a:weyl(A,a,a) for a in I}
        for e in (1,-1):
            tr=mp.fsum(diag[a]*mp.conj(diag[R(a,e)]) for a in I)
            corr=n*n*mp.fsum(v*intens[neg(R(a,e))] for a,v in intens.items())
            err=max(err,abs(tr-corr))
        # Additional independent single-copy character check.
        for a in I:
            cha=mp.fsum(v*root[(2*omega(b,a))%(2*n)] for b,v in intens.items())
            err=max(err,abs(cha-diag[a]))
    req(err<mp.mpf("1e-200"),"Weyl character intensity",n,err)
    print("literal intensity N",n,"clocks",((n+1)//2,n),"both reflections max",
          mp.nstr(err,6),flush=True)

    if n==5:
        def col(b):
            start=rot(b)
            terms={start:mp.mpf(1)}
            def gen(c,v):
                r,i=modes[c]
                return -2*n*mp.mpc(r,i)*mp.sin(mp.pi*(omega(c,v)%(2*n))/n)/4000
            for c in modes:
                u=plus(start,c)
                w=tau*gen(c,start)
                if omega(c,start)%n:
                    terms[u]=terms.get(u,0)+w
                    for d in modes:
                        if omega(d,u)%n:
                            v=plus(u,d)
                            terms[v]=terms.get(v,0)+w*(tau/2)*gen(d,u)
            return terms
        maxerr=mp.mpf(0)
        vals=0
        for b,e in product(((0,1),(1,1),(-1,-1),(2,0)),(1,-1)):
            cols=col(b),col(R(b,e))
            grouped=defaultdict(list)
            for y,v in cols[1].items():
                grouped[center(y,n)].append((y,v))
            decks=defaultdict(lambda:mp.mpc(0))
            for x,vx in cols[0].items():
                a=center(x,n)
                for y,vy in grouped[R(a,e)]:
                    _,d,p=aliases(x,y,e,n)
                    decks[a,d]+=p*vx*mp.conj(vy)
            for a in I:
                got=mp.fsum(v for (a0,d),v in decks.items() if a0==a)
                want=weyl(U,a,b)*mp.conj(weyl(U,R(a,e),R(b,e)))
                maxerr=max(maxerr,abs(got-want))
            vals+=len(decks)
        req(vals>0 and maxerr<mp.mpf("1e-230"),"literal degree two alias products",maxerr)
        print("literal N 5 one-step degree-two arm aliases",vals,"deck/label slots",
              "compared with full native product, maximum error",mp.nstr(maxerr,5))


def main():
    mp.mp.dps=260
    ll,lh,lg10=constants()
    data=modes()
    paired_caps(ll,lh,data)
    slabs()
    bare_scope(ll,lh,lg10)
    for n in (3,5,7,9):
        numeric(n,data)
    print("PASS: finite lattice/algebra and numerical identities only; no asymptotic inference.")


if __name__=="__main__":
    main()
