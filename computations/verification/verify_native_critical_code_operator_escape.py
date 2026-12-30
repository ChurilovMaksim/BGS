#!/usr/bin/env python3
"""Actual native bare matrices, analytic line Gaussians and arbitrary-gcd signed code checks."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as R
import itertools, math, random, json
import numpy as np
from scipy.linalg import expm
import mpmath as mp
def req(b,tag):
    if not b: raise RuntimeError(str(tag))
def e(t):return np.exp(2j*np.pi*t)
def W(n,u,l):
    nn=abs(n);sg=1 if n>0 else -1
    j=np.arange(nn);v=np.zeros((nn,nn),complex);v[j,(j+sg*l)%nn]=e(u*(j+sg*l/2)/nn)
    return v
def four(n):
    j=np.arange(n);return e(j[:,None]*j[None,:]/n)/np.sqrt(n)
def chirp(n,c):
    j=np.arange(n);return np.diag(e(c*j*j/(2*n)))
def word(n):
    F=four(n);C=chirp(n,2);a=F@C@F.conj().T
    return F@F@a@C@a
def raw(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    vals=sum(e(-n*(3*j*j-2*j*(k+ell)+3*(k+ell)**2)/8) for ell in range(4))
    return e((3*n-1)/8)*np.exp(1j*np.pi/4)/(2*np.sqrt(n))*vals
# Native Fourier coefficients from the exact corrected-symbol table.
def coefficients():
    rr={0:R(1),1:R(1,2),-1:R(1,2),6:R(-1,4),-6:R(-1,4),8:R(-1,4),-8:R(-1,4),7:R(-1,2),-7:R(-1,2)}
    get=lambda k:rr.get(k,R(0));co={}
    for k in range(-9,10):
        co[k,0]=(R(int(abs(k)==7),2)+get(k)/10-R(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in rr:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*rr[k]*R(-3,1000),sg*rr[k]*R(-4,1000))
            co[k,-1]=(sg*rr[k]*R(-3,1000),sg*rr[k]*R(4,1000))
    co={d:ab for d,ab in co.items() if any(ab)}
    req(sum(abs(a)+abs(b) for a,b in co.values())<4 and max(u*u+l*l for u,l in co)<=82,"exact coefficient budget")
    return {d:complex(a,b) for d,(a,b) in co.items()}
def coefmat(n,co):return sum(c*W(n,*d) for d,c in co.items())
# Represent c exp(-pi a y²+2pi i b y), Re a>0. All transforms analytic.
def Fline(p,sg=-1):
    a,b,c=p;return (1/a,sg*1j*b/a,c/np.sqrt(a)*np.exp(-np.pi*b*b/a))
def Cline(p,n):
    a,b,c=p;return a+1j*n,b,c
def Mline(p):
    def arrow(p): return Fline(Cline(Fline(p,1),2))
    return Fline(Fline(arrow(Cline(arrow(p),2))))
def Vline(p,d,t):
    a,b,c=p;u,l=d;x=t*l
    return a,b+1j*a*x-u*t,c*np.exp(-np.pi*a*x*x+2j*np.pi*b*x-1j*np.pi*u*t*x)
def sample(N,M,p):
    a,b,c=p;K=N-M;eta=np.sqrt(K/(N*M));sigma=np.sqrt(N/(M*K))
    j,k=np.indices((N,M));d0=j-k;Y=np.zeros((N,M,K),complex)
    m=-b.imag/a.real; R0=math.sqrt(65/(np.pi*a.real));y0=sigma*(d0-K*j/N)
    zmin=math.floor((m-R0-y0.max())/(sigma*M))-1;zmax=math.ceil((m+R0-y0.min())/(sigma*M))+1
    for z in range(zmin,zmax+1):
        d=d0+M*z;y=y0+sigma*M*z
        Y[j,k,d%K]+=np.sqrt(eta)*c*np.exp(-np.pi*a*y*y+2j*np.pi*b*y)
    return Y.reshape(N*M,K)
def two(A,B,T):
    # B is the actual second tensor factor, not its adjoint.
    n,m=len(A),len(B);return np.einsum('aj,bk,jkr->abr',A,B,T.reshape(n,m,-1),optimize=True).reshape(n*m,-1)
def flat(x):return float(np.max(np.abs(x)))
def op(x):return float(np.linalg.norm(x,2))
def radius():
    mp.mp.dps=145
    L=3+2*mp.sqrt(2);Sm=mp.eye(2);BB=mp.matrix([[3,2],[4,3]])
    def f(p):
        a,b=p;return 1/a,b/mp.sqrt(a)
    def c(p):
        a,b=p;return a+2j,b
    def arrow(p):return f(c(f(p)))  # h is even, F^- and its inverse coincide here.
    p=(mp.mpc(1),mp.root(2,4));worst=mp.mpf(0)
    for j in range(1,41):
        p=f(f(arrow(c(arrow(p)))));Sm*=BB
        b=mp.root(2,4)*p[1]/mp.sqrt(1+p[0]);frob=sum(Sm[i,j]**2 for i in range(2) for j in range(2))
        expected=2/mp.sqrt(2+frob);worst=max(worst,abs(abs(b)**2/expected-1))
        req(abs(abs(b)**2/expected-1)<mp.mpf('1e-77'),"line Gaussian modulus at large clock")
    cap=mp.sqrt(2)*L**(-mp.mpf(39)/2)+5000*mp.mpf('1e-80')*L**78
    req(cap<mp.mpf('2e-15') and 5000*mp.mpf('1e-80')*L**2<mp.mpf('2e-75'),"literal rational safe bands")
    return {'native39_bound':mp.nstr(cap,22),'native1_error':mp.nstr(5000*mp.mpf('1e-80')*L**2,22),'gaussian_relative_error_up_to_40':mp.nstr(worst,6)}
def run():
    rng=random.Random(99534);co=coefficients();controls=dict(rational=0,wrong_sign=0,mesh=0,noncoprime_pairs=0,wrong_Wphase=0,wrong_fourier=0,word=0,nontrivial_center=0,kick_coordinates=0,finite_duhamel=0,increasing_rank=0)
    for _ in range(2500):
        m=rng.randrange(3,60,2);k=rng.randrange(2,90,2);n=m+k
        j,jp,d,dp=[rng.randint(-300,300) for i in range(4)]
        left=R(j*jp,n)-R((j-d)*(jp-dp),m);C=R(d*dp,k);Y=R((n*d-k*j)*(n*dp-k*jp),n*m*k)
        req(left==C-Y,"exact signed polarization")
        controls['wrong_sign']+=int(left!=C+Y)
        p=R(m,n*k);q=R(n,m*k);pq=R(1,k)
        req(n*n*p==m*m*q and n*(pq-p)==1 and n*p-m*q==-1 and n*(q-2*pq+p)==R(k,m),"cancelled linear and signed quadratic scales")
        req(R(n-k,k)-R(m,k)==0,"dual phase lifts");controls['rational']+=1
        rr=rng.randrange(k);zs=set()
        for jj in range(n):
            for z in (-1,0,1):zs.add(n*z-jj)
        req(len(zs)==3*n and max(zs)-min(zs)==3*n-1,"single Fourier mesh");controls['mesh']+=1
    samples=[(5,3),(7,5),(9,3),(13,7),(15,9),(21,3),(21,15),(35,15),(49,7),(63,9),(105,15),(65,63)]
    worst={key:0. for key in ('Fourier','chirp','word','Weyl','generator','actual_bare_word','finite_Duhamel_excess','Gram')}
    rows=[];h0=(1+0j,0j,2**.25);ph=(.82+.37j,.19-.12j,.91+.2j)
    for N,M in samples:
        K=N-M;h=math.gcd(N,M);controls['noncoprime_pairs']+=int(math.gcd(h,K//h)>1);controls['increasing_rank']+=int(K>=18)
        IN,IM=np.eye(N),np.eye(M);FN,FM,FK=map(four,(N,M,K));BN,BM,BK=map(word,(N,M,K))
        RN,RM=raw(N),raw(M);xn=np.trace(BN.conj().T@RN)/N;xm=np.trace(BM.conj().T@RM)/M;chi=xn*xm.conjugate()
        er=max(op(RN-xn*BN),op(RM-xm*BM));worst['actual_bare_word']=max(worst['actual_bare_word'],er);req(er<1e-10,"ordinary original comb vs word and true scalar")
        AN,AM,AK=map(lambda n:coefmat(n,co),(N,M,K));Hm=coefmat(-M,co)
        req(flat(AN-AN.conj().T)<1e-11 and flat(Hm-AM.conj())<1e-11,"Hermitian & negative signed factor")
        cur=lambda t:N*two(AN,IM,t)-M*two(IN,Hm,t)
        A=sample(N,M,ph);T=sample(N,M,h0);g=T.conj().T@T
        w,v=np.linalg.eigh(g);req(min(w)>1e-4,"critical sample full rank")
        G=(v*(w**-.5))@v.conj().T;J=T@G;worst['Gram']=max(worst['Gram'],op(g-np.eye(K)))
        AA=two(FN,FM.conj(),A);AF=sample(N,M,Fline(ph))@FK
        aa=op(AA-AF);worst['Fourier']=max(worst['Fourier'],aa);req(aa<2e-11,"exact signed mixed Fourier and Poisson")
        controls['wrong_fourier']+=int(op(AA-sample(N,M,Fline(ph,1))@FK)>.01)
        z=op(two(chirp(N,2),chirp(M,2).conj(),A)-sample(N,M,Cline(ph,2))@chirp(K,2))
        worst['chirp']=max(worst['chirp'],z);req(z<1e-11,"exact chirp")
        pp=Mline(ph);B=two(BN,BM.conj(),A);z=op(B-sample(N,M,pp)@BK)
        worst['word']=max(worst['word'],z);req(z<2e-10,"full squeezed signed word");controls['word']+=1
        t1=math.sqrt(M/(N*K));t2=math.sqrt(N/(M*K));vs=[(1,0),(0,1),(1,1),(-3,1),(7,-1)]
        for d in vs:
            Pm=sample(N,M,Vline(ph,d,t2))@W(K,*d);Pn=sample(N,M,Vline(ph,d,t1))@W(K,*d)
            p0=two(W(N,*d),IM,A);p1=two(IN,W(-M,*d),A)
            zz=max(op(p0-Pn),op(p1-Pm));worst['Weyl']=max(worst['Weyl'],zz);req(zz<1e-11,"true signed one-shore shifts")
            controls['wrong_Wphase']+=int(op(p1-two(IN,W(M,*d),A))>.01);controls['kick_coordinates']+=2
        full=sum(c*(N*sample(N,M,Vline(ph,d,t1))-M*sample(N,M,Vline(ph,d,t2)))@W(K,*d) for d,c in co.items())
        z=op(cur(A)-full);worst['generator']=max(worst['generator'],z);req(z<5e-9,"complete native signed kick intertwinement")
        obs={}
        for stress in (0.,.00031):
            UN=expm(1j*stress*N*AN)@RN;UM=expm(1j*stress*M*AM)@RM;UC=expm(1j*stress*K*AK)@BK;phi=h0
            rawStep=T.copy();center=np.eye(K);cumulative=0.
            for j in (1,2):
                phi=Mline(phi);S=sample(N,M,phi);rawStep=two(UN,UM.conj(),rawStep);center=UC@center
                cumulative+=stress*op(cur(S)-S@(K*AK))
                Z=chi**j*S@center;excess=op(rawStep-Z)-cumulative
                worst['finite_Duhamel_excess']=max(worst['finite_Duhamel_excess'],excess);req(excess<2e-9,"true finite whole-code raw telescoping")
                controls['finite_duhamel']+=1
                compressed=J.conj().T@rawStep@G;sing=np.linalg.svd(compressed,compute_uv=False)
                obs[f'{stress}_{j}']=[float(min(sing)),float(max(sing))]
                controls['nontrivial_center']+=int(op(J.conj().T@rawStep@G-np.eye(K)*np.trace(compressed)/K)>.04)
        rows.append(dict(N=N,M=M,gcd=h,shared=h>1 and math.gcd(h,K//h)>1,return_bands=obs))
    req(controls['noncoprime_pairs']>=3 and controls['wrong_fourier']>=10 and controls['wrong_sign']>=2000 and controls['wrong_Wphase']>=20 and controls['nontrivial_center']>=15,"adverse controls effective")
    return dict(status='PASS',scope='Actual finite bare Gauss and generator plus explicitly nonliteral stress 0.00031; literal tau bound evaluated at 145-digit precision, not by resolving double matrix tiny kick.',counts=controls,max_errors=worst,high_precision=radius(),samples=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
