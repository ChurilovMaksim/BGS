#!/usr/bin/env python3
"""All 32 literal deck/action classes, cyclotomic residue means, independent physical flow and unchanged U checks."""
from fractions import Fraction as Q
from math import gcd
from collections import defaultdict
import json
from itertools import product
from replay_native_no_unit_charge import literal_U
def ck(v,s):
    if not v:raise ArithmeticError(s)
def L(z):
    q,p=z;return 3*q-4*p,-2*q+3*p
def f0(y,x):return -(3*y*y-2*x*y+3*x*x)/8
def bbare(z):
    a=L(z);b=L(a);return f0(a[0],z[0])+f0(b[0],a[0])-(b[1]-z[1])*z[0]
def lookup():
    import sympy as sp
    q,p=sp.symbols('q p',real=True);pi=sp.pi;rat=lambda t:sp.Rational(t.numerator,t.denominator)
    r=lambda x:(1-sp.cos(14*pi*x))*(1+sp.cos(2*pi*x))
    c=lambda p:(-3*sp.cos(2*pi*p)+4*sp.sin(2*pi*p))/5
    a=sp.cos(14*pi*q)+r(q)/10+r(q)*sp.sin(2*pi*q)/100-sp.Rational(1,10)+r(q+sp.Rational(1,2))*c(p)/100
    aq=sp.diff(a,q);ap=sp.diff(a,p)
    Ev=lambda f,z:sp.simplify(f.subs({q:rat(z[0]),p:rat(z[1])}))
    sites=[(Q(i,4),Q(j,8)) for i in range(4) for j in range(8)]
    seen=set();rows=[];eqD=[]
    for z in sites:
        y=tuple(t%1 for t in L(z));zz=L(L(z));w=tuple(zz[i]-z[i] for i in (0,1))
        ck(all(t.denominator==1 for t in w),'actual winding integral')
        if z in seen:continue
        d=1 if y==z else 2;cy=[z] if d==1 else [z,y];seen.update(cy)
        B=bbare(z)%1;C=sp.expand(Ev(a,z)+Ev(a,y));c1=sp.simplify(C.coeff(sp.sqrt(2))*500);c0=sp.simplify(C*500-c1*sp.sqrt(2))
        ck(c0.is_Integer and c1.is_Integer and (16*B).denominator==1,'complete slope ring and denominator-sixteen table')
        ck(all(bbare(j)%1==B for j in cy),'both rooted starts give same odd action')
        h2=None
        if C==0:
            J=[(Ev(aq,j)/pi,Ev(ap,j)/pi) for j in (z,y)]
            gv=sp.Matrix([u-sp.Rational(3,4)*v+J[(i+1)%2][1]/4 for i,(u,v) in enumerate(J)])
            H=sp.Matrix([[-sp.Rational(3,2),sp.Rational(1,2)],[sp.Rational(1,2),-sp.Rational(3,2)]])
            D=sp.simplify(sum(v*(u-sp.Rational(3,4)*v) for u,v in J)-(gv.T*H.inv()*gv)[0]);h2=str(D);eqD.append(D)
        rows.append(dict(z=z,d=d,B16=int(16*B),C500=(int(c0),int(c1)),D2_over_pi2=h2))
    ck(len(seen)==32 and sum(r['d'] for r in rows)==32 and len(rows)==18,'4 fixed and 14 genuine two-cycles')
    ck(len(eqD)==2 and sp.simplify(eqD[0]-eqD[1])==sp.Rational(1920,15625),'second jet remainder is genuine')
    return rows
def cyc(x): # Z[X]/(X^8+1), exact primitive 16th root
    v=[0]*8
    for j,a in x:
        k=j%16;v[k%8]+=a*(1 if k<8 else -1)
    return tuple(v)
def squared(x):
    return cyc((i-j,a*b) for i,a in enumerate(x) for j,b in enumerate(x))
def exact_means(rows):
    out=[]
    for s in range(1,16,2):
        rr=[]
        for level in (0,1,2):
            c=defaultdict(list)
            for i,h in enumerate(rows):
                key=() if level==0 else (h['C500'],None if level==1 else h['D2_over_pi2']);c[key].append((s*h['B16'],h['d']))
            vals=[squared(cyc(terms)) for terms in c.values()];vv=tuple(map(sum,zip(*vals)))
            ck(vv==((32,56,48)[level],0,0,0,0,0,0,0),'exact all-eight cyclotomic sample of phases for each stage')
            rr.append(str(Q(vv[0],32)))
        out.append([s,*rr])
    return out
def line_weights(rows):
    angular=[]
    for s in range(1,16,2):
        terms=[]
        for x,y in product(rows,repeat=2):
            if (x['C500'][0]-y['C500'][0],x['C500'][1]-y['C500'][1])==(2000,0):
                terms.append((s*(x['B16']-y['B16']),x['d']*y['d']))
        w=cyc(terms);ck(w[0]==-8,'fast beating weight on every odd phase at flat leading amplitude');angular.append(w)
    ck(tuple(map(sum,zip(*angular)))==(-64,0,0,0,0,0,0,0),'fast odd-dimensional Fourier coefficient')
    q=[x for x in rows if x['D2_over_pi2']];h=q[0]['d']*q[1]['d']
    ck(q[0]['B16']==q[1]['B16'] and Q(h,32)==Q(1,8) and 2*(Q(1,4)**2+Q(1,8)**2)==Q(5,32),'slow pair coefficient and variance budget')
    return dict(fast_leading='-1/4',slow_leading='1/8',variance_lower_leading='5/32')
def profiles(rows,mp):
    mpr=mp.mpf;zeta=mp.expj(2*mp.pi/16);sinc=lambda x:mp.sin(x)/x if x else 1;fi=lambda x:mp.expm1(1j*x)/(1j*x) if x else 1;out=[]
    for sig in map(mpr,[0,1,4,50,1000]):
        av=0;b=mpr(3)*mp.sqrt(2)/500;c=mpr(1)/50
        for s in range(1,16,2):
            for x,y in product(rows,repeat=2):
                C=(x['C500'][0]-y['C500'][0]+(x['C500'][1]-y['C500'][1])*mp.sqrt(2))/500
                av+=x['d']*y['d']*zeta**(s*(x['B16']-y['B16']))*fi(sig*C)/(8*32)
        cf=(1-sinc(4*sig))/2+mpr(1)/2+(1+sinc(mpr(4)*sig/125))/4+(1+sinc(2*c*sig)-sinc(2*b*sig)-(sinc(2*(c+b)*sig)+sinc(2*(c-b)*sig))/2)/2
        ck(abs(av-cf)<mpr('1e-100'),'limiting profile vs independent exact class-pair and eight-residue Fourier integral')
        out.append(dict(first_sigma=str(sig),predicted=mp.nstr(cf,17),algebraic_phase_sum_error=mp.nstr(abs(av-cf),6)))
    return out
def trueflow(rows,mp):
    mp.mp.dps=250;pi=mp.pi;tau=mp.mpf('1e-80');t=tau/(2*pi);to=lambda x:mp.mpf(x.numerator)/x.denominator
    def ajet(q,p):
        c=mp.cospi(2*q);s=mp.sinpi(2*q);C=mp.cospi(14*q);S=mp.sinpi(14*q)
        cp=(-3*mp.cospi(2*p)+4*mp.sinpi(2*p))/5;dcp=2*pi*(3*mp.sinpi(2*p)+4*mp.cospi(2*p))/5
        R=(1-C)*(1+c);dr=14*pi*S*(1+c)-2*pi*s*(1-C);Rh=(1+C)*(1-c);drh=-14*pi*S*(1-c)+2*pi*s*(1+C)
        a=C+R/10+R*s/100-mp.mpf('.1')+Rh*cp/100
        aq=-14*pi*S+dr/10+(dr*s+2*pi*R*c)/100+drh*cp/100;ap=Rh*dcp/100
        return -ap,aq,a-p*ap
    def step(z):
        Q,P=L(z);k1=ajet(Q,P);k2=ajet(Q+t*k1[0]/2,P+t*k1[1]/2);k3=ajet(Q+t*k2[0]/2,P+t*k2[1]/2);k4=ajet(Q+t*k3[0],P+t*k3[1])
        dq,dp,act=[t*(i+2*j+2*k+l)/6 for i,j,k,l in zip(k1,k2,k3,k4)]
        return (Q+dq,P+dp),f0(Q,z[0])+act
    def orb(z):
        x,b=step(z);y,c=step(x);return y,b+c
    inc={};res=0;prot=0;sl=0
    for ri,row in enumerate(rows):
        z0=tuple(to(x) for x in row['z']);v=L(L(z0));wn=tuple(v[i]-z0[i] for i in (0,1));z=z0
        for _ in range(4):
            w,_=orb(z);b=L(L(z));d0,d1=w[0]-b[0],w[1]-b[1];z=(z0[0]+d0/2+3*d1/4,z0[1]+3*d0/8+d1/2)
        w,bt=orb(z);res=max(res,*[abs(w[i]-z[i]-wn[i]) for i in (0,1)]);inc[ri]=bt-wn[1]*z[0]-to(bbare(row['z']))
        C=(row['C500'][0]+row['C500'][1]*mp.sqrt(2))/500;sl=max(sl,abs(inc[ri]/t-C))
        if row['z'][0] in (0,Q(1,2)):prot=max(prot,abs(inc[ri]-t*C))
    idx=[i for i,r in enumerate(rows) if r['D2_over_pi2']];coef=(inc[idx[0]]-inc[idx[1]])/tau**2
    ck(abs(coef-mp.mpf(48)/3125)<mp.mpf('1e-65'),'independent solve of full shifted physical flow recovers quadratic split');ck(res<mp.mpf('1e-218') and prot<mp.mpf('1e-218') and sl<mp.mpf('1e-74'),'250-digit physical two-step map, equilibrium and all slopes')
    return dict(dps=250,tau='1e-80',fixed_lift_residual=mp.nstr(res,8),protected_action_error=mp.nstr(prot,8),first_order_slope_error=mp.nstr(sl,8),actual_split_divided_by_tau_squared=mp.nstr(coef,48),difference_from_48_over_3125=mp.nstr(coef-mp.mpf(48)/3125,8),procedure='two physical Hamilton flow/action RK4 steps at the literal tiny time; inverse bare winding Picard; no stationary-Hessian formula used in this numerical controls')
def native(mp):
    mp.mp.dps=210;out=[];er=0
    for n in (3,5,7,9,13,17,25):
        U=literal_U(n,mp);T=U*U;t=mp.fsum(T[i,i] for i in range(n));q=mp.fsum(U[i,j]*U[j,i] for i in range(n) for j in range(n));er=max(er,abs(t-q))
        v=abs(t)**2-1;out.append(dict(N=n,actual_second_clock_minus_bare_one=mp.nstr(v,12) if abs(v)>mp.mpf('1e-195') else 'unresolved below 1e-195'))
    ck(er<mp.mpf('1e-115'),'native trace direct vs dense square')
    return dict(dps=210,cases=out,max_identity_residual=mp.nstr(er,8))
if __name__=='__main__':
    import mpmath as mp
    rows=lookup();mp.mp.dps=120
    print(json.dumps(dict(orbit_table=[dict(z=list(map(str,r['z'])),period=r['d'],B_times_16=r['B16'],slope_times_500_in_1_sqrt2=r['C500'],second_jet_over_pi2=r['D2_over_pi2']) for r in rows],residue_bare_intermediate_final=exact_means(rows),dimension_lines=line_weights(rows),first_window=profiles(rows,mp),true_classical= trueflow(rows,mp),literal_quantum=native(mp)),indent=2))
