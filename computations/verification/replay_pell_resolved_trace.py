#!/usr/bin/env python3
"""Finite changing-coupling diagnostics for the resolved trace mesh.
No test at the physical fixed pin is claimed. All powers below are traces of
the actual ordered kicked matrix. Two finite Poisson sums compute the entire
damped time series and its clock-only subseries; an independent finite time
sum and a priori unitary tail bound cross-check both. Python, numpy, scipy.
"""
import argparse,json,math
import numpy as np
from scipy import integrate,linalg,sparse
from scipy.sparse.linalg import expm_multiply
SIG2=1650797/4000000

def check(p,msg):
    if not p:
        raise ArithmeticError(msg)

def pell(r):
    h,v=1,0
    for _ in range(r):
        h,v=h+2*v,h+v
    return h

def raw(n):
    j=np.arange(n)
    c=np.cos(14*np.pi*j/n)
    R=(1-c)*(1+np.cos(2*np.pi*j/n))
    diag=c+(R/10)+(R*np.sin(2*np.pi*j/n)/100)-.1
    inv2,inv8=pow(2,-1,n),pow(8,-1,n)
    rows=[j];cols=[j];vals=[diag]
    for ell in (-1,1):
        rows.append(j);cols.append((j+ell)%n)
        vals.append((-3-4j*ell)*R[(j+inv2*ell)%n]/1000)
    A=sparse.coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    x=j[:,None];y=j[None,:]
    z=np.exp(2j*np.pi*j/n)
    M=z[((-inv8)*(3*x*x-2*x*y+3*y*y))%n]/math.sqrt(n)
    eta=1 if n%4==1 else -1j
    check(abs(np.trace(M)-eta)<2e-12,"raw scalar phase")
    return M,A,eta

def abel(angs,logq):
    # Stable Poisson formula; return L(q) over all positive integer times.
    omq=-math.expm1(logq)
    omq2=-math.expm1(2*logq)
    q=math.exp(logq)
    n=len(angs)
    total=0.
    for block in np.array_split(angs,max(1,(n+127)//128)):
        ds=block[:,None]-angs[None,:]
        total+=np.sum(omq2/(omq*omq+4*q*np.sin(.5*ds)**2))
    return .5*(total/n**2-1)

def limiting_transform(s,ratio):
    return integrate.quad(lambda v:math.exp(-2*s*v-SIG2*(ratio*v)**2),0,np.inf,epsabs=1e-13)[0]

def bounded_prefix_screen(z,r,a,cap=8192):
    # All initial horizons through cap; not a numerical infinite supremum.
    powers=np.ones(len(z),dtype=complex)
    p=np.empty(2*cap,dtype=complex)
    for i in range(len(p)):
        powers*=z
        p[i]=np.mean(powers)
    m=np.arange(1,2*cap+1)
    oracle=np.where(m%r==0,np.exp(-.5*SIG2*(a*m/r)**2),0.)
    pref=r*np.cumsum(abs(p-oracle)**2)/m
    ep=r*np.cumsum(abs(abs(p[:cap])**2-oracle[:cap]**2))/m[:cap]
    joint=p[:cap]*p[1::2].conj()
    jp=r*np.cumsum(abs(joint-oracle[:cap]*oracle[1::2])**2)/m[:cap]
    check(float(jp.max())<=6*float(pref.max())+1e-10,"commensurate-ray prefix bound")
    return {'horizons_checked':cap,'max_prefix_signed_lr2':float(pref[:cap].max()),
            'worst_horizon_signed_lr2':int(pref[:cap].argmax()+1),
            'max_prefix_energy_l1':float(ep.max()),'max_prefix_joint_m_minus2m':float(jp.max())}

def row(r,n,M,A,eta,a,c,s,mode):
    t=a/math.sqrt(r)
    if a==0:
        # Exact dilation spectrum when unperturbed, retaining multiplicities.
        ds=[d for d in range(1,r+1) if r%d==0]
        cyc={}
        for d in ds:
            cyc[d]=(pell(d)-sum(e*b for e,b in cyc.items() if d%e==0))//d
        z=np.concatenate([np.tile(np.exp(2j*np.pi*np.arange(d)/d),k) for d,k in cyc.items()])
        check(len(z)==n,"unperturbed rank count")
    else:
        vals=linalg.eigvals(expm_multiply(1j*t*A,M),overwrite_a=True,check_finite=False)
        check(np.max(abs(abs(vals)-1))<2e-11,"unitary spectrum residual")
        z=(vals/abs(vals))/eta
    ang=np.angle(z)
    logq=-2*s*c/r
    total=c*abel(ang,logq)
    on=c*abel(r*ang,r*logq)
    off=total-on
    # Residual sqrt(eigenvalue roundoff) is not a certified numerical radius.
    # This analytic truncation bound is for the exact unitary sum, independent
    # of the unvalidated dense eigensolver.
    Mmax=int(math.ceil(math.log(5e-14*(-math.expm1(logq))/c)/logq))
    tail=c*math.exp((Mmax+1)*logq)/(-math.expm1(logq))
    check(tail<=5.001e-14,"truncation")
    current=np.ones(n,dtype=complex)
    energy=clock=tv=errsq=ref=0.
    compact_off=0.
    for m in range(1,Mmax+1):
        current*=z
        trace=np.mean(current)
        actual=abs(trace)**2
        w=c*math.exp(m*logq)
        if m%r==0:
            amp=math.exp(-.5*SIG2*(a*(m//r))**2)
            clock+=w*actual
        else:
            amp=0.
            if c*m/r<=2:
                compact_off+=c*actual
        ref+=w*amp*amp
        energy+=w*actual
        tv+=w*abs(actual-amp*amp)
        errsq+=w*abs(trace-amp)**2
    tol=1e-9+5*tail
    check(abs(energy-total)<tol and abs(clock-on)<tol and off>=-tol,"full and clock Poisson identities")
    check(abs(total-ref)<=tv+tol and tv<=errsq+2*math.sqrt(errsq*ref)+tol,"signed amplitude/TV implication")
    if mode=='bare':
        check(errsq<.10 and abs(on-c/math.expm1(2*s*c))<2e-10,"exact bare clock weight")
    mesh_lim=ref if c==1 else limiting_transform(s,a/c)
    extra={}
    if mode=='nonzero_a':
        extra['prefix_screen']=bounded_prefix_screen(z,r,a)
        scales=[r/(16*n), r/n, math.sqrt(r), float(r*r)]
        scalecheck=[]
        for cc in scales:
            damp=-2*s*cc/r
            en=cc*abel(ang,damp)
            co=cc*abel(r*ang,r*damp)
            check(en>=-1e-10 and co<=en+1e-10,"positive multiscale subseries")
            scalecheck.append([cc,en,co])
        extra['resolution_screen_[c,full,clock]']=scalecheck
    return {**extra,'scope':'varying coupling; bare control only if a=0','r':r,'N':n,'case':mode,
            's':s,'a':a,'c':c,'kappa':a*n/r,'t':t,'max_time_checked':Mmax,
            'analytic_weighted_tail_upper':tail,'full_Abel':total,'clock_only_Abel':on,
            'off_clock_Abel':off,'finite_reference_Abel':ref,
            'continuum_or_fixed_mesh_prediction':mesh_lim,
            'signed_weighted_l2_error_direct':errsq,'energy_weighted_TV_direct':tv,
            'compact_offclock_v_le_2':compact_off,
            'abs_full_Poisson_minus_direct':abs(total-energy),'abs_clock_Poisson_minus_direct':abs(on-clock)}

def sampling_check():
    # A nonconstant trigonometric Fourier-error field. Check (4) on each
    # time bin against explicitly integrated (real, complex) affine d_l H1.
    checks=0
    max_fr=0.
    for r in (3,5,7,9,15):
        ii=np.arange(r)
        A=np.cos(2*np.pi*ii/r)+1j*np.sin(4*np.pi*ii/r)
        B=np.cos(6*np.pi*ii/r)-.3j*np.cos(2*np.pi*ii/r)
        af=np.fft.ifft(A);bf=np.fft.ifft(B)
        for c in (.07,.5,1.,2.3):
            for h in (0,1,7):
                m=np.arange(1,math.ceil((h+1)*r/c)+1)
                v=c*m/r
                ids=(v>=h)&(v<h+1)
                lhs=c*np.sum(abs(af[m[ids]%r]+v[ids]*bf[m[ids]%r])**2)
                mean_h1=np.mean(abs(A)**2+2*(h+.5)*np.real(A*np.conj(B)) +
                                ((h*h+h+1/3)+1)*abs(B)**2)
                rhs=2*(1+c)*mean_h1
                check(lhs<=rhs+1e-11,"sampling estimate")
                max_fr=max(max_fr,float(lhs/rhs));checks+=1
    return {'affine_discrete_Fourier_Sobolev_checks':checks,'maximum_sample_to_bound_ratio':max_fr}

def profile_controls():
    # A non-Gaussian and non-centered gamma=uniform[0,2], with small
    # level-specific shifts so signed errors do not collapse to a zero-mode
    # test. Atomic example tests the actual failure at T=r^2.
    rows=[]
    for r in (5,11,23,47):
        n0=4*r+1; cap=4*r*r; a=.7
        l=np.arange(r)
        vel=2*(np.arange(n0)+.5)/n0
        shift=np.sin(2*np.pi*l/r)/r
        cumsum=0.; worst=0.
        for m in range(1,cap+1):
            u=a*m/r
            trace=np.mean(np.exp(1j*u*vel))*np.mean(np.exp(2j*np.pi*(m%r)*l/r+1j*u*shift))
            target=np.exp(1j*u)*np.sinc(u/np.pi) if m%r==0 else 0.
            cumsum+=abs(trace-target)**2
            worst=max(worst,r*cumsum/m)
        v=np.arange(1,r+1)/r
        atomic=float(np.mean((1-np.cos(v))**2))
        low=1.5-2*math.sin(1)+math.sin(2)/4
        check(low>0.04 and atomic>=low-1e-14,"atomic counterexample Riemann sum")
        rows.append([r,cap,worst,atomic])
    return {'scope':'abstract controls; neither is the physical map',
            'uniform_profile_max_prefix_and_atomic_counterexample_[r,T,err,atomic]':rows,
            'atomic_limit':low}

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--indices',type=int,nargs='*',default=[5,7,9])
    ns=ap.parse_args()
    if any(r not in (5,7,9) for r in ns.indices):
        ap.error("finite dense cap r=5,7,9")
    print(json.dumps(sampling_check()),flush=True)
    print(json.dumps(profile_controls()),flush=True)
    for r in ns.indices:
        n=pell(r)
        M,A,eta=raw(n)
        cases=[(0.,1.,'bare'),(.8,1.,'nonzero_a'),(1/r,1/r,'a_vanishing_resolved')]
        if r==5: # longer-than-Heisenberg comparison (kappa=1/4 at this N)
            cases.append((r/(4*n),r/(4*n),'post_Heisenberg_control'))
        for a,c,mode in cases:
            print(json.dumps(row(r,n,M,A,eta,a,c,.8,mode)),flush=True)
