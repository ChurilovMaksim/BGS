#!/usr/bin/env python3
"""Independent finite guards for explicit native equal-offset polynomial norm gap.
Native rational Fourier coefficient arithmetic, metaplectic phase/covariance,
finite-N first-jet interpolation, and finite matrix two-step loss controls.
This does not numerically resolve a 10^-219 N^-22 physical gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict
import mpmath as mp
import numpy as np


def require(ok,label):
    if not ok:
        raise ValueError(label)


def zp(x=0,y=0): return (Q(x),Q(y))


def add(x,y): return (x[0]+y[0],x[1]+y[1])


def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])


def plus(*ps):
    o=defaultdict(zp)
    for p in ps:
        for k,c in p.items(): o[k]=add(o[k],c)
    return {k:c for k,c in o.items() if c!=zp()}


def times(p,q):
    o=defaultdict(zp)
    for (a,b),c in p.items():
        for (u,v),d in q.items(): o[(a+u,b+v)]=add(o[(a+u,b+v)],mul(c,d))
    return {k:c for k,c in o.items() if c!=zp()}


def scale(w,p): return {k:mul(zp(w),c) for k,c in p.items()}


def coeffs():
    # Coordinates (hop a,position mode b)
    one={(0,0):zp(1)}
    c1={(0,1):zp(Q(1,2)),(0,-1):zp(Q(1,2))}
    c7={(0,7):zp(Q(1,2)),(0,-7):zp(Q(1,2))}
    s1={(0,1):zp(0,Q(-1,2)),(0,-1):zp(0,Q(1,2))}
    r=times(plus(one,scale(-1,c7)),plus(one,c1))
    rs={k:mul(zp((-1)**k[1]),v) for k,v in r.items()}
    cp={(1,0):zp(Q(-3,10),Q(-4,10)),(-1,0):zp(Q(-3,10),Q(4,10))}
    c=plus(c7,scale(Q(1,10),r),scale(Q(1,100),times(r,s1)),
           scale(Q(1,100),times(rs,cp)),scale(Q(-1,10),one))
    require(c[(-1,-1)]==zp(Q(3,2000),Q(-1,500)), 'native negative-hop complex coefficient')
    require(c[(1,-1)]==zp(Q(3,2000),Q(1,500)), 'native positive-hop complex coefficient')
    require(add(c[(-1,-1)],c[(1,-1)])==zp(Q(3,1000)), 'real transformed sum')
    require(c[(1,0)]==zp(Q(-3,1000),Q(-1,250)), 'native first primitive coupling')
    require(sum(abs(x)+abs(y) for x,y in c.values())<2,'native l1 norm certificate (rational stronger bound)')
    return c


def bare(k):
    a,b=k
    return (3*a+4*b,2*a+3*b)


def inv_bare(k):
    a,b=k
    return (3*a-4*b,-2*a+3*b)


def omega(a,b):
    return a[0]*b[1]-a[1]*b[0]


def finite_jets():
    mp.mp.dps=165
    c=coeffs()
    C={k:mp.mpc(mp.mpf(v[0].numerator)/v[0].denominator,
                mp.mpf(v[1].numerator)/v[1].denominator) for k,v in c.items()}
    bs={-8,-7,-6,-1,0,1,6,7,8}
    require({b for a,b in c if a==1}==bs,'native p support')
    require({k for k in c if bare(k)[0]==-1}=={(1,-1)},'transformed -1 stripe unique')
    require({k for k in c if bare(k)[0]==1}=={(-1,1)},'transformed +1 stripe unique')
    v0=(0,1);v=bare(v0);v2=bare(v)
    require(v==(4,3) and v2==(24,17) and v2==(6*v[0]-v0[0],6*v[1]-v0[1]),'exact bare recurrence')
    require(bare((1,-1))==(-1,-1),'opposite hop transformed mode')
    def dz(w,k,N):
        return -mp.j*N*mp.expm1(2*mp.j*mp.pi*omega(w,k)/N)
    def node(k,N):
        return N/(8*mp.j*mp.pi)*mp.expm1(2*mp.j*mp.pi*omega(v,k)/N)
    def p(s,b0,z):
        ans=1; x0=mp.mpf(b0)-mp.mpf(3*s)/4
        for b in sorted(bs-{b0}):
            x=mp.mpf(b)-mp.mpf(3*s)/4
            ans*= (z-x)/(x0-x)
        return ans
    ratios=[]
    for N in (1009,100003,1000000007,10**18+3,10**60+7):
        error=mp.mpf(0)
        for s,b0,w,kind in [(-1,-1,v,'G'),(-1,-1,v2,'F'),(1,0,v,'G')]:
            for b in bs:
                k=(s,b)
                z=C.get(k,0) + (C.get(inv_bare(k),0) if kind=='F' else 0)
                cN=p(s,b0,node(k,N))*dz(w,k,N)*z
                expected=(2*mp.pi*omega(w,k)*z if b==b0 else 0)
                error+=abs(cN-expected)
        require(error*N<mp.mpf('1e23'),'finite-N interpolation margin')
        ratios.append(mp.nstr(error*N,10))
    r=mul(zp(Q(-3,5),Q(-4,5)),zp(Q(-3,5),Q(-4,5)))
    require(add(r,zp(-1))[0]**2+add(r,zp(-1))[1]**2==Q(64,25),'exact phase ratio gap')
    a=(-1,-1); l=(1,0)
    require(omega(a,l)==1 and omega((0,-1),(1,1))==1,'first-shore primitive brackets')
    require(omega((1,1),(-1,0))==1 and omega((0,1),(-1,-1))==1,'second-shore primitive brackets')
    return ratios


def physical_m_covariance():
    # Direct actual finite bare M and ordinary W convention.
    results=[]
    for N in (41,83,205):
        j=np.arange(N,dtype=np.int64)
        inv8=pow(8,-1,N);inv2=pow(2,-1,N)
        x=j[:,None]; y=j[None,:]
        M=np.exp(2j*np.pi*((-inv8*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
        def W(a,b):
            ans=np.zeros((N,N),complex)
            ans[j,(j+a)%N]=((-1)**(a*b))*np.exp(2j*np.pi*((b*(j+inv2*a))%N)/N)
            return ans
        err=max(np.linalg.norm(M@W(*k)@M.conj().T-W(*bare(k)),'fro')/np.sqrt(N)
                for k in [(1,0),(0,1),(1,-1),(-1,-1),(0,2)])
        require(err<1e-11,'direct physical bare covariance')
        results.append([N,float(err)])
    return results


def loss_check():
    rng=np.random.default_rng(5150)
    n=7
    z=np.exp(2j*np.pi*np.arange(n)/n)
    D0=np.diag(z)
    max_ratio=0.
    for _ in range(50):
        G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        U,_=np.linalg.qr(G)
        # Diagonal X is exactly D0-invariant.
        X=np.diag(rng.normal(size=n)+1j*rng.normal(size=n));X=X/np.linalg.norm(X,'fro')
        P=lambda x:np.diag(np.diag(x))
        V=lambda x:U@x@U.conj().T
        u=V(X);p=P(u);w=V(p);Y=P(w)
        L=1-np.linalg.norm(Y,'fro')**2
        L1=np.linalg.norm(u-p,'fro')**2;L2=np.linalg.norm(w-Y,'fro')**2
        require(abs(L-(L1+L2))<1e-12,'orthogonal two-step losses')
        ds=[U@D0@U.conj().T,(U@U)@D0@(U@U).conj().T]
        e=max(np.linalg.norm(Y@D-D@Y,'fro') for D in ds)
        ratio=e/np.sqrt(L)
        max_ratio=max(max_ratio,ratio)
        require(ratio<=5+1e-12,'actual two-step commutator-loss bridge finite algebra')
    return max_ratio


if __name__=="__main__":
    print(json.dumps({"first_jet_N_scaled_errors":finite_jets(),
                      "physical_M_covariance_errors":physical_m_covariance(),
                      "max_finite_two_step_loss_ratio":loss_check(),"status":"PASS"},sort_keys=True))
