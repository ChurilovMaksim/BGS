#!/usr/bin/env python3
"""Fast independent exact/rational and numerical checks. Default includes literal original U at high precision.
No sampled clock establishes an asymptotic or a microscopic law."""
from fractions import Fraction as Q
import hashlib, itertools, json, math
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment


def check(ok, text):
    if not ok: raise ArithmeticError(text)


def physical(N, R=4, T=3):
    import mpmath as mp
    mp.mp.dps=200
    rt=mp.sqrt(2); lam=3+2*rt; tau=mp.mpf('1e-80'); I=mp.eye(N); pi=mp.pi
    w=[mp.exp(2j*pi*i/N) for i in range(N)]; inv8=pow(8,-1,N); inv2=pow(2,-1,N)
    M=mp.matrix([[w[-inv8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)])
    def step(Q,P):
        Q=mp.mpf(Q);P=mp.mpf(P);G=mp.matrix(N)
        rr=lambda x:(1-mp.cospi(14*x))*(1+mp.cospi(2*x))
        for x in range(N):
            q=(x+Q)/N
            G[x,x]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
            alpha=mp.mpc(-3,-4)/1000*rr((x+inv2+Q)/N)*mp.exp(2j*pi*P/N)
            G[x,(x+1)%N]+=alpha;G[(x+1)%N,x]+=mp.conj(alpha)
        return mp.expm(1j*N*tau*G)*M
    tr=lambda A: sum(A[i,i] for i in range(N))/N
    U=step(0,0); cond=mp.norm(U.H*U-I)
    G=[]; Klist=[]
    for sgn in (1,-1):
        a,b=I.copy(),I.copy()
        for ell in range(R):
            d=sgn*lam**(-ell)
            a=a*step(d/2,-d/(2*rt)); b=step(-d/(2*lam),-d/(2*rt*lam))*b
        K=(U**(-R)*b*a*U**(-R)-I)/tau
        Klist.append(K)
    D0=-Klist[0].H*Klist[0]/2;D1=(Klist[0]-Klist[0].H)/(2j)
    Dav=-(Klist[0].H*Klist[0]+Klist[1].H*Klist[1])/4
    src=[D0,D1,Dav];src=[A-tr(A)*I for A in src]
    D=[sum((U**(-s)*A*U**s for s in range(T)),mp.matrix(N))/T for A in src]
    K=mp.matrix([[tr(D[a].H*D[b]) for b in range(2)] for a in range(2)]); cc=mp.re(tr(D[2].H*D[2])); kval=mp.eighe(K)[0][0]
    check(kval>mp.mpf('1e-30') and cc>mp.mpf('1e-30'),'nonzero literal finite Gram for test')
    L=min(3,N);worst=mp.mpf(0);mine=mp.inf;rot=mp.inf;rows=[]
    for clock in (0,1,7,23,N*N+2,10003):
        us=[U**(clock+l) for l in range(L)];x=[B.H for B in us]
        G=mp.matrix([[tr(x[a].H*x[b]) for b in range(L)] for a in range(L)])
        p=mp.matrix([tr(m) for m in us]);raw=mp.matrix([[tr(m*A) for A in src] for m in us])
        est=mp.matrix([[tr(m*A) for A in D] for m in us])
        rr=raw[:,:2]; rc=raw[:,2:3]
        worst=max(worst,mp.norm(raw-est),max(abs(G[a,b]-tr(U**(a-b))) for a in range(L) for b in range(L)))
        margin=G-p*p.H-rr*(K**-1)*rr.H; margin2=G-p*p.H-rc*rc.H/cc
        gmax=mp.eighe((G+G.H)/2)[0][L-1]
        lower=min(mp.eighe((A+A.H)/2)[0][0] for A in (margin,margin2,gmax*K-rr.H*rr))
        mine=min(mine,lower)
        for aa,bb in [(1,1j),(.25,-.61j),(-1,.35),(-1.3,1)]:
            pencil=aa*I+bb*mp.sqrt(T)*D[2]
            eig=mp.eighe((pencil.H*pencil+(pencil.H*pencil).H)/2)[0]
            nuc=sum(mp.sqrt(max(0,z)) for z in eig)/N
            rot=min(rot,min(nuc-abs(aa*p[l]+bb*mp.sqrt(T)*rc[l]) for l in range(L)))
        rows.append(dict(start=clock,scalar_energy=mp.nstr(sum(abs(z)**2 for z in p),10),
                         symmetric_cos_energy=mp.nstr(sum(abs(z)**2 for z in rc),10)))
    check(worst<mp.mpf('1e-95') and mine>-mp.mpf('1e-95') and rot>-mp.mpf('1e-95'),'finite signed frame, cyclicity, nuclear bound')
    return dict(N=N,tau='1e-80',finite_endpoint_R=R,T=T,L=L,precision=200,sampled=rows,
                unitary_error=mp.nstr(cond,3),max_cyclicity_and_time_gram_residual=mp.nstr(worst,4),
                min_projection_or_covariance_margin=mp.nstr(mine,4),min_nuclear_margin=mp.nstr(rot,4),min_source_gram_eigen=mp.nstr(kval,5))


def weyl(n):
    phase=np.exp(2j*np.pi*np.arange(n)/n)
    return np.array([np.diag(phase**b)@np.roll(np.eye(n,dtype=complex),a,axis=1) for a,b in itertools.product(range(n),repeat=2)])


def unit(rng,n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); v,r=np.linalg.qr(x)
    return v@np.diag(np.diag(r)/np.abs(np.diag(r)))


def tomography():
    rng=np.random.default_rng(998302)
    err=0.; cases=0;gmin=1000.; gmax=0.; sim=[]
    for n in (3,5,7,9,13):
        A=unit(rng,n);B=unit(rng,n); x=rng.random(n);y=rng.random(n);Qmat=abs(A.conj().T@B)**2
        W=weyl(n);uu=lambda r:A@np.diag(np.exp(2j*np.pi*r*x))@A.conj().T
        vv=lambda r:B@np.diag(np.exp(2j*np.pi*r*y))@B.conj().T
        t=x[:,None]-y[None,:]; dist=abs((t+.5)%1-.5)
        for R in range(1,n+1):
            rs=np.arange(1,R+1)
            D=lambda m: np.mean(abs(np.einsum('wij,ij->w',W.conj(),m))**2)
            v=np.mean([D(uu(r)-vv(r)) for r in rs])
            d2=np.mean([np.linalg.norm(uu(r)-vv(r),'fro')**2/n for r in rs])
            dr=2-2*np.mean([np.trace(uu(r).conj().T@vv(r)).real/n for r in rs])
            gr=np.mean(2-2*np.cos(2*np.pi*t[None,:,:]*rs[:,None,None]),axis=0)
            k=np.minimum(1,R**2*dist**2); row,col=linear_sum_assignment(k)
            err=max(err,abs(v-d2),abs(v-dr),abs(v-np.sum(Qmat*gr)/n))
            check(np.mean(k[row,col])<=81*v/16+1e-12 and np.min(gr-16*k/81)>-1e-12 and np.min(4*np.pi**2*k-gr)>-1e-12,'empirical complete tomography bound')
            cases+=1
        q=n+4; R=max(1,n//3); yc=np.rint(q*x)/q; V=A@np.diag(np.exp(2j*np.pi*yc))@A.conj().T
        ds=[np.linalg.norm(uu(r)-np.linalg.matrix_power(V,r),'fro')/math.sqrt(n) for r in range(1,R+1)]
        lower=math.sqrt(max(0,2-2*abs(np.trace(uu(q))/n)))/math.ceil(q/R)
        check(max(ds)>=lower-1e-13 and max(ds)<=2*np.pi*R/q+1e-13,'discrete recurrence calibration')
        sim.append([n,q,R,round(lower,8),round(max(ds),8)])
    count=0
    for R in range(1,151):
        x=np.array([i/1000 for i in range(1,501)]+[.0000005,1e-8, .25/R, .5/R,1/R])
        x=x[x<=.5]; g=np.mean(4*np.sin(np.pi*x[:,None]*np.arange(1,R+1)[None,:])**2,axis=1)
        ratio=g/np.minimum(1,R**2*x**2)
        gmin=min(gmin,np.min(ratio));gmax=max(gmax,np.max(ratio));count+=len(x)
    check(gmin>=16/81 and gmax<=4*np.pi**2+1e-9 and err<1e-12,'finite exact basis identities / trigonometric kernel')
    return dict(noncommuting_complete_tomography_cases=cases,largest_parseval_echo_overlap_discrepancy=float(err),
                trigonometric_tests=count,observed_cost_ratio=[float(gmin),float(gmax)],target_recurrence_guards=sim)


def rational():
    # Compute union lengths exactly on circle by scanning rational endpoints, including wrap.
    def occupancy(pts,length):
        cuts=sorted({Q(0),Q(1)}|{x%1 for x in pts}|{(x-length)%1 for x in pts}); total=Q(0);mean=Q(0)
        for lo,hi in zip(cuts,cuts[1:]):
            mid=(lo+hi)/2;mult=sum((x-mid)%1<length for x in pts)
            if mult:total+=hi-lo
            mean+=mult*(hi-lo)
        return total,mean
    out=[]
    for n in (3,5,9,15,37,101):
        a=[Q(j,n) for j in range(n)];b=[Q(2*(j//2),n) for j in range(n)]
        pa,ma=occupancy(a,Q(1,2*n));pb,mb=occupancy(b,Q(1,2*n))
        check(pa==Q(1,2) and pb==Q(n+1,4*n) and ma==mb==Q(1,2),'exact odd sharp occupancy and intensity')
        out.append([n,str(pa),str(pb),str(mb)])
    return out


def words():
    rng=np.random.default_rng(57310); n=3;q=13;R=2;h=2*np.pi/q
    W=weyl(n);Qmat=unit(rng,n)
    x=2*np.pi*np.array([.0357,.2791,.8413]); coord=x/h; p=coord%1
    U=lambda angles,sgn:Qmat@np.diag(np.exp(1j*sgn*angles))@Qmat.conj().T
    tr=lambda x:np.trace(x,axis1=-2,axis2=-1)
    groups=[]
    for s in range(R+1):
        labs=np.array(list(itertools.product(range(n*n),repeat=s+1)))
        for sg in itertools.product((-1,1),repeat=s):
            def calc(angles,which=None):
                m=W[labs[:,0]].copy()
                for k,sign in enumerate(sg):
                    power=U(angles,sign)
                    if which is not None and which[0]==k:power=1j*sign*(Qmat[:,which[1]:which[1]+1]@Qmat[:,which[1]:which[1]+1].conj().T)@power
                    m=m@power@W[labs[:,k+1]]
                return tr(m)
            base=calc(x); deriv=np.zeros((len(labs),n),complex)
            for k in range(s):
                for j in range(n):deriv[:,j]+=calc(x,(k,j))
            check(np.max(abs(deriv))<=s+1e-12,'rank-one derivative bound')
            groups.append((sg,labs,base,deriv))
    H=sum(len(z[1]) for z in groups); remainder=0.;best=1e5;expect=np.zeros(H,complex);Dorig=np.array([min(xx,1-xx) for xx in p]);probpass=0.
    for mask in itertools.product((0,1),repeat=n):
        d=(np.array(mask)-p)*h; yy=x+d;prob=float(np.prod(np.where(mask,p,1-p)));tmp=[]; one=0.
        for sg,labels,base,deriv in groups:
            m=W[labels[:,0]].copy()
            for k,sign in enumerate(sg):m=m@U(yy,sign)@W[labels[:,k+1]]
            delta=tr(m)-base;lin=deriv@d;tmp.append(lin)
            remainder=max(remainder,float(np.max(abs(delta-lin))));one=max(one,float(np.max(abs(delta))))
        L=np.concatenate(tmp);expect+=prob*L;best=min(best,one)
        if np.max(abs(L))<=h*R*np.sqrt(n*np.log(8*H))+1e-12:probpass+=prob
    check(remainder<.5*n*h*h*R**2+1e-12 and np.max(abs(expect))<1e-12 and probpass>=.5,'all words/all rounding endpoints Taylor and unbiased derivative')
    return dict(N=n,clock_budget=R,grid_size=q,native_alphabet=n*n,all_signed_words=H,exhaustive_rounds=2**n,
                max_taylor_remainder=remainder,universal_remainder=.5*n*h*h*R**2,
                max_first_variation_expectation=float(np.max(abs(expect))),successful_hoeffding_mass=probpass,
                best_worst_unnormalized_word_error=best)


if __name__=='__main__':
    print(json.dumps(dict(physical=[physical(n) for n in (3,5,7)],tomography=tomography(),sharp_occupancy_exact=rational(),balanced_words=words()),indent=2))
