"""Finite controls only. Scientific output is never a certificate of a point-process limit."""
from fractions import Fraction as F
from itertools import combinations
from math import prod, pi, sin, cos, log
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
import sys, hashlib, json
from collections import Counter

root=Path(__file__).resolve().parent
proof=root/'one_port_blind_ergodicity_and_phase_tomography.md'
source=hashlib.sha256(proof.read_bytes()).hexdigest()
cnt=Counter()
def ck(key,cond):
    if not cond: raise RuntimeError("FAIL "+key)
    cnt[key]+=1
ck('frozen proof identity',source=='8ebf220911ac830b6aa97de056025dc79f19713884f31b3ac7c25891032fa22c')
def mul(xs): return prod(xs,start=F(1))
for p in range(1,9):
    for nodes0 in combinations(range(-5,7),p+1):
        nodes=[F(3*z+2,7) for z in nodes0]
        w=[1/mul(x-y for y in nodes if y!=x) for x in nodes]
        for k in range(p+1):
            ck('rational leading coefficient',sum(t*x**k for x,t in zip(nodes,w))==int(k==p))
        omitted=sum(t*x**p for x,t in zip(nodes[:-1],w[:-1]))
        ck('missing-node negative',omitted!=1)
# Actual rank-one Jacobi polynomial reconstruction for N=2 and N=3:
# directly integrate the genuine rank-one determinant, not its character multiplier.
def true_small_jacobi(z,u,v,nodes,ng):
    N=len(z); cn=pi/N; z=np.array(z);u=np.array(u);v=np.array(v)
    gx,gw=leggauss(ng); x=(1+gx)/2; b=gw/2
    if N==2: A=np.array([x,1-x]).T; wm=b
    elif N==3:
        xx,yy=np.meshgrid(x,x,indexing='ij')
        A=np.stack([xx,(1-xx)*yy,(1-xx)*(1-yy)],-1).reshape(-1,3)
        wm=(b[:,None]*b[None,:]*2*(1-xx)).ravel()
    else: raise ValueError("dimension")
    th=pi*gx; sth=(-np.exp(1j*th)-1)[:,None]
    J=cn**2*np.sin(cn*(u[0]-u[1]))*np.sin(cn*(v[0]-v[1]))/np.prod(np.sin(cn*(u[:,None]-v[None,:])))
    def detvals(w,st):
        W=np.exp(2j*cn*w); den=z-W
        f=1+st*((A*(z/den)).sum(axis=1))[None,:]
        dW=2j*cn*W
        ld=dW*(-np.sum(1/den)+st*((A*(z/den**2)).sum(axis=1))[None,:]/f)
        return np.prod(den)*f,ld
    def evaluation(st):
        d=[detvals(w,st) for w in [*u,*v]]
        Q=J*np.exp(-1j*pi*(sum(u)-sum(v)))*d[0][0]*d[1][0]/(d[2][0]*d[3][0])
        cot=lambda x: cn/np.tan(cn*x)
        Lu=[-1j*pi+d[j][1]+cot(u[j]-u[1-j])-sum(cot(u[j]-q) for q in v) for j in [0,1]]
        Lv=[ 1j*pi-d[2+j][1]+cot(v[j]-v[1-j])+sum(cot(q-v[j]) for q in u) for j in [0,1]]
        return Q,Lu,Lv
    raw,Lu,_=evaluation(np.zeros((1,1))); raw=raw[0,0]
    Y,_,Lv=evaluation(sth)
    Aout=[]; wrong=[]
    for c in nodes:
        gamma=c*N/(2*pi)
        ww=gw*np.cos(th/2)**(N-1)*np.exp(gamma*th)
        wmix=ww[:,None]*wm[None,:]/sum(ww)
        extra=cn**2/np.sin(cn*(v[0]-v[1]))**2
        B=np.sum(wmix*Y*((c-Lv[0])*(c-Lv[1])+extra))
        expected=raw*((c+Lu[0][0,0])*(c+Lu[1][0,0])+cn**2/np.sin(cn*(u[0]-u[1]))**2)
        ck('genuine Haar-Jacobi mixed derivative',abs(B-expected)<5e-8*(1+abs(expected)))
        Aout.append(B)
        wrong.append(np.sum(wmix*Y*((c+Lv[0])*(c+Lv[1])+extra)))
    w=[1/prod(a-b for b in nodes if b!=a) for a in nodes]
    got=sum(x*y for x,y in zip(w,Aout))
    ck('true finite-output reconstruction',abs(got-raw)<3e-7*(1+abs(raw)))
    ck('reverse-denominator-sign negative',abs(sum(x*y for x,y in zip(w,wrong))-raw)>1e-4)
for N in (2,3):
    for shift in (-.12,.18):
        z=np.exp(2j*pi*(np.around(np.linspace(.03,.81,N),3)+shift))
        for a,b in [(.41,.89),(.62,1.1)]:
            true_small_jacobi(z,[.12+a*1j,.18-a*1j],[-.17+b*1j,-.25-b*1j],[.32,1.75,3.8],50)
# The correct normalization on true bare teeth and the cap proof for the actual inputs.
D=F(41,5);c=F(6,41)
for n in range(1,33):
    N=41**n; T=5*N//41
    # exact count of each valuation stratum; include the unique special label at zero.
    hist=Counter()
    for j in range(n-1):
        hist[8*(1+j)]+=T//(41**j)-T//(41**(j+1))
    hist[8*n]+=4;hist[8*n+1]+=1
    ck('true-multiplicity mass',sum(hist.values())==T and sum(k*v for k,v in hist.items())==N)
    var=sum(F(v,T)*(k/D-1)**2 for k,v in hist.items())
    ck('true-multiplicity variance',var<=F(1,41))
    b=(F(1,2)-c)/(F(1,2)+c)
    ck('conditional Cantelli cut',b==F(29,53))
    ck('physical central fixed-window gap',b/4 - 4*D/10000>F(1335,10000))
    ck('physical disjoint-arc gap',b/4 - 4*D/10000 - F(3,16)/F(314,100)>F(73,1000))
    ck('without twice-boundary negative', 2*D/10000 < 4*D/10000)
# Direct genuine bare Haar perturbation and spatial interval geometry at two physical sizes.
rng=np.random.default_rng(20270101)
def onecount_fraction(points,N,half):
    # Circular sweep of center positions; process identical boundary points together.
    e=Counter();e[0.0]+=0;e[float(N)]+=0;c0=0
    for p in points:
        l=(p-half)%N;r=(p+half)%N
        if l>r:c0+=1
        e[l]+=1;e[r]-=1
    k=c0;s=0.;last=0.
    for t,dk in sorted(e.items()):
        if k==1:s+=t-last
        k+=dk;last=t
    return s/N
bare_results=[]
for n,samples in [(1,100),(2,8)]:
    N=41**n; T=5*N//41; dd=N/T; ell=np.arange(T,dtype=float);m=np.full(T,8)
    for j in range(1,n):m[(ell.astype(int)%41**j)==0]+=8
    m[0]+=1;textur=[]
    for sample in range(samples):
        w=rng.gamma(m,1.);w/=sum(w)
        vals=[]
        for phase in [.08,pi]:
            lev=1/np.tan(phase/2)
            roots=[]
            for l in range(T):
                def sign(t):return np.sum(w/np.tan(pi*(l+t-ell)/T))-lev
                rr=brentq(sign,1e-12,1-1e-12,xtol=1e-13)
                roots.append(rr)
            y=np.r_[np.repeat(dd*ell,m-1),dd*(ell+np.array(roots))]
            mean=onecount_fraction(y,N,dd/8)
            vals.append(mean)
            interior=np.mean((np.array(roots)>=.25)&(np.array(roots)<=.75))
            ck('genuine Haar bare fixed-window sweep',mean+1e-12>=interior/4)
            ck('genuine Haar bare true sign',0<=mean<1)
        textur.append(vals)
    avg=np.mean(textur,axis=0); ck('true conditional phase separation replay',avg[1]-avg[0]>.073)
    bare_results.append({'n':n,'samples':samples,'A_mean':round(avg[0],8),'B_mean':round(avg[1],8)})
# Explicit adverse: a fixed deterministic phase does not make an arbitrary ergodic
# rooted lattice input into a rigid uniqueness statement. Finite lattice at phase
# +pi/2 with equal deterministic weights shifts by exactly 1/4 (not Haar marks).
for N in [5,7,9,13,23]:
    j=np.arange(N)
    for t in [.125,.25,.375,.625,.75,.875]:
        cm=np.mean(1/np.tan(pi*(t-j)/N))
        ck('clock test sign and scale',abs(cm-1/np.tan(pi*t))<2e-13)
if '--adverse-sign' in sys.argv:
    ck('deliberately wrong mixing direction',F(29,212)-4*D/10000 < -F(1,10))
if '--adverse-support' in sys.argv:
    ck('deliberately wrong one-node inverse',F(1)+F(-1)*F(1)==F(1))
print(json.dumps({'status':'PASS','scope':'finite tests only; neither infinite theorem nor J2 certified','proof_sha256':source,'checks':dict(cnt),'total':sum(cnt.values()),'bare_direct_replay':bare_results},sort_keys=True,indent=2))
