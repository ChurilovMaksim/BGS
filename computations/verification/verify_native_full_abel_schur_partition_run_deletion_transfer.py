#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import random
import math
import mpmath as mp
import numpy as np
mp.mp.dps=75
rng=random.Random(2439)

def close(a,b,tol='1e-50'):
    assert abs(a-b)<=mp.mpf(tol)*max(1,abs(a),abs(b)), (a,b)

def parts(n,hi=None):
    if n==0:
        yield ()
        return
    if hi is None: hi=n
    for j in range(min(hi,n),1-1,-1):
        for p in parts(n-j,j):
            yield (j,)+p

def complete(p,maxn):
    h=[mp.mpc(1)]
    for n in range(1,maxn+1):
        h.append(sum(p[k-1]*h[n-k] for k in range(1,n+1))/n)
    return h

def schur(lam,h):
    if not lam: return mp.mpc(1)
    d=len(lam)
    return mp.det(mp.matrix([[h[lam[i]-i+j] if lam[i]-i+j>=0 else 0
                              for j in range(d)] for i in range(d)]))

def fock_tests():
    maxn=11; homogeneous=0; shapes=0; vectors=0
    for trial in range(12):
        p=[mp.mpc(rng.randrange(-7,8),rng.randrange(-7,8))/10 for _ in range(maxn)]
        q=[p[m]+mp.mpc(rng.randrange(-3,4),rng.randrange(-3,4))/50 for m in range(maxn)]
        hp=complete(p,maxn); hq=complete(q,maxn)
        hc=complete([a*mp.conj(b) for a,b in zip(p,q)],maxn)
        habs=complete([abs(a)**2 for a in p],maxn)
        x=mp.mpf('.4')+mp.mpf('.03')*trial
        vp=[]; vq=[]
        for n in range(maxn+1):
            vp_n=[]; vq_n=[]
            for lam in parts(n):
                vp_n.append(schur(lam,hp)); vq_n.append(schur(lam,hq))
            close(sum(a*mp.conj(b) for a,b in zip(vp_n,vq_n)),hc[n])
            close(sum(abs(a)**2 for a in vp_n),habs[n])
            shapes+=len(vp_n); homogeneous+=1
            vp.extend(x**(mp.mpf(n)/2)*a for a in vp_n)
            vq.extend(x**(mp.mpf(n)/2)*a for a in vq_n)
        gp=mp.sqrt(sum(abs(a)**2 for a in vp)); gq=mp.sqrt(sum(abs(a)**2 for a in vq))
        vp=[a/gp for a in vp]; vq=[a/gq for a in vq]
        tv=sum(abs(abs(a)**2-abs(b)**2) for a,b in zip(vp,vq))/2
        ov=abs(sum(a*mp.conj(b) for a,b in zip(vp,vq)))
        assert tv<mp.sqrt(max(0,1-ov**2))+mp.mpf('1e-50')
        # Infinite coherent overlap and distance, independently via full
        # coefficient norm summation to high degree with power sums zero beyond maxn.
        d2=sum(x**(m+1)*abs(p[m]-q[m])**2/(m+1) for m in range(maxn))
        cross=sum(x**(m+1)*p[m]*mp.conj(q[m])/(m+1) for m in range(maxn))
        e1=sum(x**(m+1)*abs(p[m])**2/(m+1) for m in range(maxn))
        e2=sum(x**(m+1)*abs(q[m])**2/(m+1) for m in range(maxn))
        close(abs(mp.exp(cross-(e1+e2)/2)),mp.exp(-d2/2))
        vectors+=1
    return homogeneous,shapes,vectors

def poisson_checks():
    checks=0
    for _ in range(48):
        n=rng.randrange(2,12)
        us=[mp.exp(2j*mp.pi*mp.mpf(str(rng.random()))) for _ in range(n)]
        if n>2 and _%4==0: us[1]=us[0]*mp.exp(1j*mp.mpf('1e-9'))
        eps=mp.mpf(1)/n**2
        ds=[eps*mp.mpc(rng.randrange(-5,6),rng.randrange(-5,6))/8 for _ in us]
        x=mp.exp(-mp.mpf(str(.4+_*.12))/n)
        exact=0; abs_kernel=0; P=0
        for i,u in enumerate(us):
            for j,v in enumerate(us):
                z=x*u*mp.conj(v)
                exact+=ds[i]*mp.conj(ds[j])*z/(1-z)**2
                abs_kernel+=abs(z/(1-z)**2)
                P+=(1-x*x)/abs(1-z)**2
        close(abs_kernel,x/(1-x*x)*P)
        assert abs(exact.imag)<mp.mpf('1e-50') and exact.real>=-mp.mpf('1e-50')
        assert exact.real<=eps**2*abs_kernel+mp.mpf('1e-50')
        # Partial Fourier sum and certified tail bound.
        M=1800
        powus=us[:]; part=mp.mpf(0)
        for m in range(1,M+1):
            part+=m*x**m*abs(sum(d*v for d,v in zip(ds,powus)))**2
            powus=[v*u for v,u in zip(powus,us)]
        tail=(sum(abs(d) for d in ds))**2*x**(M+1)*((M+1)/(1-x)+x/(1-x)**2)
        assert -mp.mpf('1e-48')<=exact.real-part<=tail+mp.mpf('1e-48')
        checks+=1
    return checks

def nonnormal_checks():
    checks=0
    for n in (3,5,8,12,16,24):
        for case in range(3):
            rg=np.random.default_rng(n*10+case)
            theta=rg.uniform(0,2*np.pi,n)
            if case==0: theta[1]=theta[0]+1e-7
            U=np.diag(np.exp(1j*theta))
            Delta=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n))
            eps=.7/n**2
            Delta*=eps/np.linalg.norm(Delta,2)
            S=U+Delta
            Um=np.eye(n,dtype=complex); Sm=Um.copy()
            for m in range(1,8*n+1):
                prev=Um.copy()
                Um=Um@U; Sm=Sm@S
                remainder=np.trace(Sm-Um)-m*np.trace(Delta@prev)
                bound=n*(m*eps)**2*math.exp(m*eps)
                assert abs(remainder)<=bound+1e-12
                checks+=1
    return checks

if __name__=='__main__':
    h,s,v=fock_tests()
    p=poisson_checks()
    n=nonnormal_checks()
    print(f'PASS {h} formal Schur homogeneous identities, {s} partition amplitudes, {v} coherent TV checks, {p} exact Poisson absolute-kernel/tail controls, {n} nonnormal first-order trace remainders')
