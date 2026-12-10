#!/usr/bin/env python3
"""Exact proof guards and optional small fixed-kick matrix/jet check.
No large Pell fibre is diagonalized. No fixed-coupling asymptotic claim.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import argparse,hashlib,json
def need(z):
    if not z:raise ArithmeticError("response certificate failure")
def raw():
    r={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
    out={}
    for k in range(-9,10):
        for l in (-1,0,1):
            if l:a,b=-3*r.get(k,0),-4*l*r.get(k,0)
            else:a,b=2000*(abs(k)==7)+100*r.get(k,0)-400*(k==0),-5*(r.get(k-1,0)-r.get(k+1,0))
            if a or b:out[k,l]=Q(a,4000),Q(b,4000)
    return out
def pell(n):
    x,y=1,0
    for _ in range(n):x,y=x+2*y,x+y
    return x
def cube_root(n):
    lo,hi=0,1
    while hi**3<=n:hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if m**3<=n:lo=m
        else:hi=m
    need(lo**3<=n<(lo+1)**3)
    return lo
def exact():
    c=raw();need(len(c)==32)
    T=lambda n:(3*n[0]+2*n[1],4*n[0]+3*n[1])
    Ti=lambda n:(3*n[0]-2*n[1],-4*n[0]+3*n[1])
    q={}
    for n,(a,b) in c.items():
        orb=[m for m in [n,T(n),Ti(n)] if m in c]
        q[n]=sum(a*c[m][0]+b*c[m][1] for m in orb);need(q[n]>0)
    kcoeff=sum(z*(6*k*k+3*l*l-8*k*l) for (k,l),z in q.items())/16
    need(kcoeff==Q(29967903,4000000))
    need(104 < Q(3141,1000)**2*Q(1414,1000)*kcoeff and Q(355,113)**2*Q(1415,1000)*kcoeff<105)
    need(Q(29967903,2000000)/2==kcoeff)
    need((2*Q(355,113))**4*4*10**4/24<3*10**6)
    need(Q(1025*13,48)<278 and Q(278*1650797,2*4000000)<58)
    tau=Q(1,10**80);mu=1-106*tau*tau;rows=[]
    for r in range(23,106,2):
        N=pell(r)
        P=Q(3*10**6,N*N)+Q(70000*r,N)+1112*r*r*N*tau+116*N*N*tau+Q(240*r,N*5**200)/tau
        t=2*N*N*tau*(Q(65,100*isqrt(r))+2*r*N*tau)
        need(P<71 and t<Q(8,100))
        lower=2*(104-P-(105+P)*t)
        need(lower>36 and 36*(1-Q(40*r,N))>35)
        need(4*N*N*tau<3 and Q(11,4)**3<21)
        need(21*(1+1/mu)<50)
        need(Q(21)/mu*((48**2*N*tau+2050)/4+106*N*tau)<24000)
        need(50*24000==1200000)
        off=Q(3600000*r*r,N**3*cube_root(N))/tau
        encl=2/mu*(P+(105+P)*t)+210*(1/mu-1)+(2*N*tau**2/r)*(105+P)**2/mu**2
        fullerr=2*(1+Q(40*r,N))*encl+Q(210*150*r,N)+off
        div=[d for d in range(1,r) if r%d==0]
        Sr=sum(Q(pell(d)**2,d) for d in div)
        S1=sum(Q(pell(d)**2,d) for d in div if d in (1,3))
        need(all(pell(d)>=41 for d in div if d>=5))
        need(all(N%pell(d)==0 for d in div))
        off_refined=23000*r**3*S1/(N**5*tau)+Q(7000000*r**2,N*N)*Sr
        if r>=49:need(off_refined<1)
        if r==47:need(off_refined<9 and lower*(1-Q(40*r,N))>200)
        if r>=73:need((3600000*r*r)**3<N**10*tau**3 and off<1 and 35-off>34)
        if r==83:need(fullerr<Q(8,10**15))
        if r==95:need(fullerr<Q(1,10**5))
        if r==105:need(Q(3*10**6,N*N)+(2050*r+20000)*r*N*tau<Q(2,10**33))
        rows.append(dict(r=r,N=str(N),resonant_intensity_lower=float(lower),
                         full_scaled_off_upper=float(off),selection_rule_scaled_off_upper=float(off_refined),full_scaled_coefficient_error_upper=float(fullerr)))
    return dict(exact_K_over_pi2_sqrt2=str(kcoeff),rows=rows,
                literal_full_signed_positive_intervals=list(range(47,106,2)),
                coarse_guard_positive_intervals=list(range(73,106,2)),
                normalization="same W and same discrete background; strict full window",
                details="all analytic predicates use exact rational arithmetic; floats are post-check displays")
def matrix():
    import mpmath as mp
    mp.mp.dps=211
    tau=mp.mpf('1e-80');c=raw();q=lambda z:mp.mpf(z.numerator)/z.denominator
    e=lambda z:mp.exp(2j*mp.pi*z)
    sqrt2=mp.sqrt(2);la=3+2*sqrt2;V=mp.pi**2*(mp.mpf(7)/500000+mp.mpf(29967903)*sqrt2/2000000)
    # This scalar is within 1e-31*tau^2 of the actual mu by the
    # independently certified original edge normalization.
    mu=1-V*tau*tau/2;out=[]
    for N,ms in ((3,(4,5)),(5,(6,8)),(7,(9,10,12))):
        rt=[e(mp.mpf(j)/N) for j in range(N)];i8=pow(8,-1,N);i2=pow(2,-1,N)
        M=mp.matrix(N);tr=lambda X:sum(X[j,j] for j in range(N))
        for x in range(N):
            for y in range(N):M[x,y]=rt[-i8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N)
        def A(d):
            H=mp.matrix(N)
            for (k,l),(a,b) in c.items():
                z=(q(a)+1j*q(b))*e((k*d[0]+l*d[1])/N)
                for x in range(N):H[x,(x+l)%N]+=z*rt[k*(x+i2*l)%N]
            return H
        u=(mp.mpf('.5'),-1/(2*sqrt2));s=(-1/(2*la),-1/(2*sqrt2*la))
        for m in ms:
            jets=[];full=[]
            for sign in (0,-1,1):
                X,Y,Z,W=mp.eye(N),mp.matrix(N),mp.matrix(N),mp.eye(N)
                for l in range(m):
                    d=tuple(sign*(la**-l*p+la**-(m-1-l)*q_)/(1-la**-m) for p,q_ in zip(u,s))
                    H=1j*N*A(d);HM=H*M
                    X,Y,Z=X*M,Y*M+X*HM,Z*M+Y*HM+X*H*HM/2
                    W=W*mp.expm(tau*H)*M
                jets.append(list(map(tr,(X,Y,Z))));full.append(tr(W))
            a,b0,c0=jets[0];b=(jets[1][1]+jets[2][1])/2;c2=(jets[1][2]+jets[2][2])/2
            y=(full[1]+full[2])/2
            p1=2*mp.re(mp.conj(a)*(b-b0))
            p2=abs(b)**2-abs(b0)**2+2*mp.re(mp.conj(a)*(c2-c0))+V*abs(a)**2
            # Exact finite original Hessian and orientation in the susceptibility.
            h=mp.matrix(N);G=A((0,0))
            for l in range(m):
                d=tuple((la**-l*p+la**-(m-1-l)*q_)/(1-la**-m) for p,q_ in zip(u,s))
                h-=N**2*((A(d)+A(tuple(-v for v in d)))/2-G)
            plin=2*mp.im(mp.conj(a)*tr(h*M**m))/N
            need(abs(plin-p1)<mp.mpf('1e-185'))
            if N==7:
                period_sum=sum(mp.im(mp.conj(tr(M**j))*tr(h*M**j)) for j in range(3))
                need(abs(period_sum)<mp.mpf('1e-185'))
            actual=(abs(y/mu)**2-abs(full[0])**2-tau*p1)/tau**2
            need(abs(actual-p2)<mp.mpf('1e-42'))
            out.append(dict(N=N,m=m,linear_coefficient=mp.nstr(p1,12),second_coefficient=mp.nstr(p2,12),
               actual_after_linear_subtraction_div_tau2=mp.nstr(actual,12)))
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('--matrix',action='store_true');opt=p.parse_args()
    ans=exact()
    if opt.matrix:ans['finite_physical_readouts']=matrix()
    ans['self_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(ans,sort_keys=True))
