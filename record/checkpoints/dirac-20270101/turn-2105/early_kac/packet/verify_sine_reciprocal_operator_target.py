if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import hashlib, json, numpy as np
from scipy.special import roots_genlaguerre, gamma
from scipy.integrate import quad
R=np.random.default_rng(413751)
p=Path(__file__).with_name('sine_reciprocal_operator_target_fredholm_and_sharp_broad_calibration.md');sha='1bc7a754faa054d3820694ba1344d5451867968cdef1c147b63c278137dd409b';assert hashlib.sha256(p.read_bytes()).hexdigest()==sha

def unit(n):return np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]
def subsets(P,k):
    n=len(P);S=list(combinations(range(n),k));p=np.array([np.linalg.det(P[np.ix_(s,s)]).real for s in S]);assert np.min(p)>-1e-10 and abs(sum(p)-1)<1e-9
    return S,p
cum=0;worst=0.;vmax=0.
for n in range(2,10):
    for _ in range(15):
        Q=unit(n);k=int(R.integers(1,n));P=Q[:,:k]@Q[:,:k].conj().T;fs=R.uniform(-2,2,n);S,probs=subsets(P,k);z=np.array([sum(fs[list(s)]) for s in S]);mean=np.dot(probs,z);var=np.dot(probs,(z-mean)**2);fourth=np.dot(probs,(z-mean)**4);k4=fourth-3*var*var
        mat=Q.conj().T@np.diag(fs)@Q;A=mat[:k,:k];B=mat[:k,k:];D=mat[k:,k:];C=B@B.conj().T
        pred=np.linalg.norm(A@B-B@D,'fro')**2-2*np.trace(C@C).real
        assert abs(var-np.trace(C).real)<1e-9 and abs(k4-pred)<1e-8
        assert abs(k4)<=6*np.max(abs(fs))**2*var+1e-9;worst=max(worst,float(abs(k4-pred)));vmax=max(vmax,float(abs(var-np.trace(C).real)));cum+=1

# Direct finite reduced Palm determinant gamma integral vs exact conditional
# subset probabilities (synthetic finite DPP controls, not Sine limit evidence).
fd=0;fed=0.;lap=0
for n in (4,5,6,7):
    for _ in range(6):
        Q=unit(n);k=int(R.integers(2,n));P=Q[:,:k]@Q[:,:k].conj().T
        P0=P-np.outer(P[:,0],P[0,:])/P[0,0];assert abs(np.trace(P0)-(k-1))<1e-10
        S,probs=subsets(P,k);keep=[i for i,s in enumerate(S) if 0 in s];prob=probs[keep]/P[0,0].real;S0=[tuple(i for i in S[j] if i!=0) for j in keep]
        for s,pr in zip(S0,prob):assert abs(np.linalg.det(P0[np.ix_(s,s)]).real-pr)<1e-10
        H=.7;us=[.1,.4];ks=[1,2];grid=np.arange(n);f=lambda u:H/(np.pi*(H*H+(grid-u)**2));fs=[f(u) for u in us]
        dens=[[f0[0]+sum(f0[list(s)]) for s in S0] for f0 in fs]
        target=np.dot(prob,np.prod([(1+np.array(d))**(-k0) for d,k0 in zip(dens,ks)],axis=0))
        nodes=[roots_genlaguerre(24,k0-1) for k0 in ks];val=0.
        for i,s in enumerate(nodes[0][0]):
            for j,t in enumerate(nodes[1][0]):
                g=1-np.exp(-s*fs[0]-t*fs[1]);D=np.diag(np.sqrt(g));det=np.linalg.det(np.eye(n)-D@P0@D).real
                val+=nodes[0][1][i]*nodes[1][1][j]/(gamma(ks[0])*gamma(ks[1]))*np.exp(-s*fs[0][0]-t*fs[1][0])*det
        err=abs(val-target);assert err<1e-8;fed=max(fed,float(err));fd+=1
        for _ in range(4):
            st=R.uniform(0,5,2);g=1-np.exp(-st[0]*fs[0]-st[1]*fs[1]);D=np.diag(np.sqrt(g));direct=sum(v*np.prod(1-g[list(s)]) for v,s in zip(prob,S0));assert abs(direct-np.linalg.det(np.eye(n)-D@P0@D).real)<1e-10;lap+=1

# Exact Fourier-transform expressions and independent quadrature for Sine target variance.
cal=[]
for H in (.2,.5,1,2,5,10,20,50,100):
    b=2*np.pi*H
    conv=quad(lambda u:2*(1-u)*np.exp(-b*u),0,1,epsabs=1e-13)[0]
    mean=1/(np.pi*H)-conv;expected=-np.expm1(-b)/(2*np.pi*np.pi*H*H);assert abs(mean-expected)<1e-11
    var=quad(lambda u:2*u*np.exp(-2*b*u),0,1,epsabs=1e-14)[0]+np.exp(-2*b)/b;expectv=-np.expm1(-2*b)/(8*np.pi*np.pi*H*H);assert abs(var-expectv)<1e-11
    # Fourier of f*K: integral over band of e^{-b|ξ−v|}, explicitly piecewise.
    inside=lambda x:(-np.expm1(-b*(.5+x))-np.expm1(-b*(.5-x)))/b
    normband=2*quad(lambda x:inside(x)**2,0,.5,epsabs=1e-14)[0]
    normtotal=normband+(1-np.exp(-b))**2/b**3
    dvar=-normtotal+2*normband-conv**2;palmvar=var+dvar
    assert palmvar>=-1e-12
    assert abs(dvar)<=3/H**3
    # Through quadratic Taylor, error to true reciprocal target is O(H^-3).
    approx=.5-mean/4+(palmvar+mean**2)/8;scaled=(.5-approx)*np.pi**2*H*H
    cal.append([H,float(mean),float(var),float(dvar),float(scaled)])
assert abs(cal[-1][-1]-7/64)<.001
# Exact scalar Taylor remainder and target coefficient with rational arithmetic.
scalar=0
for den in range(1,40):
    for num in range(-den,80):
        d=F(num,den);assert 1/(2+d)==F(1,2)-d/4+d*d/8-d**3/(8*(2+d));scalar+=1
assert -F(1,8)+F(1,64)==-F(7,64)
out=dict(proof_sha256=sha,projection_fourth_cumulant_controls=cum,max_cumulant_error=worst,max_variance_error=vmax,finite_palm_gamma_fredholm_controls=fd,finite_palm_laplace_controls=lap,max_gamma_quadrature_error=fed,sine_broad_fourier_controls=len(cal),sine_broad_fixtures=cal,exact_reciprocal_taylor_controls=scalar,scope='finite projection DPP checks + analytic exact Sine target, no native convergence')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
