#!/usr/bin/env python3
"""Check the true common-parameter Matérn variance by independent raw words, direct native spectra and quadratures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[name]='1'
import itertools,json,math
from collections import Counter,defaultdict
import numpy as np
import scipy.linalg as la
from scipy.integrate import quad
from scipy.special import roots_legendre
C=Counter(); rng=np.random.default_rng(41309); G,W=roots_legendre(17)
def k(a,u):
    au=a*np.abs(u)
    return (1+au)*np.exp(-au)
def val(d):
    assert abs(np.imag(d))<2e-8*(1+abs(d))
    return float(np.real(d))
def sideint(u,v,a):
    r,d=sorted((abs(u),abs(v)));xx=(G+1)*r/2
    return 2*a**3*r*float(W@((r-xx)*(d-xx)*np.exp(-a*(r+d-2*xx))))
def kern(g,c,a):
    dw=c[:,None]*c.conj()[None,:];dg=g[:,None]-g[None,:]
    kv=k(a,g); var=val(np.sum(dw*(k(a,dg)-kv[:,None]*kv[None,:])))
    raw=val(np.sum(dw*k(a,dg)));mu=val(c@kv)
    current=val(c@(1j*g*np.exp(-a*abs(g))))
    upper=val(np.sum(dw*g[:,None]*g[None,:]*np.exp(-a*abs(dg))))
    assert abs(raw-mu*mu-var)<2e-9*(1+abs(var))
    return mu,var,current,upper
for a in (.013,.24,1.,2.1):
    g=np.array([-2.2,-1.7,-.8,-.52,-.1,0.,.07,.35,1.3,1.63,2.4])
    for u,v in itertools.product(g,repeat=2):
        rem=float(k(a,u-v)-k(a,u)*k(a,v)-a*a*u*v*np.exp(-a*(abs(u)+abs(v))))
        want=sideint(u,v,a) if u*v>0 else 0
        assert abs(rem-want)<6e-13,(a,u,v,rem,want)
        C['pointwise_rank_one_and_shore_covariance']+=1
def probes(g,c,kind):
    for x in (-1.12,-.17,0,.52,1.66):
        d=c*np.exp(1j*g*x);r=g[g>1e-12];cp=d[g>1e-12];assert np.all(np.diff(r)>0);start=np.r_[0,r[:-1]]
        for a in (.045,.41,1.25):
            mu,var,J,cur=kern(g,d,a);vals=0.
            for lo,hi in zip(start,r):
                xx=(G+1)*(hi-lo)/2+lo; diff=r[:,None]-xx[None,:]
                vals+=(hi-lo)/2*float(W@(abs(cp@(np.maximum(diff,0)*np.exp(-a*np.maximum(diff,0))))**2))
            assert abs(a*a*J*J+8*a**3*vals-var)<3e-9*(1+abs(var))
            assert a*a*J*J<=var+1e-10 and var<=a*a*cur+3e-9
            assert var>=8*a**3*abs(cp[-1])**2*quad(lambda u:u*u*math.exp(-2*a*u),0,r[-1]-start[-1])[0]-1e-10
            C[kind+'_grouped_shores_Poincare_and_edge']+=3
            # One shore only but no factor 2, or annihilating the derivative, is usually wrong.
            C['wrong_half_residual_detected']+=int(abs(4*a**3*vals)>1e-9)
            dg=g[:,None]-g[None,:];dw=d[:,None]*d.conj()[None,:]
            F0=val(sum(d));D=val(d@(1j*g));E=val(d@(-g*g))
            b1=val(d@(abs(g)**3))/3; b2=(val(np.sum(dw*abs(dg)**3))/3-2*F0*b1)
            t=a/16; M,V,_,_=kern(g,d,t)
            # Remainder |(1+y)e^-y - (1-y²/2+y³/3)| <= y^4/8 for y>=0.
            mrem=t**4*float(abs(d)@(g**4))/8
            qrem=t**4*float(np.sum(abs(dw)*dg**4))/8
            assert abs(M-F0-t*t*E/2-t**3*b1)<=mrem+3e-10
            assert abs(V-t*t*D*D-t**3*b2)<=qrem+2*abs(F0)*mrem+(M-F0)**2+5e-9
            C[kind+'_whole_cubic_moments']+=2
            z=cp[-1];b=a*r[-1]
            rawtail=(1+2*b)*2*np.real(z*z)-(1+b)**2*(2*z.real)**2
            predicted=-2*abs(z)**2*(1+2*b)-4*b*b*z.real**2
            assert abs(rawtail-predicted)<3e-12*(1+abs(rawtail)) and predicted<0
            C[kind+'_signed_largest_damping_polynomial']+=1
    return len(g)
for n in (1,2,4,8):
    for j in range(3):
        r=np.sort(rng.uniform(.25,2.9,n));c=rng.uniform(-1,1,n)+1j*rng.uniform(-1,1,n)
        probes(np.r_[-r[::-1],0,r],np.r_[c[::-1].conj(),3.4,c],'incommensurate_controls')
def native(n):
    z=np.exp(2j*np.pi*np.arange(n)/n);idx=np.arange(n);x=idx[:,None];y=idx[None,:]
    M=z[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/math.sqrt(n)
    t=2*np.pi*np.arange(64)/64;Q=t[:,None];P=t[None,:]
    sym=np.cos(7*Q)+(1-np.cos(7*Q))*(1+np.cos(Q))*(.1+np.sin(Q)/100+(-3*np.cos(P)+4*np.sin(P))/500)-.1
    mod=np.fft.fft2(sym)/sym.size;A=np.zeros_like(M)
    for u in range(-9,10):
        for v in range(-1,2):
            A[idx,(idx+v)%n]+=mod[u%64,v%64]*z[(u*(idx+pow(2,-1,n)*v))%n]
    assert la.norm(A-A.conj().T)<4e-13 and la.norm(A@M-M@A)>0.01 and la.norm(M.conj().T@M-np.eye(n))<1e-13
    alpha,Y=la.eigh(A);D=Y.conj().T@M@Y
    B=np.arange(1,2*n);w=16*np.maximum(0,1-4*abs(B/n-1.5))**2;mask=w>0
    return alpha,D,B[mask],w[mask]
def raw3():
    n=3;alpha,D,B,w=native(n);rows=defaultdict(complex)
    for m,wt in zip(B,w):
        t=defaultdict(complex)
        for word in itertools.product(range(n),repeat=int(m)):
            t[tuple(word.count(j) for j in range(n))]+=np.prod([D[word[i],word[(i+1)%m]] for i in range(m)])/n
            C['literal_n3_noncommutative_cyclic_paths']+=1
        for p,a in t.items():
            for q,b in t.items():
                rows[tuple(x-y for x,y in zip(p,q))]+=wt*a*b.conjugate()
                C['literal_n3_occupation_pairs']+=1
    vals=sorted((float(np.array(z)@alpha/n),v) for z,v in rows.items())
    fre=[];co=[]
    for g,c in vals:
        if fre and abs(g-fre[-1])<1e-11:co[-1]+=c
        else:fre.append(g);co.append(c)
    g=np.array(fre);c=np.array(co); assert np.max(abs(g+g[::-1]))<1e-10 and np.max(abs(c-c[::-1].conj()))<1e-12
    assert abs(g[-1]-max(B)*(max(alpha)-min(alpha))/n)<2e-12
    pp=D[-1,-1]*D[0,0].conjugate();assert abs(c[-1]-w[-1]*pp**int(B[-1])/n**2)<1e-13
    for s in np.linspace(-9,8,35):
        A=np.exp(1j*s*alpha/n)[:,None]*D;e=la.eigvals(A);F=w@abs(np.mean(e[:,None]**B,axis=0))**2
        assert abs(F-val(c@np.exp(1j*s*g)))<2e-13
        C['literal_n3_direct_matrices_vs_grouped_trace_words']+=1
    return g,c
g,c=raw3();probes(g,c,'literal_n3')
# True at nearby finite real strengths, including the literal center: n²10^-80
# lies below 2e-77 here. A global bound in this verifier controls that shift
# continuously in every real h rather than treating an identically bare family.
def F_J(s,alpha,D,B,w):
    n=len(alpha);A=np.exp(1j*s*alpha/n)[:,None]*D;R,Y=la.schur(A,output='complex')
    ev=np.diag(R);d=np.sum(abs(Y)**2*alpha[:,None],axis=0);p=ev[:,None]**B[None,:];q=p.mean(axis=0);dq=1j*(B/n)*(d@p/n)
    return float(w@abs(q)**2),float(2*w@np.real(q.conj()*dq))
def native41():
    n=41;al,D,B,w=native(n);bound=2*max(abs(al))*sum(w*B/n);cap=sum(w)
    assert n*n*1e-80*bound<1e-73 and 4*cap*bound*n*n*1e-80<1e-69
    # Composite Gauss-Legendre on [-80,80]; independent inner vs outer resolutions,
    # rigorously bounded omitted actual mean and centered-square tail (not an exact infinite quadrature).
    src={}; a=.6; sc=.23; p=lambda h:2*a**3/(math.pi*(a*a+h*h)**2); cc=lambda h:a/(math.pi*(a*a+h*h))
    out=[]
    for width in (.5,1.):
        T=np.arange(-80,80,width);h=(T[:,None]+(G+1)*width/2).ravel();ww=np.tile(W*width/2,len(T))
        r=np.array([F_J(z+sc,al,D,B,w) for z in h]);mu=np.dot(ww*p(h),r[:,0]);q=np.dot(ww*p(h),r[:,0]**2)
        J=np.dot(ww*cc(h),r[:,1]);K=np.dot(ww*cc(h),r[:,1]**2)
        out.append(np.array([mu,q,J,K]));C['literal_n41_genuine_full_clock_F_and_current_evaluations']+=len(h)
    assert np.max(abs(out[0]-out[1]))<2e-9
    mu,q,J,Q=out[0];tm=4*a**3/(3*math.pi*80**3);tJ=2*a/(math.pi*80)
    var=q-mu*mu;vLo=q-(mu+cap*tm)**2;vHi=q+cap**2*tm-mu**2
    assert vLo>0.1 and vHi-vLo<.03 and vHi<a*a*Q
    return dict(center_shift=sc,width=a,mean_truncated=format(mu,'.8f'),mean_tail_cap=format(cap*tm,'.3e'),variance_lower_tail_budget_only=format(vLo,'.7f'),variance_upper_tail_budget_only=format(vHi,'.7f'),Cauchy_positive_current_lower_truncated=format(a*a*Q,'.7f'),literal_tau_mean_change_bound='1e-73',literal_tau_variance_change_bound='1e-69',quadrature_crosscheck='coarse/fine agree < 2e-9; interval controls only the omitted tails')
for v in (.04,.4,1.2,2.,4.):
    for H in (17.,49.,113.):
        def sub(h):
            t=v*h
            if abs(t)<.08:return v**4*(1/24-t*t/720+t**4/40320-t**6/3628800)
            return (math.cos(t)-1+t*t/2)/(h**4)
        I=quad(sub,0,H,epsabs=2e-10,limit=250)[0]+v*v/(2*H)-1/(3*H**3)
        assert abs(I-math.pi*v**3/12)<1/(3*H**3)+9e-10
        C['direct_compensated_cubic_radiative_integrals']+=1
# Unique-degree two-shore Euler wedge, using arbitrary complex polynomial rows.
for d in range(1,10):
    for a in (.2,.33,1.):
        v=rng.uniform(-1,1,d)+1j*rng.uniform(-1,1,d);cc={0:1.}
        for j,z in enumerate(v,1):cc[j]=z;cc[-j]=z.conjugate()
        b=defaultdict(complex)
        for j,z in cc.items():
            for l,y in cc.items():b[j+l]+=z*y
        wedge=defaultdict(complex)
        for j in range(1,d+1):
            for l in range(1,2*d+1):
                k0=j*l*(1+a*j)*(1+a*l)
                wedge[(j,l)]+=k0*cc[j]*b[l].conjugate()
                wedge[(l,j)]-=k0*cc[j].conjugate()*b[l]
        exp=2*d*d*(1+a*d)*(1+2*a*d)*cc[d]*cc[d].conjugate()**2
        assert abs(wedge[d,2*d]-exp)<1e-8 and abs(exp)>0
        C['whole_rational_lattice_Euler_wedge_extreme']+=1
data=native41()
print(json.dumps(dict(counts=C,literal_N3_grouped_frequencies=len(g),literal_N41_true_positive_experiment=data,scope='Actual finite native and analytic kernel controls. No large-N fixed-width variance decay or BGS pin is asserted.'),sort_keys=True,indent=2))
