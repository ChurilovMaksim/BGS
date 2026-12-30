#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as R
import itertools as it, math,json,sys,argparse
from pathlib import Path
import numpy as np
from scipy.linalg import expm
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'signed-coproduct-recovered'))
from verify_native_signed_difference_level_coproduct import bare,symmat,symbol,weyl
def req(b,t):
    if not b:raise RuntimeError(t)
def phase_exact(N,M,j,k,d,u,l,bad=False):
    K=N-M;q=R(j,N);d0=d
    req((d0-j+k)%M==0,'source residue')
    p=R(u*(2*k-l),2*M)
    # Use exact ordinary rational half even for integer l.
    z=u*(q+(K*q-d0+R((1 if bad else -1)*l,2))/M)
    req((p-z).denominator==1,'negative sampled half phase')
def basef(K,q,d,dr=False):
    x=d-K*q
    # General residue-dependent, twisted smooth section, not just ground Gaussian.
    val=np.exp(-np.pi*x*x/K)*np.exp(2j*np.pi*(q+0.13*x))* (1+.11*x)* (1+.2j*(d%K))
    if dr:
        return np.exp(-np.pi*x*x/K)*np.exp(2j*np.pi*(q+0.13*x))* (1+.2j*(d%K))* ((1+.11*x)*(2*np.pi*x+2j*np.pi*(1-.13*K))-.11*K)
    return val
def sample(N,M,fun):
    j=np.arange(N)[:,None];k=np.arange(M)[None,:];q=j/N;out=np.zeros((N,M),complex)
    T=math.ceil((N+M+55)/M)
    for t in range(-T,T+1):out+=fun(q,j-k+t*M)
    return out/np.sqrt(N)
def C(n,c):
    j=np.arange(n);return np.diag(np.exp(2j*np.pi*c*j*j/(2*n)))
def F(n):
    j=np.arange(n);return np.exp(2j*np.pi*j[:,None]*j[None,:]/n)/np.sqrt(n)
def word(n):
    f=F(n);c=C(n,2);v=f@c@f.conj().T
    return f@f@v@c@v
def rawM(n):return np.exp(2j*np.pi*(3*n-1)/8)*bare(n)
def norm(a):return float(np.linalg.norm(a))
def sample_section_formula(N,M,fun,P=256):
    q=np.arange(N)[:,None]/N;p=np.arange(P)[None,:]/P
    A=fun(q,p)
    co=np.fft.fft(A,axis=1)/P
    out=np.zeros((N,M),complex)
    for d in range(-P//2,P//2):
        j=np.arange(N);k=(j-d)%M
        out[j,k]+=co[:,d%P]/np.sqrt(N)
    return out
def section(K,q,p):
    q,p=np.broadcast_arrays(q,p);v=np.zeros(q.shape,complex)
    # q may be extended through a few torus deck lifts.
    B=math.ceil(K*max(1,float(np.max(abs(q))))+25)
    for d in range(-B,B+1):v+=basef(K,q,d)*np.exp(2j*np.pi*d*p)
    return v
def four_lim(K,q,p):return np.exp(2j*np.pi*K*q*p)*section(K,-p,q)
def chirp_lim(K,q,p):return np.exp(-2j*np.pi*K*q*q)*section(K,q,p+2*q)
def bare_lim(K,q,p):
    q,p=np.broadcast_arrays(q,p)
    return np.exp(2j*np.pi*K*(3*q*q-8*q*p+6*p*p))*section(K,3*q-4*p,-2*q+3*p)
def gg(q,p,co):
    q,p=np.broadcast_arrays(q,p)
    v=np.zeros(q.shape,complex);a=v.copy();b=v.copy()
    for (u,l),c in co.items():
        w=c*np.exp(2j*np.pi*(u*q-l*p));v+=w;a+=2j*np.pi*u*w;b-=2j*np.pi*l*w
    req(max(np.max(abs(v.imag)),np.max(abs(a.imag)),np.max(abs(b.imag)))<1e-10,'real reflected symbol')
    return v.real,a.real,b.real
def kickcoords(K,q,p,t,co,steps=12):
    q,p=np.broadcast_arrays(q,p);q=q.copy();p=p.copy();phase=np.zeros(q.shape)
    def rhs(q,p):
        g,gq,gp=gg(q,p,co);return (-gp/(2*np.pi),gq/(2*np.pi),K*(g-q*gq))
    h=t/steps
    for _ in range(steps):
        a,b,c=rhs(q,p);d,e,f=rhs(q+h*a/2,p+h*b/2);g,i,j=rhs(q+h*d/2,p+h*e/2);k,l,m=rhs(q+h*g,p+h*i)
        q+=h*(a+2*d+2*g+k)/6;p+=h*(b+2*e+2*i+l)/6;phase+=h*(c+2*f+2*j+m)/6
    return q,p,phase
def case(N,M,co):
    K=N-M;f=lambda q,d:basef(K,q,d)
    X=sample(N,M,f);j=np.arange(N)[:,None];k=np.arange(M)[None,:]
    cov=0.
    for u,l in [(1,0),(0,1),(3,-2),(-2,3),(7,-4)]:
        H1=np.exp(2j*np.pi*u*(j+l/2)/N)*X[(j+l)%N,k]
        Y1=sample(N,M,lambda q,d:np.exp(2j*np.pi*u*(q+l/(2*N)))*f(q+l/N,d+l))
        H2=np.exp(2j*np.pi*u*(k-l/2)/M)*X[j,(k-l)%M]
        Y2=sample(N,M,lambda q,d:np.exp(2j*np.pi*u*(q+(K*q-d-l/2)/M))*f(q,d+l))
        cov=max(cov,norm(H1-Y1),norm(H2-Y2))
    req(cov<1e-10,'exact sampled signed covariance')
    A=symmat(N,co).toarray();B=symmat(M,co).toarray()
    H=N*A@X-M*X@B
    def HK(q,d):
        v=np.zeros(np.broadcast(q,d).shape,complex)
        for (u,l),c in co.items():
            w=f(q,d+l)
            v+=c*np.exp(2j*np.pi*u*q)*((K+2j*np.pi*u*(d+l-K*q))*w+l*basef(K,q,d+l,True))
        return v
    herr=norm(H-sample(N,M,HK))
    # Strong sampled comparisons, no m~N numerics.
    cf=norm(C(N,2)@X@C(M,2).conj().T-sample_section_formula(N,M,lambda q,p:chirp_lim(K,q,p)))
    ff=norm(F(N)@X@F(M).conj().T-sample_section_formula(N,M,lambda q,p:four_lim(K,q,p)))
    eta=lambda n:np.trace(word(n).conj().T@rawM(n))/n
    etaN,etaM=eta(N),eta(M)
    me=max(norm(rawM(N)-etaN*word(N)),norm(rawM(M)-etaM*word(M)))
    req(me<1e-9 and abs(abs(etaN)-1)<1e-10 and abs(abs(etaM)-1)<1e-10,'physical bare word scalar')
    be=norm(rawM(N)@X@rawM(M).conj().T/(etaN*etaM.conjugate())-sample_section_formula(N,M,lambda q,p:bare_lim(K,q,p)))
    # Exact scaled T_w action and limit on compact parameter family.
    terr=0.;tex=0.
    for u,l in [(N//2,-N),(2*N,-N//2),(-N,2*N-1)]:
        Y=np.exp(2j*np.pi*u*((j+l/2)/N-(k+l/2)/M))*X[(j+l)%N,(k+l)%M]
        E=sample(N,M,lambda q,d:np.exp(2j*np.pi*(u/M)*(d-K*q-K*l/(2*N)))*f(q+l/N,d))
        L=sample(N,M,lambda q,d:np.exp(2j*np.pi*(u/N)*(d-K*q-K*l/(2*N)))*f(q+l/N,d))
        tex=max(tex,norm(Y-E));terr=max(terr,norm(Y-L))
    req(tex<1e-9,'exact sampled compact translation')
    # Nonliteral finite full kick test, with independent continuum RK4 and Fourier quadrature.
    tau=.002
    UN=expm(1j*tau*N*A)@rawM(N);UM=expm(1j*tau*M*B)@rawM(M)
    def lifted(q,p,steps):
        q,p,phase=kickcoords(K,q,p,tau,co,steps)
        return np.exp(1j*phase)*bare_lim(K,q,p)
    approx=sample_section_formula(N,M,lambda q,p:lifted(q,p,12))
    refined=sample_section_formula(N,M,lambda q,p:lifted(q,p,24),384)
    qe=norm(approx-refined);req(qe<1e-7,'nonliteral numerical quadrature control')
    full=norm(UN@X@UM.conj().T/(etaN*etaM.conjugate())-refined)
    return dict(N=N,M=M,covariance_error=cov,generator_error=herr,chirp_limit_error=cf,fourier_limit_error=ff,bare_word_error=me,literal_bare_limit_error=be,compact_exact=tex,compact_limit_error=terr,nonliteral_full_error=full,nonliteral_quadrature_error=qe)
def gaussian_sampling():
    data=[]
    for N,M in [(5,3),(7,3),(21,19),(23,19),(81,79),(83,79)]:
        K=N-M;D=N*M;j=np.arange(N)[:,None];k=np.arange(M)[None,:];x0=M*j-N*k
        for rho in range(K):
            r=(pow(N,-1,K)*rho)%K;v=np.zeros((N,M))
            for a in range(-10,11):
                x=x0+D*a
                v+=(x%K==rho)*np.exp(-np.pi*x*x/(K*D))
            f=lambda q,d:(d%K==r)*np.exp(-np.pi*(N/M)*(d-K*q)**2/K)
            er=norm(v-np.sqrt(N)*sample(N,M,f))
            req(er<1e-10,'critical Gaussian exact section sampling')
            data.append(dict(N=N,M=M,rho=rho,error=er))
    return data
def compact_only():
    data=[]
    for K,ns in [(2,(81,161,321)),(4,(83,163,323))]:
        for N in ns:
            M=N-K;f=lambda q,d:basef(K,q,d)
            X=sample(N,M,f);j=np.arange(N)[:,None];k=np.arange(M)[None,:]
            ex=0.;lim=0.
            for u,l in [(N//2,-N),(2*N,-N//2),(-N,2*N-1)]:
                Y=np.exp(2j*np.pi*u*((j+l/2)/N-(k+l/2)/M))*X[(j+l)%N,(k+l)%M]
                E=sample(N,M,lambda q,d:np.exp(2j*np.pi*(u/M)*(d-K*q-K*l/(2*N)))*f(q+l/N,d))
                L=sample(N,M,lambda q,d:np.exp(2j*np.pi*(u/N)*(d-K*q-K*l/(2*N)))*f(q+l/N,d))
                ex=max(ex,norm(Y-E));lim=max(lim,norm(Y-L))
            req(ex<1e-8,'large compact exact phase')
            data.append(dict(N=N,M=M,exact=ex,limit=lim))
        rows=[x for x in data if x['N']-x['M']==K]
        req(rows[-1]['limit']<rows[0]['limit']*.6,'large compact convergence')
    return data
def clockchecks():
    rng=np.random.default_rng(1281);c=0
    for _ in range(120):
        n=int(rng.integers(3,12));th=rng.uniform(-np.pi,np.pi,n);w=rng.random(n);w/=sum(w)
        T=int(rng.integers(1,35));A=int(rng.integers(-300,301));seq=lambda m:float(abs(np.sum(w*np.exp(1j*m*th)))**2)
        left=sum(seq(A+j) for j in range(1,T+1))
        right=2*sum((1-abs(j)/(2*T))*seq(A+j) for j in range(-2*T+1,2*T))
        theta=th[:,None]-th[None,:];FW=np.abs(np.sum(np.exp(1j*theta[:,:,None]*np.arange(2*T)),axis=2))**2/(2*T)
        inte=2*np.sum(w[:,None]*w[None,:]*np.exp(1j*A*theta)*FW)
        req(left<=right+1e-9 and abs(inte-right)<1e-8,'shifted positive Fejer')
        c+=1
    # No pointwise decay from weak atomless limit: uniform spectral comb recurrent at its size.
    T=101;th=2*np.pi*np.arange(T)/T
    req(abs(np.mean(np.exp(1j*T*th)))>.999 and abs(np.mean(np.exp(1j*th)))<1e-10,'pointwise recurrence countercontrol')
    return c
def run():
    phases=0
    for N,M in [(5,3),(7,3),(9,7),(13,9)]:
        for j,k,u,l in it.product(range(N),range(M),range(-2,3),range(-2,3)):
            for h in (-1,0,1):
                phase_exact(N,M,j,k,j-k+h*M,u,l);phases+=1
    co=symbol();data=[]
    for K,ns in [(2,(21,41,81)),(4,(23,43,83))]:
        for N in ns:data.append(case(N,N-K,co))
    for K in (2,4):
        rows=[x for x in data if x['N']-x['M']==K]
        for tag in ('generator_error','chirp_limit_error','fourier_limit_error','literal_bare_limit_error','nonliteral_full_error'):
            req(rows[-1][tag]<rows[0][tag]*.7,('finite convergence witness',K,tag,rows))
    print(json.dumps(dict(exact_signed_phase_checks=phases,finite_sampled_cases=data,compact_large_cases=compact_only(),critical_gaussian_sampling=gaussian_sampling(),shifted_positive_fejer_checks=clockchecks(),literal_note='Bare limit only: literal 1e-80 kick is analytically included but numerically unresolvable; nonliteral .002 stress tests full kick.'),sort_keys=True))
def adverse(x):
    if x=='phase':phase_exact(7,3,1,1,0,1,1,True)
    elif x=='twist':
        q=.3;d=1;req(abs(basef(2,q+1,d)-basef(2,q,d))<1e-10,'false untwisted section')
    elif x=='fourier':
        q=.31;p=.27;req(abs(four_lim(2,q,p)-section(2,-p,q))<1e-10,'missing Fourier connection phase')
    elif x=='pointwise':
        T=101;req(abs(np.mean(np.exp(2j*np.pi*T*np.arange(T)/T)))<.5,'false pointwise decay')
    else:raise RuntimeError('unknown adverse')
    raise RuntimeError('adverse unexpectedly survived')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=('phase','twist','fourier','pointwise'));a=p.parse_args()
    adverse(a.adverse) if a.adverse else run()
