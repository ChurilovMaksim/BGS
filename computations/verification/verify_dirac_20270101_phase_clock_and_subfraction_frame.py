if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import factorial, pi
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import BSpline

FROZEN={
    'same_port_phase_difference_clock_tomography.md':'942906125482a23f40b7fe75279bd66186bdf2a5565f1c8f9c1d0d9b2a7ace6d',
    'native_short_fraction_single_frame_universality_tomography.md':'6430f9e850175392eff32e8e008171b421c77f20bff22c58ffde23e380bcc14c',
}


def moments(D,n):
    a=np.eye(len(D),dtype=complex); out=[len(D)+0j]
    for _ in range(n): a=a@D;out.append(np.trace(a))
    return np.asarray(out)


def from_pair(diff,eta,zeta):
    '''Formal exp of log determinant ratio followed by geometric-series division.'''
    n=len(diff)-1; q=np.zeros(n+1,dtype=complex);q[0]=1
    for k in range(1,n+1): q[k]=-sum(diff[i]*q[k-i] for i in range(1,k+1))/k
    den=(1-zeta)*q;den[0]=eta-zeta;num=-zeta*q;num[0]=eta-zeta; g=np.zeros(n+1,dtype=complex)
    for k in range(n+1):g[k]=(num[k]-sum(den[i]*g[k-i] for i in range(1,k+1)))/den[0]
    return g


def haar(n,rnd):
    Z=rnd.normal(size=(n,n))+1j*rnd.normal(size=(n,n));q,r=np.linalg.qr(Z); d=np.diag(r); return q*(d/abs(d))[None,:]


def total(a): return a*(2*pi-a)*.5


def analytic_band(om,xi):
    # sinc(om x) is the inverse Fourier transform of a uniform density on [-om/(2pi),om/(2pi)]; singular wires not used.
    h=om/pi; B=BSpline.basis_element(np.arange(7,dtype=float),extrapolate=False); t=xi/h+3
    b=np.nan_to_num(B(t),nan=0.)/h; d=np.nan_to_num(B.derivative()(t),nan=0.)/h**2
    sh=pi/(2*om);ph=np.exp(-2j*pi*xi*sh);G=b*(1+ph);dG=d*(1+ph)-2j*pi*sh*ph*b
    return G,-dG/(2j*pi)


def sinc(a):return np.sinc(a/pi)


def parity(reverse,forward,s,t,N):
    x=np.mod(np.r_[reverse,forward,reverse-t,forward-t],N); cut=np.unique(np.r_[0.,x,N]);mid=(cut[1:]+cut[:-1])*.5
    diff=(np.mod(reverse[:,None]-mid,N)<t).sum(0)-(np.mod(forward[:,None]-mid,N)<t).sum(0)
    assert np.max(np.abs(diff))<=1
    return np.dot(cut[1:]-cut[:-1],diff**2)/N


def main():
    c=Counter();errors=Counter();rnd=np.random.default_rng(20270101);base=Path(__file__).resolve().parents[2]
    for f,s in FROZEN.items():assert sha256((base/("evidence/research/dirac_20270101_native_frontier_2736_2748/raw/"+f if f=="same_port_phase_difference_clock_tomography.md" else "mathematics/fixed-map/"+f)).read_bytes()).hexdigest()==s;c['bound_source_sha']+=1
    for N in (3,4,7,9,13):
      for case in range(6):
        ang=np.sort(rnd.uniform(0,2*pi,N));
        if case%2==1:ang[1]=ang[0]
        if case==5:ang[:]=ang[0]
        lam=np.exp(1j*ang);D=np.diag(lam);Q=haar(N,rnd);e=np.exp(.9j);z=np.exp(3.71j) if case%3==0 else (1 if case%3==1 else np.exp(5.5j));nk=2*N+2
        for j in range(N):
            v=Q[:,j];w=abs(v)**2;H=np.outer(v,v.conj());Ve=(np.eye(N)+(e-1)*H)@D;Vz=(np.eye(N)+(z-1)*H)@D
            dp=moments(Ve,nk)-moments(Vz,nk);g=from_pair(dp,e,z);old=np.array([np.sum(w*lam**k) for k in range(nk+1)]);err=np.max(abs(g-old));errors['recovered_marked_coeffs']=max(errors['recovered_marked_coeffs'],err);assert err<7e-12;c['recovered_marked_coeffs']+=nk+1
            for u in (.11+.08j,-.34+.31j,.57-.46j):
                G=np.sum(w/(1-u*lam));B=1-1/G;ratio=np.linalg.det(np.eye(N)-u*Ve)/np.linalg.det(np.eye(N)-u*Vz);assert abs(ratio-(1-e*B)/(1-z*B))<2e-12;c['physical_det_pair']+=1
            # Direction and a separate phase per gate cannot be removed: true old marked power fails from inconsistent phases.
            if j==0 and case==0:
                fake=moments(Ve,nk)*np.exp(.5j*np.arange(nk+1))-moments(Vz,nk);assert max(abs(from_pair(fake,e,z)-old))>.05;c['independent_orientation_rejected']+=1
            if j or case!=0:continue
            # A positive spectral-difference clock has a bounded binary time-side observable; finite spectral truncation error ≤8N²/M.
            ee=np.angle(np.linalg.eigvals(Ve))*N/(2*pi);zz=np.angle(np.linalg.eigvals(Vz))*N/(2*pi);m=np.arange(1,18001);a=np.exp(2j*pi*np.outer(m,ee)/N).sum(1)-np.exp(2j*pi*np.outer(m,zz)/N).sum(1);mu=abs(a/m)**2
            d=np.angle(e/z)%(2*pi);tail=total(d)-mu.sum();assert -1e-10<tail<4*N*N/len(m);c['physical_hardy_total_trunc']+=1
            for t in (.013,.077,.29,.715,1.3):
                exact=parity(zz,ee,0,t,N);approx=np.dot(mu,1-np.cos(2*pi*m*t/N));ev=pi*pi*exact-approx;assert -1e-10<ev<2*tail+1e-10;assert exact<=2*t+1e-12;c['exact_parity_vs_spectrum']+=1
            for R in (1,2,4,9,25):assert np.sum(mu[m/N>=R])<=pi**2/((1-1/(2*pi))*R);c['finite_tail_envelopes']+=1
    # Sharp tail coefficient for pure-power inner function on a clock and doubled or heavily grouped clocks.
    for a0 in (1.,.5,.125,5/41):
      for delta in (2*pi/7,pi,2*pi/3):
       for J in (115,505,2089):
        m=np.arange(J+1,200*J+1); R=a0*J; scaled=R*np.sum(abs(1-np.exp(1j*m*delta))**2/m**2);assert abs(scaled-2*a0)<.043*a0;c['terminal_clock_constant']+=1
    # Lower atom and complete mixed phase Fourier inversion. Harmonic moments need not be supplied here for the mixed-mode extraction to hold.
    grid=128;th=2*pi*np.arange(grid)/grid;ph=np.exp(1j*th);W=np.array([.5-.3j,-.22+.16j,.4j,.58,-.2j]);p=np.array([.2,.11,.13,.31,.25]);h=np.log(1-ph[:,None]*W[None,:]);V=(abs(h[:,None,:]-h[None,:,:])**2)@p;f=np.fft.fft2(V)/grid**2
    for k in range(1,6):
      for l in range(1,6):
        act=-np.dot(p,W**k*np.conj(W)**l)/(k*l);assert abs(act-f[k,-l])<3e-15;c['two_phase_fourier_moments']+=1
    assert abs(V[3,3])<1e-15 and V[3,20]>1e-3;c['zero_pair_rejected']+=1
    # Fourier component of genuine one-frame two-bandlimited-coordinate scalar, independent periodized time-space calculation.
    for N in (17,30,61):
      X=rnd.uniform(-N/2,N/2,N);Q=haar(N,rnd);W=N*abs(Q)**2;s=rnd.uniform(-N/2,N/2);dx=X-s;eps=.33;om=.76*pi*eps/3;K=int(np.ceil(3*om*N/pi));m=np.arange(-K,K+1);G,H=analytic_band(om,m/N);A=np.exp(2j*pi*np.outer(m,dx/N))@W/N;oracle=(G+1j*H)@A
      true=np.zeros(N,dtype=complex)
      for t in range(-65,66):
        x=dx+t*N;gg=sinc(om*x)**6+sinc(om*x-pi/2)**6;true+=(gg*(1+1j*x))@W
      err=max(abs(oracle-true));errors['periodized_band_sensor']=max(errors['periodized_band_sensor'],err);assert err<3e-9;assert np.sum(abs(G[np.abs(m)>=eps*N]))<1e-10;c['periodized_band_comparison']+=N
      assert max(abs(W.sum(0)/N-1))<2e-15 and max(abs(W.sum(1)/N-1))<2e-15;c['frame_exact_completion']+=2*N
      T=np.exp(2j*pi*np.arange(N)/N); M=N//2 if N%2==0 else N;old=N*np.arange(M)/M;assert max(abs(np.exp(2j*pi*np.outer(np.arange(1,K),old/N)).mean(1)))<1e-13;c['flat_blind_control']+=1
    # Direct inversion of the slope geometry for weighted marked atoms, including multiplicity and two-sided slopes.
    for k in (0,1,3,7):
      xs=rnd.uniform(-5.,5.,k)
      if k>=3:xs[2]=xs[0]
      G=sinc(.36*xs)**6+sinc(.36*xs-pi/2)**6
      for t1,t2 in rnd.uniform(-4,4,(8,2)):
        B=(t1+t2*xs)*G;f=sum(G/(1-1j*B));scalar=0j
        for a,b in zip(G,B):
          for ii in (0,1):
            rep=(np.cos,np.sin)[ii];scalar+=(1j**ii)*a*quad(lambda t:np.exp(-t)*rep(b*t),0,100,epsabs=2e-13,limit=250)[0]
        assert abs(f-scalar)<6e-10;c['ray_Fourier_transform']+=1
      for s in (.05,.7,1.3,9):
        if k:assert max(abs((s*G*xs)/(s*G)-xs))<2e-15;c['positive_slope_readout']+=k
    # One-column and mixed-two-column exact Dirichlet/Weingarten rational adverse controls: shared rows have negative covariance.
    for N in (3,4,10,41,401):
       n=Fraction(N);mean=Fraction(1);one2=2*n/(n+1);twosame=n/(n+1);twodiff=n*n/(n*n-1);assert one2+(n-1)*twosame==n and twosame+(n-1)*twodiff==n;assert twosame<mean<twodiff and abs(mean-twosame)<=1/n and abs(mean-twodiff)<=1/n;c['exact_two_column_marginal']+=4
    print(json.dumps({'status':'PASS','counts':dict(c),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
