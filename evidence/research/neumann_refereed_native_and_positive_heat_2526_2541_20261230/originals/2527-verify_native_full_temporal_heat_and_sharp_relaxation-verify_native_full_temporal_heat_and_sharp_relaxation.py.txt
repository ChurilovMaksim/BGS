#!/usr/bin/env python3
"""Actual discrete unitary histories and sharp temporal-heat calendar, independent no-jump/conditioning controls."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from fractions import Fraction as R
import itertools,math,json,mpmath as mp
def req(b,t):
    if not b:raise RuntimeError(t)
def coef():
    r={0:R(1),1:R(1,2),-1:R(1,2),6:R(-1,4),-6:R(-1,4),8:R(-1,4),-8:R(-1,4),7:R(-1,2),-7:R(-1,2)}
    get=lambda k:r.get(k,R(0));co={}
    for k in range(-9,10):
        co[k,0]=(R(int(abs(k)==7),2)+get(k)/10-R(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in r:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(-4,1000));co[k,-1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(4,1000))
    return {d:ab for d,ab in co.items() if any(ab)}
CO=coef()
def bare(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    vals=sum(np.exp(-2j*np.pi*n*(3*j*j-2*j*(k+ell)+3*(k+ell)**2)/8) for ell in range(4))
    return np.exp(2j*np.pi*(3*n-1)/8+1j*np.pi/4)/(2*np.sqrt(n))*vals
def weyl(n,u,l):
    j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=np.exp(2j*np.pi*u*(j+l/2)/n);return v
def matrix(n,t):
    if not t:return bare(n)
    js=np.arange(n);row=[];col=[];vals=[]
    for (u,l),(a,b) in CO.items():
        row.extend(js);col.extend((js+l)%n);vals.extend(complex(a,b)*np.exp(2j*np.pi*u*(js+l/2)/n))
    A=coo_matrix((vals,(row,col)),shape=(n,n)).tocsr()
    req(np.max(abs((A-A.conj().T).toarray()))<1e-11,"true real symbol")
    return expm_multiply(1j*t*n*A,bare(n),traceA=1j*t*n*A.diagonal().sum())
def frame(n):
    j=np.arange(n);g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));g/=np.linalg.norm(g)
    q=np.stack([abs(np.fft.fft(g*np.roll(g,-l)))**2 for l in range(n)],axis=1)
    b=np.fft.ifft2(np.fft.fft2(q)**2).real/n; a=b[0,0];p=q*q/(n*a)
    req(abs(p.sum()-1)<1e-12 and b.max()<a+1e-12,'finite actual jump mass');return b,a,p
def exact_paths(U,W,prob,m):
    st=[(1.,np.eye(len(U),dtype=complex))]
    for _ in range(m):st=[(mu*pw,X@U@up) for mu,up in st for X,pw in zip(W,prob)]
    return sum(mu*abs(np.trace(up))**2 for mu,up in st)
def main():
    cc=dict(true_unitary_paths=0,distinct_static=0,wide_rate=0,conditional_interior=0,wrong_conditioning=0,negative_chronology=0,no_jump=0,allword=0,distinct_heat=0,clock_half=0,weighted_defect=0)
    er=dict(paths=0.,full=0.,conditional=0.,defect_ratio_max=0.);bare_log=[]
    for n in (3,5):
        d=np.arange(n);W=np.stack([weyl(n,u,l) for u,l in itertools.product(range(n),repeat=2)]);Z=W.reshape(n*n,-1).T/np.sqrt(n);b,a,p=frame(n)
        U=matrix(n,.0017);Q=Z.conj().T@np.kron(U,U.conj())@Z
        for s in (.05,.55,.92):
            # An alternative exact expansion: Fourier-compound the actual finite translation
            # distribution, then enumerate real products of one-body unitary matrices.
            pp=np.fft.ifft2(np.exp(s*a*(np.fft.fft2(p)-1))).real.ravel();req(min(pp)>-1e-13 and abs(sum(pp)-1)<1e-12,'Poisson translation probabilities')
            dp=np.exp(s*(b.ravel()-a));T=dp[:,None]*Q
            for m in ((1,2,3,4) if n==3 else (1,2,3)):
                x=exact_paths(U,W,pp,m);pred=np.trace(np.linalg.matrix_power(T,m));err=abs(x-pred);er['paths']=max(er['paths'],float(err));req(err<2e-10,'genuine one-body unitary path enumeration equals full heat trace');cc['true_unitary_paths']+=len(W)**m
                static=sum(pr*abs(np.trace(np.linalg.matrix_power(w@U,m)))**2 for w,pr in zip(W,pp));cc['distinct_static']+=int(abs(x-static)>1e-6)
                lower=np.exp(-s*a*m)*abs(np.trace(np.linalg.matrix_power(U,m)))**2;req(x+1e-10>=lower,'exact no-jump support');cc['no_jump']+=1
            q0=Q[1:,1:];bb=b.ravel()[1:];rho=np.exp(-s*a);V=np.diag(np.expm1(s*bb)/np.expm1(s*a));D=np.diag(rho+(1-rho)*np.diag(V))
            rad=np.hypot(np.minimum(d,n-d)[:,None],np.minimum(d,n-d)[None,:]).ravel()[1:];P=np.diag((rad<=max(1.45,.32*n)).astype(float));Vh=P@V@P;B0=P@q0@P;M=D@B0;I=np.eye(len(q0))
            for h,J in ((2,3),(3,3)):
                L=h*J;qpow=[np.linalg.matrix_power(q0,k) for k in range(L+1)];tot=np.zeros_like(q0);groups={};goodgroups={};pr_bad=0.
                for word in itertools.product((0,1),repeat=L):
                    mu=(1-rho)**sum(word)*rho**(L-sum(word));v=I.copy()
                    for bit in word:v=(V@q0 if bit else q0)@v
                    tot+=mu*v;bad=any(not any(word[k:k+h]) for k in range(0,L,h))
                    if bad:pr_bad+=mu
                    inds=[i+1 for i,yes in enumerate(word) if yes]
                    if not inds or inds[0]>h or inds[-1]<=L-h:continue
                    i,j=inds[0],inds[-1];v=Vh@qpow[i]
                    for step in range(i+1,j+1):
                        v=B0@v
                        if word[step-1]:v=Vh@v
                    v=qpow[L-j]@v
                    for y in ([groups] if bad else [groups,goodgroups]):
                        mass,arr=y.get((i,j),(0.,np.zeros_like(q0)));y[(i,j)]=(mass+mu,arr+mu*v)
                er['full']=max(er['full'],float(np.linalg.norm(tot-np.linalg.matrix_power(D@q0,L))));req(er['full']<2e-10,'complete noncommuting word average');cc['allword']+=2**L
                req(pr_bad<=J*rho**h+1e-11 and abs(pr_bad-(1-(1-rho**h)**J))<1e-11,'correct count independent blocks, not dates')
                for (i,j),(mass,v) in groups.items():
                    arr=qpow[L-j]@Vh@B0@np.linalg.matrix_power(M,j-i-1)@Vh@qpow[i]
                    er['conditional']=max(er['conditional'],float(np.linalg.norm(v/mass-arr)));req(er['conditional']<2e-9,'hard conditional endpoints orientation and all interior Wick probabilities');cc['conditional_interior']+=1
                    alt=qpow[L-j]@Vh@np.linalg.matrix_power(M,j-i-1)@B0@Vh@qpow[i]
                    cc['negative_chronology']+=int(np.linalg.norm(alt-arr)>1e-9)
                    if (i,j) in goodgroups:
                        mg,vg=goodgroups[i,j];cc['wrong_conditioning']+=int(np.linalg.norm(vg/mg-arr)>1e-8)
    for n in (41,77,121,201,289):
        b,a,p=frame(n);U,V=np.indices((n,n));rad=np.hypot(np.minimum(U,n-U),np.minimum(V,n-V));dest=(((3*U+2*V)%n)*n+(4*U+3*V)%n).ravel()
        P=sum(np.exp(-((U+i*n)**2+(V+j*n)**2)/n) for i in range(-2,2) for j in range(-2,2));P/=P[0,0]
        for s in (1e-6,.015,.1,.4,1.):
            D=np.exp(-s*(a-b));den=np.sqrt(np.maximum(0,(1-P*P)*(-np.expm1(-2*s*(a-b)))));ratio=np.sqrt(s)*(abs(D-P).ravel()[1:]/den.ravel()[1:]);req(ratio.max()<4 and np.isfinite(ratio).all(),'actual all-label defect factor uniformly normalized near s zero');er['defect_ratio_max']=max(er['defect_ratio_max'],float(max(ratio)));cc['weighted_defect']+=n*n-1
        strengths=(.025,.075,.22,.6,1.);half={};loc=np.arange(1,n*n);acc=np.zeros(n*n-1);loss=(a-b).ravel()
        for m in range(1,int(80*(math.log(n)+1/min(strengths)))+1):
            loc=dest[loc];acc+=loss[loc];worst=acc.min()
            for s in strengths:
                if s not in half and s*worst>=math.log(2):half[s]=m;cc['clock_half']+=1
            if len(half)==len(strengths):break
        req(len(half)==len(strengths),'actual bare complete singular-norm half clock')
        for s,m in half.items():
            req(s*a*m+1e-12>=math.log(2),'exact strength lower obstruction');bare_log.append(dict(n=n,s=s,half=m,scaled=m/(math.log(n)+1/s)))
    req(cc['distinct_static']>9 and cc['negative_chronology']>20 and cc['wrong_conditioning']>20,'nongeneric controls separate')
    return dict(status='PASS',scope='Actual periodized Gabor Weyl compound heat. Exact one-body histories at nonliteral physical stress 0.0017; large-level clock controls are bare cat comparators, not unperturbed BGS.',counts=cc,max_errors=er,allstate_bare_halftime=bare_log)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
