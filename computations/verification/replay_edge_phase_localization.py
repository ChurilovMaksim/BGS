#!/usr/bin/env python3
"""Finite phase-window, compression, and Fourier-boundary regression.
Uses mpmath, including a separate raw-Jacobi literal-coupling matrix test.
These are not asymptotic simulations or directed-rounding enclosures."""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import mpmath as mp


def need(x, name):
    if not x:
        raise ArithmeticError(name)


def boundary():
    mp.mp.dps = 45
    def coeff(T, k):
        return sum(a*max(0,T-abs(k-h)) for h,a in [(0,mp.mpf(1)),(1,mp.mpf('.15')),(-1,mp.mpf('.15')),(2,mp.mpf('.05')),(-2,mp.mpf('.05'))])
    v = mp.mpf('1.4')
    def form(T,w):
        w=mp.mpf(w)
        a=coeff(T,0)*w*w
        for k in range(1,T+2):
            a+=2*coeff(T,k)*(mp.sinpi(k*w)/(mp.pi*k))**2
        return float(a),float(coeff(T,0)*w-a)
    def g(y):
        y=mp.mpf(y);t=2*mp.pi*y
        return (2*mp.si(t)/mp.pi-(1-mp.cos(t)+mp.euler+mp.log(t)-mp.ci(t))/(mp.pi**2*y))
    vals=[]
    for y in ('0.015625','0.125','0.5','1','2','8','32'):
        y=mp.mpf(y)
        f=lambda t:(1-t/y)*mp.sincpi(t)**2
        points=[mp.mpf(0)]+[mp.mpf(i) for i in range(1,int(y)+1) if i<y]+[y]
        direct = 2*mp.quad(f,points)
        need(abs(g(y)-direct)<mp.mpf('1e-40') and 0<g(y)<1,'sinc crossover formula')
        vals.append([float(y),float(g(y)),float(abs(g(y)-direct))])
    cross=[]
    for T,y in [(31,'0.035'),(127,'0.25'),(257,'1.2'),(511,'4'),(1021,'8'),(2039,'8')]:
        y=mp.mpf(y);w=y/T
        a,leak=form(T,w)
        ratio=a/(float(v*y*g(y)))
        need(abs(ratio-1)<0.0007,'model internal crossover finite T')
        cross.append(dict(T=T,w=float(w),Tw=float(y),relative_internal=ratio))
    fixed=[]
    for T in (32,128,512,2048,8192):
        a,b=form(T,'0.21')
        fixed.append([T,b,b-float(v)/math.pi**2*math.log(1+T*.21)])
    slopes=[(b[1]-a[1])/math.log(b[0]/a[0]) for a,b in zip(fixed,fixed[1:])]
    need(abs(slopes[-1]-float(v)/math.pi**2)<2e-6,'boundary logarithmic coefficient')
    # Direct periodic grid on integers, summing inside/outside pairs independently.
    T=16; n=277; first=27; count=37; w=mp.mpf(count)/n
    I=set(range(first,first+count)); arc=range(n)
    def value(k):
        x=mp.mpf(k)/n
        S=1+mp.mpf('.3')*mp.cospi(2*x)+mp.mpf('.1')*mp.cospi(4*x)
        return S*(T**2 if k==0 else (mp.sinpi(T*x)/mp.sinpi(x))**2)
    kk=[value(k) for k in arc]
    gridin=sum(kk[(i-j)%n] for i in I for j in I)/n**2
    gridout=sum(kk[(i-j)%n] for i in I for j in arc if j not in I)/n**2
    a,b=form(T,w)
    direct_fft=coeff(T,0)*w*w
    for k in range(1,T+2):
        direct_fft+=2*coeff(T,k)*(mp.sinpi(k*w)/(n*mp.sinpi(mp.mpf(k)/n)))**2
    exact_grid_err=max(abs(gridin-direct_fft),abs(gridout-(coeff(T,0)*w-direct_fft)))
    need(exact_grid_err<mp.mpf('1e-40'),'direct cyclic grid vs independently geometric Fourier sum')
    # For |k|<=T+1<n/4, ((pi*k/n)/sin(pi*k/n))^2-1 <= 2*(pi*k/n)^2.
    # After the interval coefficient, the discrepancy is <=2/n^2 per mode,
    # times sum of nonnegative spectral Fourier weights = v*T^2.
    need(abs(float(gridin)-a)<=float(2*v*T*T/n**2) and abs(float(gridout)-b)<=float(2*v*T*T/n**2),'finite continuum quadrature budget')
    return dict(powerspectrum='S(u)=1+0.3 cos(2 pi u)+0.1 cos(4 pi u), not physical edge',v=float(v),
                sinc_crossover_values=vals,crossover_ratios=cross,boundary_rows=fixed,log_slopes=slopes,
                expected_boundary_coefficient=float(v)/math.pi**2,
                grid_inside_outside_errors=[float(gridin)-a,float(gridout)-b],independent_grid_fourier_residual=float(exact_grid_err))


def vaaler(K,t):
    # Degree K-1; coefficients of the periodic sawtooth minus the endpoint envelope.
    v=0.0
    for m in range(1,K):
        u=m/K
        W=math.pi*u*(1-u)/math.tan(math.pi*u)+u
        v-=W*math.sin(2*math.pi*m*t)/(math.pi*m)
    ft=sum(complex(math.cos(2*math.pi*n*t),math.sin(2*math.pi*n*t)) for n in range(K))
    e=abs(ft)**2/(2*K*K)
    return v,e


def angular():
    maxviol=0.; endpoints=0; gauss={}
    Klist=[3,5,8,11]
    for K in Klist:
        for a,w in [(.11,.07),(.137,.47),(.89,.24),(.22,.62),(0.,1.25/K)]:
            p=[];em=[]
            for j in range(450):
                t=j/447 if j<447 else (a if j==447 else a+w if j==448 else (a+w)%1)
                x,ex=vaaler(K,a-t);y,ey=vaaler(K,t-(a+w))
                mid=w+x+y; lo,hi=mid-ex-ey,mid+ex+ey
                if j>=447:
                    endpoints+=1; maxviol=max(maxviol,1-hi,lo)
                else:
                    inside=1 if (t-a)%1<w else 0
                    maxviol=max(maxviol,lo-inside,inside-hi,abs(hi)-3)
                    p.append(hi);em.append(hi-lo)
            need(abs(sum(p)/len(p)-(w+1/K))<2e-13 and abs(sum(em)/len(em)-2/K)<2e-13,'Selberg polynomial means')
    need(maxviol<1e-13,'sharp and endpoint Selberg')
    # Exact half-grid construction. Cyclotomic root sums of m=1,..,K-1 vanish:
    # number of each residue m*j mod K on its subgroup is constant.
    checked=0
    for K in (3,5,8,11,15,28,63):
        for m in range(1,K):
            g=math.gcd(m,K)
            d={r:0 for r in range(0,K,g)}
            for j in range(K): d[m*j%K]+=1
            need(set(d.values())=={g} and len(d)>1,'nonconstant root sum')
            checked+=1
        left=-F(1,20*K); right=F(6,5*K)
        pos=sum(left<=F(j,K)-k<right for j in range(K) for k in (0,1))
        neg=sum(left<=(F(j,K)+F(1,2*K))-k<right for j in range(K) for k in (0,1))
        need(pos==2 and neg==1 and right-left==F(5,4*K),'critical arc bias')
    return dict(phase_polynomial_tests=20,endpoint_tests=endpoints,max_pointwise_violation=maxviol,
                exact_root_subgroup_tests=checked,critical_color_fraction='2/3 (global 1/2)',width_times_K='5/4')


def literal_case(N,R=8,T=3):
    mp.mp.dps=220
    rt=mp.sqrt(2);lam=3+2*rt;tau=mp.mpf('1e-80');h=pow(2,-1,N)
    p=mp.pi; ii=1j; alpha=p**2*(mp.mpf(7)/500000+mp.mpf(29967903)/2000000*rt)/2
    I=mp.eye(N)
    root=[mp.exp(2j*p*j/N) for j in range(N)]
    # Direct cyclic Jacobi generator including the modular half-step and translation.
    def gen(qs,ps):
        def rr(q):return (1-mp.cospi(14*q))*(1+mp.cospi(2*q))
        A=mp.matrix(N)
        for x in range(N):
            q=(x+qs)/N;shift=(x+h+qs)/N
            A[x,x]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
            hop=mp.mpc(-3,-4)/1000*rr(shift)*mp.exp(2j*p*ps/N)
            A[x,(x+1)%N]+=hop;A[(x+1)%N,x]+=mp.conj(hop)
        return A
    inv8=pow(8,-1,N)
    M=mp.matrix([[root[-inv8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)])
    def step(q,t):return mp.expm(ii*N*tau*gen(q,t))*M
    U=step(mp.mpf(0),mp.mpf(0));Ui=U.H; Z=U**(-R)
    hmat=alpha*I
    for sign in (-1,1):
        right=I.copy();left=I.copy()
        for l in range(R):
            a=sign*lam**(-l)
            right=right*step(a/2,-a/(2*rt))
            left=step(-a/(2*lam),-a/(2*rt*lam))*left
        E=Z*left*right*Z
        deriv=(E-I)/tau
        hmat-=deriv.H*deriv/4
    hmat=(hmat+hmat.H)/2
    B=sum((Ui**j*hmat*U**j for j in range(T)),mp.matrix(N));B=(B+B.H)/2
    vals,V=mp.eighe(B)
    phasefactor=mp.exp(mp.mpc(0,'.314159'));_,W=mp.eighe((phasefactor*U+mp.conj(phasefactor)*Ui)/2)
    Udiag=W.H*U*W
    eigen=[Udiag[j,j] for j in range(N)]
    res=mp.norm(Udiag-mp.diag(eigen))
    need(res<mp.mpf('1e-105'),'literal eigensystem sufficiently diagonal')
    th=[mp.arg(u)/(2*p)%1 for u in eigen]
    Hhat=W.H*hmat*W; Bhat=W.H*B*W; weights=W.H*V
    eps0=0; exps=0; comp=mp.mpf(0); commute=mp.mpf(0); jens=0
    def trace(X):return sum(X[j,j] for j in range(X.rows))
    def to_diag(alist):return mp.diag(alist)
    def absdiff(x,y):return abs(x-y)
    def DD(i,j):
        return sum((eigen[j]/eigen[i])**k for k in range(T))
    for i in range(N):
        for j in range(N): eps0=max(eps0,abs(Bhat[i,j]-Hhat[i,j]*DD(i,j)))
    need(eps0<mp.mpf('1e-97'),'literal Dirichlet transport sign and index')
    pp=[mp.mpf('.03'),mp.mpf('.213'),mp.mpf('.535'),mp.mpf('.814')]
    arcs=[]
    for a in pp:
        for w in (mp.mpf('.19'),mp.mpf('.47'),mp.mpf('.68')):
            selected=[i for i in range(N) if ((th[i]-a)%1)<w]
            if 0<len(selected)<N and selected not in arcs:arcs.append(selected)
    for selected in arcs:
        outside=[i for i in range(N) if i not in selected];r=len(selected)
        C=mp.matrix([[Bhat[i,j] for j in selected] for i in selected]);ev,G=mp.eighe((C+C.H)/2)
        qq=mp.matrix([[W[k,i] for i in selected] for k in range(N)])*G
        direct=sum((W.H*(B*B)*W)[i,i] for i in selected)-trace(C*C)
        leak=sum(abs(Bhat[i,j])**2 for i in selected for j in outside)
        transition=sum(abs(Hhat[i,j]*DD(i,j))**2 for i in selected for j in outside)
        vec=V.H*qq
        cst=sum(abs(vec[j,i])**2*(vals[j]-ev[i])**2 for i in range(r) for j in range(N))
        comp=max(comp,abs(direct-leak),abs(cst-leak),abs(transition-leak))
        commute=max(commute,leak/N)
        for z in [mp.mpc('0.009','0.051'),mp.mpc('-0.025','0.08'),mp.mpc('0','1.3'),mp.mpc('.7','-.15')]:
            s=z.real;anchor=vals[N-1] if s>=0 else vals[0]
            direct_exp=mp.expm(z*(B-anchor*I))
            row=[sum(abs(weights[i,j])**2*mp.exp(z*(vals[j]-anchor)) for j in range(N)) for i in range(N)]
            row_s=[sum(abs(weights[i,j])**2*mp.exp(s*(vals[j]-anchor)) for j in range(N)) for i in range(N)]
            drow=W.H*direct_exp*W
            exps=max(exps,abs(sum(drow[i,i] for i in selected)-sum(row[i] for i in selected))/N)
            need(abs(sum(row[i] for i in selected))<=sum(row_s[i] for i in selected)+mp.mpf('1e-100'),'genuine complex arc domination')
            need(sum(mp.exp(s*(x-anchor)) for x in ev)<=sum(row_s[i] for i in selected)+mp.mpf('1e-100'),'compressed Jensen on literal arc')
            jens+=1
            for k in (-2,-1,0,1,2):
                direct_m=trace((U**k)*direct_exp)/N
                formula=sum((eigen[i]**k)*row[i] for i in range(N))/N
                exps=max(exps,abs(direct_m-formula))
            # Directly positive Fejer localization, distinct from a hard projector.
            K=3;rot=mp.exp(2j*p*mp.mpf('.179'));poly=sum((rot**(-j)*U**j for j in range(K)),mp.matrix(N))
            direct_f=trace((poly.H*poly/K)*direct_exp)/N
            spec=sum(row[i]*abs(sum((eigen[i]/rot)**j for j in range(K)))**2/K for i in range(N))/N
            exps=max(exps,abs(direct_f-spec))
    need(comp<mp.mpf('1e-93') and exps<mp.mpf('1e-95'),'literal compression and transforms')
    return dict(N=N,R=R,T=T,tau='1e-80',scaled='H/tau^2, center replaced by alpha=(1-mu)/tau^2 up to <1e-31',
                distinct_nontrivial_arcs=len(arcs),complex_and_compressed_jensen_checks=jens,
                raw_unitary_eigenbasis_residual=mp.nstr(res,5),dirichlet_matrix_max_error=mp.nstr(eps0,5),
                three_way_leakage_max_error=mp.nstr(comp,5),max_thermal_rescaled_trace_error=mp.nstr(exps,5),
                largest_normalized_leakage=mp.nstr(commute,13),
                center_per_clock_norm_bound='1156*(5/29)^8+1e-31; high precision not interval arithmetic')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--matrix',action='store_true',help='genuine small physical matrices at tau=1e-80 (slower)')
    args=parser.parse_args()
    out=dict(phase=angular(),boundary=boundary(),status='PASS',mpmath=mp.__version__,
             sha256_script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             exclusions='Finite tests do not establish Egorov, mixing, boundary asymptotics or the BGS law.')
    if args.matrix:out['actual_matrices']=[literal_case(n) for n in (3,5,7,9)]
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=='__main__':main()
