#!/usr/bin/env python3
"""Finite arithmetic and counterexample guards for the native N^-4 supplement.

Exact native coefficient and backward-stripe replay, dense and adversarial unit
circle position separation, and random finite three-step monitor loss. This
does not numerically resolve a literal 10^-200 N^-4 spectral gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from collections import defaultdict
from fractions import Fraction as Q
import numpy as np


def require(condition, label):
    if not condition:
        raise ValueError(label)


def z(x=0, y=0):
    return Q(x), Q(y)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def plus(*terms):
    out = defaultdict(z)
    for p in terms:
        for k, v in p.items():
            out[k] = add(out[k], v)
    return {k:v for k,v in out.items() if v != z()}


def times(p, q):
    out = defaultdict(z)
    for (a,b), c in p.items():
        for (u,v), d in q.items():
            k = a+u, b+v
            out[k] = add(out[k], mul(c,d))
    return {k:v for k,v in out.items() if v != z()}


def scale(w, p):
    return {k:mul(z(w), v) for k,v in p.items()}


def exact_native():
    one = {(0,0):z(1)}
    c1 = {(0,1):z(Q(1,2)), (0,-1):z(Q(1,2))}
    c7 = {(0,7):z(Q(1,2)), (0,-7):z(Q(1,2))}
    s1 = {(0,1):z(0,Q(-1,2)), (0,-1):z(0,Q(1,2))}
    r = times(plus(one,scale(-1,c7)),plus(one,c1))
    rs = {k:mul(z((-1)**k[1]),v) for k,v in r.items()}
    cp = {(1,0):z(Q(-3,10),Q(-4,10)),(-1,0):z(Q(-3,10),Q(4,10))}
    c = plus(c7,scale(Q(1,10),r),scale(Q(1,100),times(r,s1)),
             scale(Q(1,100),times(rs,cp)),scale(Q(-1,10),one))
    rj = [z(Q(99,101),Q(20,101)), z(-1), z(1)]
    for j, v, ratio in zip([1,2,7],[z(Q(1,20),Q(-1,200)),z(0,Q(-1,400)),z(Q(9,20))],rj):
        require(c[(0,j)] == v, 'exact actual position coefficient')
        require(mul(v,ratio) == (v[0],-v[1]), 'exact position phase ratio')
    sinv = lambda k:(3*k[0]-4*k[1],-2*k[0]+3*k[1])
    require(all(abs(a)<=1 and abs(b)<=9 for a,b in c), 'native support bound')
    nonconstant = [k for k in c if k != (0,0)]
    for n in (201,205,1009,100003):
        require(all(sinv(k)[0]%n != 0 for k in nonconstant), 'backward zero stripe has no nonconstant first jet')
        phases = [4*b%n for a,b in c if a==0]
        require(len(phases)==len(set(phases)), 'zero stripe Fourier extraction no aliases')
    v0=(0,1);vm=sinv(v0);v=(4,3)
    require((vm[0]+v[0],vm[1]+v[1])==(0,6), 'backward Weyl recurrence')
    require(vm[0]*v[1]-vm[1]*v[0]==-24, 'backward Weyl phase')
    z0=z(Q(99,101),Q(-20,101));power=z(1)
    for _ in range(7):
        power=mul(power,z0)
    require(power==z(Q(18712692999099,107213535210701),Q(-105567879836140,107213535210701)), 'exact seventh power')
    require(power[0]**2+power[1]**2==1 and 2*power[0]<1, 'seventh-unit-circle chord >1')
    require(198*Q(1,101)-Q(2,100)>1 and 1-21*Q(1,100)==Q(79,100), 'rational triangle bounds')
    return len(c)


def separation():
    # The independent u,z variables range over the full torus, not merely
    # finite N grid offsets. Include adversarial neighborhoods of u=-1,
    # z=conj(r1), which force the third branch of the proof.
    r1=(99+20j)/101
    z0=r1.conjugate()
    grid=np.exp(2j*np.pi*np.arange(601)/601)
    perturb=np.exp(1j*np.linspace(-.012,.012,91))
    uu=np.concatenate((grid,-perturb))[:,None]
    zz=np.concatenate((grid,z0*perturb))[None,:]
    j1=np.abs(1-r1*zz)*np.ones_like(uu.real)
    j2=np.abs(1+uu)*np.abs(1+zz**2)
    j7=np.abs(sum(uu**k for k in range(7)))*np.abs(1-zz**7)
    d=np.maximum(np.maximum(j1,j2),j7)
    require(float(np.min(d))>=.01,'pointwise joint position separation')
    third=(j1<.01)&(np.abs(1+uu)<.01)
    require(np.any(third) and float(np.min(j7[third]))>.79*.93,'adversarial odd-mode branch')
    # Negative control: at u=-1,z=conj(r1), both j1,j2 vanish.
    require(abs(1-r1*z0)<1e-14 and abs(1+(-1))==0,'first two position modes alone fail')
    return {"grid_cases":int(d.size),"minimum":float(np.min(d)),
            "odd_mode_cases":int(np.count_nonzero(third))}


def loss_check():
    rng=np.random.default_rng(5152); worst=0.
    # Actual equal-offset projector for a small two-shore coordinate basis;
    # proxy generic unitary tests exact abstract monitored loss identity.
    n=3;d=n*n;js=np.arange(n)
    offsets=(js[:,None]-js[None,:]).ravel()%n
    mask=offsets[:,None]==offsets[None,:]
    D0=np.diag(np.exp(2j*np.pi*offsets/n))
    for _ in range(60):
        U,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))*mask
        X=X/np.linalg.norm(X,'fro')
        V=lambda T:U@T@U.conj().T
        p=X; losses=[]
        for j in range(3):
            q=V(p);p=q*mask;losses.append(np.linalg.norm(q-p,'fro')**2)
            if j==1:
                Y=p.copy()
        L=1-np.linalg.norm(p,'fro')**2
        require(abs(L-sum(losses))<2e-12,'three-step orthogonal loss sum')
        ds=[U.conj().T@D0@U,U@D0@U.conj().T,(U@U)@D0@(U@U).conj().T]
        es=[np.linalg.norm(Y@D-D@Y,'fro') for D in ds]
        require(es[0]<=2*np.sqrt(losses[2])+1e-12,'backward generator third-loss control')
        ratio=max(es)/np.sqrt(L);worst=max(worst,ratio)
        require(ratio<=5+1e-12,'three-clock maximum defect loss bridge')
    return worst


if __name__=="__main__":
    print(json.dumps({"actual_coefficient_count":exact_native(),"pointwise_separation":separation(),
                      "three_clock_monitor_max_ratio":loss_check(),"status":"PASS"},sort_keys=True))
