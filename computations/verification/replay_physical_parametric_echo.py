#!/usr/bin/env python3
"""Independent raw finite fixed-map echo, exact native g variance and Brownian clocks."""
from fractions import Fraction as Q
from itertools import product
import json


def ck(x,label):
    if not x:raise ArithmeticError(label)


def native():
    r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4)}
    src={}
    def add(k,l,x,y=Q(0)):
        a,b=src.get((k,l),(Q(0),Q(0)))
        src[k,l]=(a+x,b+y)
    add(7,0,Q(1,2));add(-7,0,Q(1,2));add(0,0,Q(-1,10))
    for k,c in r.items():
        add(k,0,c/10);add(k+1,0,0,-c/200);add(k-1,0,0,c/200)
        for l in (-1,1):
            t=c*(1 if k%2==0 else -1)/1000
            add(k,l,-3*t,-4*l*t)
    src={k:(x,y) for k,(x,y) in src.items() if x or y}
    ck((0,0) not in src and len(src)==32,'native zero mean and support')
    C=lambda p:(3*p[0]+2*p[1],4*p[0]+3*p[1])
    lag=[]; pairs=[]
    for j in range(10):
        total=Q(0);count=0
        for p,(x,y) in src.items():
            pp=p
            for _ in range(j):pp=C(pp)
            if pp in src:
                a,b=src[pp];total+=x*a+y*b;count+=1
                if j==1:pairs.append([p,pp,str(x*a+y*b)])
        lag.append(total)
    vv=lag[0]+2*sum(lag[1:])
    ck(lag[0]==Q(66033,160000) and lag[1]==Q(-7,2000000) and all(t==0 for t in lag[2:]) and vv==Q(1650797,4000000),'bare g Green Kubo')
    # Triangle bound for the complex polynomial in units |Re|+|Im|, stronger than l1<2.
    l1=sum(abs(x)+abs(y) for x,y in src.values());ck(l1<2,'native Wiener')
    tiny=Q(12,100)*10**22*Q(1,10**61)/(1-Q(1,10**61))
    ck(tiny<Q(13,10**41) and 100*(Q(2,10**8)+Q(2,10**6))<Q(3,10**4),'analytic pressure constants')
    # Independent Gaussian-integer anchored-time and sorted-gap cubic contractions.
    base={k:(int(x*4000),int(y*4000)) for k,(x,y) in src.items()}
    for k,(x,y) in base.items():ck(src[k]==(Q(x,4000),Q(y,4000)),'exact cubic coefficient units')
    def shift(p,j):
        x,y=p
        for _ in range(abs(j)):
            x,y=(3*x+2*y,4*x+3*y) if j>=0 else (3*x-2*y,-4*x+3*y)
        return x,y
    G={j:{shift(k,j):w for k,w in base.items()} for j in range(-4,5)}
    def triple(P,Qq,Z):
        rr=ii=count=0
        for (a,b),(x,y) in P.items():
            for (c,d),(u,v) in Qq.items():
                z=Z.get((-a-c,-b-d))
                if z:
                    P0=x*u-y*v;Q0=x*v+y*u;h,k=z;rr+=P0*h-Q0*k;ii+=P0*k+Q0*h;count+=1
        return rr,ii,count
    t=[sum(zz) for zz in zip(*(triple(G[i],G[j],base) for i in G for j in G))]
    sorted_rows=[];qsum=0
    for a,b in product(range(3),repeat=2):
        wt=6 if a and b else 3 if a or b else 1
        z=triple(base,G[a],G[a+b]);qsum+=wt*z[0]
        ck(z[1]==0,'individual real correlation');sorted_rows.append([a,b,wt,z[0],z[2]])
    ck(t==[-908755200,0,630] and t[0]==qsum and Q(t[0],4000**3)==Q(-141993,10000000),'two native cubic methods')
    a,b=1,0
    for _ in range(105):a,b=a+2*b,a+b
    ck(a==7769927470067109254612252866121474934193 and Q(210*a,10**80)<Q(164,10**40) and Q(10500,a*a)<Q(2,10**76),'actual finite Pell comparator')
    ck(Q(134,100)**2<Q(18,10) and (Q(134,100)-Q(164,10**40))*Q(14,198)>Q(94,1000),'sqrt and pi margins')
    cubic_bound=Q(36,100)*10**33*Q(1,10**61)/(1-Q(1,10**61))
    ck(cubic_bound<Q(4,10**29),'physical cubic Cauchy bound')
    return dict(modes=len(src),native_Wiener_real_imag_upper=str(l1),lag=[str(x) for x in lag],exact_overlaps=pairs,v_bare=str(vv),cubic_anchored_integer_sum=t,cubic_sorted_gap_records=sorted_rows,cubic_bare='-141993/10000000',actual_h105=str(a),rate='|v_physical−v_bare|<1.3e-40',exact_cauchy_bound=str(tiny))


def clocks():
    n=0
    for times in product(range(5), repeat=3):
        for charges in product(range(-2,3), repeat=3):
            charge=[sum(k for r,k in zip(times,charges) if j<r) for j in range(5)]
            a=sum(c*c for c in charge);b=sum(x*y*min(i,j) for x,i in zip(charges,times) for y,j in zip(charges,times))
            ck(a==b,'Brownian covariance identity');n+=1
    return n


def physical(n):
    import mpmath as mp
    mp.mp.dps=160; pp=mp.pi; tau=mp.mpf('1e-80'); one=mp.eye(n);h=pow(2,-1,n);inv=pow(8,-1,n)
    ω=[mp.exp(2j*pp*k/n) for k in range(n)]
    M=mp.matrix([[ω[-inv*(3*x*x-2*x*y+3*y*y)%n]/mp.sqrt(n) for y in range(n)] for x in range(n)])
    A=mp.matrix(n);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for x in range(n):
        q=mp.mpf(x)/n; A[x,x]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        alpha=mp.mpc(-3,-4)/1000*rr(mp.mpf(x+h)/n)
        A[x,(x+1)%n]+=alpha;A[(x+1)%n,x]+=mp.conj(alpha)
    tr=lambda X:sum(X[j,j] for j in range(n))/n
    hs=lambda X:mp.sqrt(mp.re(tr(X.H*X)))
    U=mp.expm(1j*n*tau*A)*M;L=4
    Aj=[(U**j)*A*(U.H**j) for j in range(L)]
    Sj=[sum(Aj[:r],mp.matrix(n)) for r in range(L+1)]
    cubic_error=mp.mpf(0);cubic_imag=mp.mpf(0)
    for r in range(1,L+1):
        ordered=sum(tr(X**3) for X in Aj[:r])
        for i in range(r):
            for j in range(i+1,r):
                ordered+=3*tr((Aj[i]**2)*Aj[j]+Aj[i]*Aj[j]**2)
                for k in range(j+1,r):ordered+=6*tr(Aj[i]*Aj[j]*Aj[k])
        cubic_error=max(cubic_error,abs(mp.re(ordered)-tr(Sj[r]**3)))
        cubic_imag=max(cubic_imag,abs(mp.im(ordered)))
    ck(cubic_error<mp.mpf('1e-145'),'exact imaginary cubic derivative (only its real contraction is symmetric)')
    C=[[hs(X*Y-Y*X) for Y in Aj] for X in Aj]
    err=mp.mpf(0);tangent=mp.mpf(0);frac=mp.mpf(0);mixed=0;rows=[]
    for s in (mp.mpf('1e-40'),mp.mpf('.031'),mp.mpf('-.21')):
        V=mp.expm(1j*(n*tau+s)*A)*M
        W=[(V**r)*(U.H**r) for r in range(L+1)]
        factor=[mp.expm(1j*s*X) for X in Aj]; pr=one.copy();acc=mp.mpf(0)
        for r in range(1,L+1):
            pr=pr*factor[r-1];err=max(err,hs(W[r]-pr))
            t2=mp.re(tr(Sj[r]*Sj[r]));d2=hs(W[r]-one)**2;acc+=d2
            g=s*s*sum(C[i][j] for i in range(r) for j in range(i+1,r))/2
            discrepancy=hs(W[r]-mp.expm(1j*s*Sj[r]))
            ck(discrepancy<=g+mp.mpf('1e-145'),'chronological-vs-exponential Duhamel bound')
            if g>mp.mpf('1e-110'):frac=max(frac,discrepancy/g)
            if s==mp.mpf('1e-40'):tangent=max(tangent,abs(d2/(s*s)-t2)/max(1,t2))
        for start,r in ((7,2),(103,3)):
            anchor=(V**start)*(U.H**start);late=(V**(start+r))*(U.H**(start+r))
            err=max(err,hs(anchor.H*late-(U**start)*W[r]*(U.H**start)))
        for times,k in (((1,4,2),(2,-1,1)),((4,1,2),(-1,1,2))):
            P=one.copy();seq=[]
            for a,l in zip(times,k):
                P=P*(W[a]**l)
                for _ in range(abs(l)):seq.extend([(j,1) for j in range(a)] if l>=0 else [(j,-1) for j in reversed(range(a))])
            S=sum((l*Sj[a] for a,l in zip(times,k)),mp.matrix(n));g=s*s*sum(C[x][y] for i,(x,_) in enumerate(seq) for y,_ in seq[i+1:])/2
            ck(hs(P-mp.expm(1j*s*S))<=g+mp.mpf('1e-145'),'charged mixed chronological bound')
            mixed+=1
        rows.append([mp.nstr(s,5),mp.nstr(acc/L,12)])
    ck(err<mp.mpf('1e-145') and tangent<mp.mpf('1e-36'),'raw exact iteration and tiny-coupling susceptibility')
    if n>=19:ck(abs(tr(A))<mp.mpf('1e-145'),'no generator aliases')
    return dict(N=n,base_tau='1e-80',dps=160,R=L,starts=[7,103],normalized_generator_mean=mp.nstr(mp.re(tr(A)),5),
                trace_echo_square=rows,max_native_identity_residual=mp.nstr(err,4),max_tiny_relative_curvature_error=mp.nstr(tangent,4),
                max_exact_signed_cubic_residual=mp.nstr(cubic_error,4),largest_nonsymmetric_other_component=mp.nstr(cubic_imag,4),largest_actual_to_commutator_bound_ratio=mp.nstr(frac,8),mixed_signed_tests=mixed)


def profile():
    import mpmath as m
    m.mp.dps=55;v=m.mpf(1650797)/4000000;out=[]
    for a in map(m.mpf,('.001','.1','1','3','12','40')):
        t=v*a*a/2;H=2+2*m.expm1(-t)/t;quad=2*m.quad(lambda u:1-m.exp(-t*u),[0,1])
        ck(abs(H-quad)<m.mpf('1e-50'),'continuum gauge and ramp norm')
        out.append([m.nstr(a),m.nstr(H,13)])
    return out


if __name__=='__main__':print(json.dumps(dict(native=native(),exact_charged_clock_identities=clocks(),physical=[physical(n) for n in (3,5,7,9,19)],calibrated_profile=profile()),indent=2))
