#!/usr/bin/env python3
"""Independent finite literal-eigenbasis and exact Fejer checks. No asymptotic sample fit."""
from fractions import Fraction as Q
import json


def ck(x,c):
    if not x:raise ArithmeticError(c)


def comps(n,l):
    if l==1:yield (n,);return
    for v in range(n+1):
        for others in comps(n-v,l-1):yield (v,)+others


def exact_kernels():
    cs={2:[1,-1],3:[1,Q(-1,2),Q(-1,2)],4:[1,0,-1,0],6:[1,Q(1,2),Q(-1,2),-1,Q(-1,2),Q(1,2)]}
    acc=0;nlate=0
    for period,cos in cs.items():
        for L in range(1,7):
            F=[Q(L+2*sum((L-h)*cos[(h*j)%period] for h in range(1,L)),L**2) for j in range(period)]
            ck(min(F)>=0 and F[0]==1,'exact nonnegative Fejer kernel')
            C=[[[sum(cos[((start+r)*x-(start+s)*y)%period] for r in range(L) for s in range(L))
                 for x in range(period)] for y in range(period)] for start in range(period)]
            for w in comps(3,period):
                n=sum(w);ipr=sum(v*v for v in w)
                ef=sum(w[i]*w[j]*F[(i-j)%period] for i in range(period) for j in range(period))
                ck(ipr<=ef,'exact grouped IPR')
                time=sum(Q(L-abs(k),L**2)*sum(w[i]*w[j]*cos[(k*(i-j))%period] for i in range(period) for j in range(period)) for k in range(1-L,L))
                ck(ef==time,'exact squared characteristic expansion')
                bound=sum(w[j]*F[j] for j in range(period))*n
                for D in C:
                    me=Q(sum(w[i]*w[j]*D[i][j] for i in range(period) for j in range(period)),L**2)
                    ck(me<=bound,'all discrete starts signed Fejer projection');nlate+=1
                acc+=1
    for L in range(1,1001):ck(6*sum(j*(L-j) for j in range(L))==L*(L*L-1),'tangent triangle weight')
    arms=0
    for r in range(65):
        for k in range(65):
            for j in range(r+k+2):
                correct=int(j<r)-int(k<=j<k+r)
                split=int(j<min(r,k))-int(max(r,k)<=j<r+k)
                ck(correct==split,'exact two sliding-window arms for every time coefficient');arms+=1
    return dict(exact_sliding_arm_coefficients=arms,exhaustive_grouped_weight_and_budget_cases=acc,all_exact_late_window_tests=nlate,triangle_tests=1000)


def literal(n,sval):
    import mpmath as mp
    mp.mp.dps=165;pi=mp.pi;tau=mp.mpf('1e-80');s=mp.mpf(sval);h=pow(2,-1,n);inv=pow(8,-1,n)
    w=[mp.exp(2j*pi*i/n) for i in range(n)]
    M=mp.matrix([[w[-inv*(3*x*x-2*x*y+3*y*y)%n]/mp.sqrt(n) for y in range(n)] for x in range(n)])
    A=mp.matrix(n);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(n):
        q=mp.mpf(j)/n;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+h)/n);A[j,(j+1)%n]+=a;A[(j+1)%n,j]+=mp.conj(a)
    U=mp.expm(1j*n*tau*A)*M;V=mp.expm(1j*(n*tau+s)*A)*M;I=mp.eye(n)
    tr=lambda G:sum(G[j,j] for j in range(n))/n
    hs=lambda G:mp.sqrt(mp.re(tr(G.H*G)))
    def diag(G):
        z=mp.exp(mp.mpc(0,'.314159'));_,B=mp.eighe((z*G+mp.conj(z)*G.H)/2)
        D=B.H*G*B;mu=[mp.exp(1j*mp.arg(D[k,k])) for k in range(n)]
        ck(hs(D-mp.diag(mu))<mp.mpf('1e-105'),'physical eigensystem resolution')
        return B,mu
    X,mu=diag(U);Y,nu=diag(V);P=abs; XY=X.H*Y;p=[[abs(XY[i,j])**2 for j in range(n)] for i in range(n)]
    zr=[[nu[j]/mu[i] for j in range(n)] for i in range(n)]
    err=mp.mpf(0);imin=mp.inf;imax=mp.mpf(0);cproj=0;cv=0;ld=4
    for d in range(-3,4):
        for m in range(-3,4):
            zz=sum(p[i][j]*mu[i]**d*nu[j]**m for i in range(n) for j in range(n))/n
            direct=tr(U**d*V**m);Wm=V**m*U**(-m)
            err=max(err,abs(zz-direct),abs(direct-tr(U**(d+m)*Wm)))
    for d in (1,2,4,7):
        W=V**d*U.H**d
        for direction,B,H,ph in [('row',X,U,mu),('column',Y,V,nu)]:
            Wbasis=B.H*W*B
            for j in range(n):
                weights=p[j] if direction=='row' else [v[j] for v in p]
                hol=zr[j] if direction=='row' else [v[j] for v in zr]
                other=nu if direction=='row' else mu
                f=sum(a*z**d for a,z in zip(weights,hol))
                err=max(err,abs(f-Wbasis[j,j]),abs(sum(weights)-1))
                e2=sum(a*abs(z-1)**2 for a,z in zip(weights,hol));m=B[:,j]
                err=max(err,abs(e2-mp.norm((V-U)*m)**2))
                # Group numerically indistinguishable eigenphases; resolution deliberately finer than tau.
                groups=[]
                for l,z in enumerate(other):
                    for grp in groups:
                        if abs(z-other[grp[0]])<mp.mpf('1e-110'):grp.append(l);break
                    else:groups.append([l])
                a2=sum(sum(weights[l] for l in group)**2 for group in groups)
                energies=sum((1-abs(k)/mp.mpf(ld))*abs(sum(a*z**k for a,z in zip(weights,hol)))**2 for k in range(1-ld,ld))/ld
                imin=min(imin,energies-a2);imax=max(imax,a2)
            center=tr(W);S=sum((H.H**j*(W-center*I)*H**j for j in range(3)),mp.matrix(n))/3
            sb=B.H*(S.H*S)*B
            for angle,width in [(0,mp.pi),(1,mp.pi/2),(-2,3*mp.pi/2)]:
                sel=[j for j in range(n) if abs(mp.arg(ph[j]*mp.exp(-1j*angle)))<=width/2]
                if not sel:continue
                lhs=sum(abs(Wbasis[j,j]-center)**2 for j in sel);rhs=sum(mp.re(sb[j,j]) for j in sel)
                ck(lhs<=rhs+mp.mpf('1e-100'),'individual conditional Birkhoff positivity');cv+=1
    for au,av,wd in [(mp.mpf(0),mp.mpf(1),mp.pi),(mp.mpf('2.91'),-mp.mpf('2.8'),mp.pi/2),(mp.mpf('.48'),mp.mpf('.45'),2*mp.pi/3)]:
        sa=[i for i in range(n) if abs(mp.arg(mu[i]*mp.exp(-1j*au)))<=wd/2]
        sb=[i for i in range(n) if abs(mp.arg(nu[i]*mp.exp(-1j*av)))<=wd/2]
        PU=X*mp.diag([int(i in sa) for i in range(n)])*X.H
        PV=Y*mp.diag([int(i in sb) for i in range(n)])*Y.H
        err=max(err,abs(tr(PU*PV)-sum(p[i][j] for i in sa for j in sb)/n),abs(tr(PU*PV*PU)-tr(PU*PV)));cproj+=1
    rho=lambda j:tr(V**j*U**(-j))
    for sta in (0,-3,19,311):
        L=min(4,n);v=[rho(sta+j) for j in range(L)]
        G=mp.matrix([[rho(j-i) for j in range(L)] for i in range(L)])
        gmax=mp.eighe((G+G.H)/2)[0][L-1];ck(sum(abs(z)**2 for z in v)<=gmax+mp.mpf('1e-98'),'exact actual late block Bessel')
        for z in [mp.mpf(0),mp.mpf('.37')]:
            left=abs(sum(x*mp.exp(1j*z*(sta+j)) for j,x in enumerate(v))/L)**2
            rhs=sum((L-abs(j))*mp.exp(1j*z*j)*rho(j) for j in range(1-L,L))/L**2
            ck(left<=mp.re(rhs)+mp.mpf('1e-98'),'modulated late coherent bound')
    ck(err<mp.mpf('1e-98') and imin>-mp.mpf('1e-98'),'actual spectral consistency')
    return dict(N=n,base_tau='1e-80',s=sval,dps=165,max_spectral_identity_residual=mp.nstr(err,4),min_grouped_Fejer_margin=mp.nstr(imin,4),
      max_grouped_IPR=mp.nstr(imax,8),sharp_projection_tests=cproj,local_diagonal_tests=cv,complete_joint_signed_fourier_coefficients=49)


def transition():
    import mpmath as m
    m.mp.dps=48;a=m.mpf(1650797)/8000000
    cauchy_rows=[]
    for ratio in map(m.mpf,('.001','.1','1','5','40')):
        ell=ratio*a
        oracle=(2*m.atan(ratio)-m.log1p(ratio**2)/ratio)/m.pi
        quad=m.quad(lambda x:(m.atan((ell-x)/a)+m.atan(x/a))/(ell*m.pi),[0,ell/2,ell])
        even=2*m.quad(lambda u:(1-u/ell)*a/(m.pi*(u*u+a*a)),[0,min(a,ell),ell])
        ck(abs(oracle-quad)<m.mpf('1e-42') and abs(oracle-even)<m.mpf('1e-42'),'three projection retention formulas')
        cauchy_rows.append([m.nstr(ratio),m.nstr(oracle,18)])
    for lam in (m.mpf('.0001'),m.mpf('.1'),m.mpf(1),m.mpf(10)):
        a1=2*(lam+m.expm1(-lam))/lam**2
        q=m.quad(lambda t:2*(1-t)*m.exp(-lam*t),[0,1])
        ck(abs(a1-q)<m.mpf('1e-39') and 0<a1<1,'calibrated late envelope')
    aliases=0;periodic=0
    for q in map(m.mpf,('.03','.2','.9')):
        rad=m.exp(-a*q)
        for nn in (8,13,31):
            cs=[2*m.pi*i/nn for i in range(nn)]
            P=lambda th:m.sinh(a*q)/(m.cosh(a*q)-m.cos(th))
            for k in range(nn):
                y=sum(P(x)*m.exp(-1j*k*x) for x in cs)/nn
                out=(rad**k+rad**(nn-k))/(1-rad**nn)
                ck(abs(y-out)<m.mpf('1e-40'),'finite exact wrapped-Cauchy Fourier alias formula');aliases+=1
        for x in (m.mpf(0),.7*q,m.pi/2,m.pi):
            H=50
            series=sum(a/(m.pi*((x+2*m.pi*k)**2/q**2+a*a)) for k in range(-H,H+1))
            real=q*P(x)/(2*m.pi)
            ck(0<real-series<2*a*q*q/(m.pi**3*(H-.5)),'outward periodic Cauchy tail bound');periodic+=1
    return dict(wrapped_alias_tests=aliases,uniform_periodic_tail_guards=periodic,Cauchy_projector_retention=cauchy_rows,late_crossover_quadratures=4)


if __name__=='__main__':print(json.dumps(dict(exact=exact_kernels(),literal=[literal(n,s) for n,s in ((3,'.09'),(5,'.36'),(7,'.25'),(9,'.05'),(13,'.12'))],continuum=transition()),indent=2))
