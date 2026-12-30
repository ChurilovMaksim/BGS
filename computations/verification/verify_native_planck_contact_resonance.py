#!/usr/bin/env python3
"""Actual Gaussian frame contraction, nonnormal resonances, kernels and negative controls."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm
from fractions import Fraction as R
import itertools, json, math
import mpmath as mp
def req(v,t):
    if not v:raise RuntimeError(t)
def err(a,b):return float(np.max(np.abs(np.array(a)-np.array(b))))
def positive(n,u,l):
    j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=np.exp(2j*np.pi*u*(j+l/2)/n);return v
def bare(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    vals=sum(np.exp(-2j*np.pi*n*(3*j*j-2*j*(k+ell)+3*(k+ell)**2)/8) for ell in range(4))
    return np.exp(2j*np.pi*(3*n-1)/8+1j*np.pi/4)/(2*np.sqrt(n))*vals
def gram(n,full=True):
    j=np.arange(n);g=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-8,9));g/=np.linalg.norm(g)
    ds=list(itertools.product(range(n),repeat=2))
    if full:
        W=np.array([positive(n,u,l) for u,l in ds]); WS=W.reshape(n*n,-1).T/np.sqrt(n);GG=W@g
    q=np.array([abs(np.fft.fft(g*np.roll(g,-l)))**2 for l in range(n)]).T
    b=np.fft.ifft2(np.fft.fft2(q)**2).real/n
    if not full:return b
    # True contact sum independent of Weyl-convolution coefficient.
    DD=(GG[:,None,:,None]*GG.conj()[None,:,None,:]).reshape(n**4,n*n).T/n
    label=abs(GG.conj()@GG.T)**2
    B=(DD*label.ravel())@DD.conj().T
    return WS,b,B,label
def symbol(n):
    rr={0:R(1),1:R(1,2),-1:R(1,2),6:R(-1,4),-6:R(-1,4),8:R(-1,4),-8:R(-1,4),7:R(-1,2),-7:R(-1,2)}
    get=lambda k:rr.get(k,R(0));co={}
    for k in range(-9,10):
        co[k,0]=(R(int(abs(k)==7),2)+get(k)/10-R(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in rr:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*rr[k]*R(-3,1000),sg*rr[k]*R(-4,1000))
            co[k,-1]=(sg*rr[k]*R(-3,1000),sg*rr[k]*R(4,1000))
    return sum(complex(a,b)*positive(n,*d) for d,(a,b) in co.items())
def radial(T,B,Q,mmax,tag,directed):
    Z=np.linalg.eigvals(T);s=-np.log(np.abs(Z));ang=Z/abs(Z);dim=len(Z)
    U=Q;D=np.eye(dim)-B;DT=np.linalg.eigvalsh(D);req(min(DT)>0,"positive soft multiplier")
    detErr=abs(sum(s)+sum(np.log(DT)));req(detErr<2e-11,tag+" determinant")
    rows=[];adverse=0
    for m in range(1,mmax+1):
        X=np.linalg.matrix_power(T,m);svs=np.linalg.svd(X,compute_uv=False)
        r2=sum((m*s)**2);sing2=sum(np.log(svs)**2)
        req(r2<=sing2+1e-10,"full nonnormal majorization")
        ve=np.sort(-m*s)[::-1];vs=np.sort(np.log(svs))[::-1]
        req(np.max(np.cumsum(ve)-np.cumsum(vs))<1e-10,"exterior products all leading ranks")
        lo=np.mean(np.exp(-2*m*s));hs=np.linalg.norm(X)**2/dim
        req(hs+1e-12>=lo>=np.exp(-2*m*np.mean(s))-1e-11,"Heisenberg radial lower hierarchy at finite m")
        L=np.trace(np.linalg.matrix_power(np.linalg.inv(T).conj().T,m))-np.trace(X)
        R0=sum(ang**m*(np.exp(m*s)-np.exp(-m*s)))
        req(abs(L-R0)<2e-9,tag+" reciprocal angle trace")
        wrong=np.trace(np.linalg.matrix_power(np.linalg.inv(T),m))-np.trace(X)
        adverse+=int(directed and abs(wrong-R0)>1e-5)
        rows.append((float(r2),float(sing2),float(hs)))
    return detErr,rows,adverse
def run():
    rng=np.random.default_rng(998)
    worst={'Weyl_diagonal':0.,'scalar_capacity':0.,'determinant':0.,'nonzero_net_time':0.};Nmat=[];neg=0;deep=0
    for n in (3,5,7,9,11):
        W,b,B,label=gram(n);dim=n*n;I=np.eye(dim);bell=np.eye(n).ravel()/np.sqrt(n)
        d=err(W.conj().T@B@W,np.diag(b.ravel()));worst['Weyl_diagonal']=max(d,worst['Weyl_diagonal']);req(d<1e-12,"full label contact vs two-ended Weyl convolution")
        d=err(label@np.ones(dim),n*np.ones(dim));worst['scalar_capacity']=max(d,worst['scalar_capacity']);req(d<1e-11 and min(np.linalg.eigvalsh(label-np.ones((dim,dim))/n))>-2e-12,"label scalar floor")
        req(err(B@bell,b[0,0]*bell)<1e-12,"Bell physical line separate")
        for stress in (0.,.019):
            U=expm(1j*stress*n*symbol(n))@bare(n)
            Q=np.kron(U,U.conj());req(err(Q@bell,bell)<1e-12,"physical fixed scalar vector")
            for centered in (0,1):
                BC=B-centered*I/n;T=(I-BC)@Q;det,rows,_=radial(T,BC,Q,5,"full",False)
                worst['determinant']=max(det,worst['determinant'])
                if centered:
                    deep+=int(np.min(-np.log(abs(np.linalg.eigvals(T))))<-.001)
                    scaled=(I-B/(1+1/n))@Q
                    req(err(T,(1+1/n)*scaled)<2e-13,"scaled centered contraction")
                P=W[:,1:];tc=P.conj().T@T@P;bc=P.conj().T@BC@P;qc=P.conj().T@Q@P
                req(err(T@P,P@tc)<3e-12,"actual Bell complement reducing")
                de,rc,_=radial(tc,bc,qc,3,"centered restriction",False)
                Nmat.append(dict(n=n,tau_stress=stress,label_centered=bool(centered),damping=float(-sum(np.log(abs(np.linalg.eigvals(T))))/n),raw_normal_gap=float(np.linalg.norm(T.conj().T@T-T@T.conj().T)),logmajorization_slack=rows[-1][1]-rows[-1][0]))
        # Negative: pair eigenvalues need not be reflection symmetric for a general complex unitary.
        X=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim));UU=np.linalg.qr(X)[0]
        _,_,a=radial((I-B)@UU,B,UU,4,"asymmetric unitary negative",True);neg+=a
    req(neg>=16 and deep>=3,"adverse cases actually distinguish wrong inverse and centered growth")
    mp.mp.dps=130;c=2*mp.polylog(2,mp.mpf('.5'))
    vals={}
    for n in (15,31,65,123,251):
        b=gram(n,False);j=np.arange(n);d=np.minimum(j,n-j);b0=.5*np.exp(-np.pi*(d[:,None]**2+d[None,:]**2)/(2*n))
        v=float(np.sum(-np.log1p(-b))/n);cc=float(np.sum(-np.log(1.-b+1/n))/n)
        vals[n]=[v,cc,err(b,b0)];req(abs(v-float(c))<.002,"determinant Gaussian rounding")
    # Bare tangent fixed-word convolution at the canonical diagonal. Numerical reciprocal product
    # vs positive normalized physical weave without assuming multipliers commute under nonlinear U.
    A=np.array([[3,2],[4,3]],dtype=int);ga=[]
    for p in range(1,10):
        M=np.linalg.matrix_power(A,p).astype(float);det=2+sum(M.ravel()**2);overlap=2/math.sqrt(det)
        req(overlap<=2*(3+2*math.sqrt(2))**(-p)+1e-15,"hyperbolic area lifetime")
        ga.append(overlap)
    return dict(status='PASS',scope='Original finite Gaussian source, true bare and nonliteral stress 0.019 for noncommutation. No floating-point resolution of literal tau or claimed direct numerical proof of asymptotic.',full_matrix_records=Nmat,centered_expansive_examples=deep,negative_wrong_inverse_generic=neg,whole_mass=str(c)[:34],centered_mass=str(c-1)[:34],tau0_tangent_overlaps=ga,determinant_approximations=vals,worst_errors=worst)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
