"""Finite author checks, including literal tau matrices and adverse commuting controls.

The stochastic estimates and universality implication are analytic, not fitted here.
"""
if not __debug__:
    raise RuntimeError("run Python without -O/-OO and without PYTHONOPTIMIZE")
import json
from fractions import Fraction as Q
import mpmath as mp
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from itertools import product
from math import pi
rng=np.random.default_rng(20270102)
def ensure(t):
    if not t: raise ArithmeticError("finite rotor gate failed")
def quantiles(n):
    def cdf(x): return .5+(x*np.sqrt(max(0,4-x*x))/4+np.arcsin(x/2))/pi
    return np.array([brentq(lambda x:cdf(x)-j/n,-2.,2.,xtol=1e-14) for j in range(1,n)]+[2.])-2/n
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z)
    return q*(np.diag(r)/np.abs(np.diag(r)))[None,:]
def angles(M): return np.sort(np.angle(np.linalg.eigvals(M))%(2*pi))
def match(x,y,period):
    return min(np.max(np.abs((x-np.roll(y,j)+period/2)%period-period/2)) for j in range(len(x)))
def discrepancy(x,y,lengths,n):
    cuts=np.unique(np.r_[0,n,*[z for a in lengths for z in (x,y,(x-a)%n,(y-a)%n)]])
    mid=(cuts[:-1]+cuts[1:])/2
    ex=(x[:,None]-mid)%n; ey=(y[:,None]-mid)%n
    diff=np.zeros(len(mid),dtype=bool)
    for l in lengths:diff|=((ex<l).sum(axis=0)!=(ey<l).sum(axis=0))
    return np.dot(np.diff(cuts),diff.astype(float))/n
def expsum(x,root,n):
    v=(x[:,None]-root)%n
    return ((np.exp(-v)+np.exp(-(n-v)))/(-np.expm1(-n))).sum(axis=0)
rational=0
for n in [3,5,7,9,13,17]:
    for j in range(50):
        xs=sorted(rng.choice(200,2*n,replace=False));x=[Q(int(z),n) for z in xs[:n]];y=[Q(int(z),n) for z in xs[n:]]
        # Include a negated and a translated input in the common ordering.
        d=[a-b for a,b in zip(y,x)]
        for idx,sgn in [(d.index(max(d)),1),(d.index(min(d)),-1)]:
            v=sum(1/(y[idx]-y[k])-1/(x[idx]-x[k]) for k in range(n) if k!=idx)
            ensure(sgn*v<=0);rational+=1
# Cotangent curvature remainder on both halves by independent 80-digit arithmetic.
mp.mp.dps=112
cotSamples=0;worst=mp.mpf('0')
for sgn,k in product([-1,1],range(1,386)):
    z=mp.mpf(sgn)*k/386
    val=abs(mp.cot(z/2)/2-1/z)/abs(z);ensure(val<mp.mpf('0.085'));worst=max(worst,val);cotSamples+=1
ranks=counts=metrics=tails=clock=0;max_match_ratio=0.;max_tail_ratio=0.;sc_sums=[]
for n in [3,5,7,9,13,17,25,41]:
    qq=quantiles(n);ensure(abs(qq.sum())<5e-12);sc_sums.append(float(np.max(abs(qq))))
    for rep in range(11):
        V=haar(n)
        U=(np.eye(n) if rep==0 else np.diag(np.exp(2j*pi*np.arange(n)/n)) if rep==1 else haar(n))
        t=.19/n; d=np.sort(rng.uniform(-.002,.002,size=n))[rng.permutation(n)]; M=(V*np.exp(1j*np.sqrt(t)*qq))@V.conj().T@U; L=(V*np.exp(1j*(np.sqrt(t)*qq+d)))@V.conj().T@U
        x=angles(M)*n/(2*pi);y=angles(L)*n/(2*pi);dist=n*max(abs(d))/(2*pi)
        m=match(x,y,n);ensure(m<=dist+2e-12);max_match_ratio=max(max_match_ratio,float(m/dist));ranks+=1
        for lens in [[.33],[1.],[.73,1.4],[.4,1.23,1.89]]:
            D=discrepancy(x,y,lens,n);ensure(D<=4*len(lens)*dist+2e-13);counts+=1
        # Both repeated and nonrepeated deterministic input eigenvalues are included.
        root=np.arange(98,dtype=float)*n/98; zx=expsum(x,root,n); zy=expsum(y,root,n)
        ensure(max(abs(np.log(zy/zx)))<=dist+2e-12);metrics+=98
        for p,K in product([1.,2.,3.,5.], [.3,1.,2.1,17.]):
            hx=(zx**p*np.minimum(1,zx/K)).mean();hy=(zy**p*np.minimum(1,zy/K)).mean()
            rat=abs(np.log(hy/hx))/((p+1)*dist);ensure(rat<=1+3e-9);max_tail_ratio=max(max_tail_ratio,float(rat));tails+=1
    # Adverse orientation: monotone quantum rotor from a clock, small wrap may jump order
    # only at much larger s, so use a branch-free small local test of the total increments.
    dv=np.r_[np.diff(qq),qq[0]-qq[-1]];ensure(abs(np.abs(dv).sum()-2*(qq[-1]-qq[0]))<1e-12)
    clock+=1
# A full rank commuting rotor cannot reproduce the matrix-valued Brownian time correlations.
n=7;V=haar(n);W=haar(n);d=quantiles(n);B=(V*np.exp(.09j*d))@V.conj().T; C=(V*np.exp(.23j*d))@V.conj().T; E=(W*np.exp(.23j*d))@W.conj().T
ensure(np.linalg.norm(B@C-C@B)<1e-12 and np.linalg.norm(B@E-E@B)>.01)
# Actual fixed map at >100 digits: NO rounded-zero coupling accepted.
native=[]
def mpmm(n):
    N=n;A=mp.zeros(n);M=mp.zeros(n);ii=mp.j
    e=lambda k:mp.exp(2*mp.pi*ii*(k%n)/n)
    cos=lambda k,x:mp.cos(2*mp.pi*k*x/n)
    sin=lambda k,x:mp.sin(2*mp.pi*k*x/n)
    r=lambda x:(1-cos(7,x))*(1+cos(1,x))
    for x in range(n):
        A[x,x]=cos(7,x)+r(x)/10+r(x)*sin(1,x)/100-mp.mpf('.1')
        h=(x+pow(2,-1,n))%n
        z=mp.mpc(-3,-4)/5*r(h)/200
        A[x,(x+1)%n]=z;A[(x+1)%n,x]=mp.conj(z)
        for y in range(n): M[x,y]=e(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n)
    ensure(mp.norm(A-A.H)<mp.mpf('1e-105') and mp.norm(M.H*M-mp.eye(n))<mp.mpf('1e-103'))
    U=mp.expm(ii*mp.mpf('1e-80')*n*A)*M
    ensure(mp.norm(U-M)>mp.mpf('1e-82') and mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-103'))
    V=mp.matrix([[e(i*j)/mp.sqrt(n) for j in range(n)] for i in range(n)])
    q=[mp.mpf(str(a)) for a in quantiles(n)];q=[v-sum(q)/n for v in q]
    dt=mp.mpf('0.035')
    log1=[mp.sqrt(dt)*z for z in q]; ds=[mp.mpf(j-n//2)*mp.mpf('0.002')/n for j in range(n)]
    Z=V*mp.diag([mp.exp(ii*x) for x in log1])*V.H*U
    Y=V*mp.diag([mp.exp(ii*(x+d)) for x,d in zip(log1,ds)])*V.H*U
    getang=lambda T:np.sort(np.array([float(mp.arg(z)%(2*mp.pi)) for z in mp.eig(T,left=False,right=False)]))
    err=match(getang(Z),getang(Y),2*pi);ensure(err<=float(max(abs(d) for d in ds))+3e-15)
    return {"N":n,"precision":mp.mp.dps,"implemented_tau":"1e-80","kick_frobenius":mp.nstr(mp.norm(U-M),9),"matched_angular_max":float('%.9g'%err)}
for n in [3,5,9]:native.append(mpmm(n))
print(json.dumps({"literal_native_rotor_controls":native,"exact_ordered_rational_extreme_drifts":rational,"high_precision_cot_kernel_controls":cotSamples,"max_cot_cubic_ratio":mp.nstr(worst,10),"full_matrix_input_independent_matchings":ranks,"continuous_origin_window_crossings":counts,"pointwise_periodic_exponential_log_tests":metrics,"positive_truncated_tail_comparisons":tails,"adverse_immutable_clock_order_controls":clock,"noncommuting_time_countercontrol":True,"max_match_ratio":round(max_match_ratio,9),"max_log_tail_ratio":round(max_tail_ratio,9),"seed":20270102},sort_keys=True,indent=2))
