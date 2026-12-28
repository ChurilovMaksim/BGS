#!/usr/bin/env python3
"""Finite arithmetic and counterexample controls for the direct backward N^-2 gap.

Independent exact native coefficient construction, signed stripe uniqueness,
high precision finite first jets, arbitrary-product pointwise robustness, and
two-step backward monitor loss. Not a numerical resolution of the tiny gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from collections import defaultdict
from fractions import Fraction as Q
import numpy as np
import mpmath as mp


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


def coefficients():
    one = {(0,0):z(1)}
    c1 = {(0,1):z(Q(1,2)), (0,-1):z(Q(1,2))}
    c7 = {(0,7):z(Q(1,2)), (0,-7):z(Q(1,2))}
    s1 = {(0,1):z(0,Q(-1,2)), (0,-1):z(0,Q(1,2))}
    r = times(plus(one,scale(-1,c7)),plus(one,c1))
    rs = {k:mul(z((-1)**k[1]),v) for k,v in r.items()}
    cp = {(1,0):z(Q(-3,10),Q(-4,10)),(-1,0):z(Q(-3,10),Q(4,10))}
    c = plus(c7,scale(Q(1,10),r),scale(Q(1,100),times(r,s1)),
             scale(Q(1,100),times(rs,cp)),scale(Q(-1,10),one))
    return c


def exact_stripes():
    c=coefficients()
    S1=lambda k:(3*k[0]-4*k[1],-2*k[0]+3*k[1])
    S2=lambda k:S1(S1(k))
    omega=lambda a,b:a[0]*b[1]-a[1]*b[0]
    w=S1((0,1)); w2=S2((0,1)); k=S1((1,-1))
    require((w,w2,k)==((-4,3),(-24,17),(7,-5)), 'actual transformed labels')
    require(S2((-1,-1))==k,'mixed overlap')
    require(omega(w,k)==-1 and omega(w2,k)==1 and omega(w2,(0,1))==-24,'exact signs')
    require(tuple(5*w[i]+3*k[i] for i in range(2))==(1,0) and
            tuple(7*w[i]+4*k[i] for i in range(2))==(0,1),'exact unimodular words')
    require(all(abs(a)<=1 and abs(b)<=9 for a,b in c), 'native support bound')
    require(max(sum(map(abs,S2(k))) for k in c)<=398,'twice-transformed support')
    sources=[]
    for n in (1001,1009,100003):
        for j in (1,2,7):
            require({q for q in c if S1(q)[0]%n==(-4*j)%n}=={(0,j)},'unique pure q stripe')
            require(not {q for q in c if S2(q)[0]%n==(-4*j)%n},'no doubled pure q contamination')
            require(omega(w2,S1((0,j)))==-4*j,'exact pure q jet sign')
        require({q for q in c if S1(q)[0]%n==7}=={(1,-1)},'unique mixed first stripe')
        require({q for q in c if S2(q)[0]%n==7}=={(-1,-1)},'unique mixed second stripe')
        require(not {q for q in c if q!=(0,0) and S1(q)[0]%n==0},'zero backward first jet')
        sources.append(n)
    require(c[(0,1)]==z(Q(1,20),Q(-1,200)) and c[(0,2)]==z(0,Q(-1,400)) and c[(0,7)]==z(Q(9,20)),'native pure q phases')
    require(c[(1,-1)]==z(Q(3,2000),Q(1,500)) and add(c[(1,-1)],c[(-1,-1)])==z(Q(3,1000)),'native mixed phase and real sum')
    mp.mp.dps=160
    convert=lambda p:mp.mpc(mp.mpf(p[0].numerator)/p[0].denominator,mp.mpf(p[1].numerator)/p[1].denominator)
    max_bound=mp.mpf(0)
    for n in (1009,100003,10**18+3,10**60+7):
        error=mp.mpf(0)
        for anchor,label,coef in [(w,k,c[(1,-1)]),(w2,k,add(c[(1,-1)],c[(-1,-1)]))]+[
                (w2,S1((0,j)),c[(0,j)]) for j in (1,2,7)]:
            om=omega(anchor,label)
            multiplier=mp.j*n*mp.expm1(2*mp.j*mp.pi*om/n)
            limit=-2*mp.pi*om
            error+=2*abs(multiplier-limit)*abs(convert(coef))*mp.exp(mp.mpf('.05')*sum(map(abs,label)))
        require(error*n<mp.mpf('1e12'),'weighted finite first-jet error')
        max_bound=max(max_bound,error*n)
    return {'native_coefficient_count':len(c),'exact_stripe_dimensions':sources,
            'maximum_scaled_first_jet_error':mp.nstr(max_bound,10)}


def robust_pointwise():
    # Arbitrary products, not matched. Add adversarial nearly-matched
    # pairs near the exceptional first-two-mode zero.
    rng=np.random.default_rng(5153);m=300000
    x,y,xp,yp=np.exp(2j*np.pi*rng.random((4,m)))
    u=-np.exp(1j*np.linspace(-.01,.01,51))
    z0=((99-20j)/101)*np.exp(1j*np.linspace(-.01,.01,51))
    phase=np.exp(1j*np.linspace(-.01,.01,51))
    uu,zz,pp=np.meshgrid(u,z0,phase,indexing='ij')
    q=uu.ravel();y0=uu.ravel()*zz.ravel();yp0=zz.ravel()*pp.ravel()
    x=np.concatenate((x,np.ones_like(q)));xp=np.concatenate((xp,q))
    y=np.concatenate((y,y0));yp=np.concatenate((yp,yp0))
    diffs=[np.abs((x**j+r*y**j)-(xp**j+r*yp**j)) for j,r in [(1,(99+20j)/101),(2,-1),(7,1)]]
    lhs=np.maximum(np.abs(x-xp),np.abs(y-yp))
    rhs=100*np.maximum.reduce(diffs)+701*np.abs(x*y-xp*yp)
    require(np.max(lhs-rhs)<1e-12,'robust arbitrary-product separation')
    return {'pointwise_cases':int(lhs.size),'max_lhs_over_rhs':float(np.max(lhs/np.maximum(rhs,1e-15)))}


def monitor():
    rng=np.random.default_rng(5154);worst=0.
    n=3;d=n*n;js=np.arange(n)
    offsets=(js[:,None]-js[None,:]).ravel()%n
    mask=offsets[:,None]==offsets[None,:]
    D0=np.diag(np.exp(2j*np.pi*offsets/n))
    for _ in range(60):
        U,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))*mask
        X=X/np.linalg.norm(X,'fro')
        V=lambda T:U@T@U.conj().T
        p=X;losses=[]
        for _ in range(2):
            q=V(p);p=q*mask;losses.append(np.linalg.norm(q-p,'fro')**2)
        L=1-np.linalg.norm(p,'fro')**2
        require(abs(L-sum(losses))<2e-12,'two-step orthogonal loss sum')
        ds=[U.conj().T@D0@U,(U@U).conj().T@D0@(U@U)]
        es=[np.linalg.norm(X@D-D@X,'fro') for D in ds]
        require(es[0]<=2*np.sqrt(losses[0])+1e-12,'initial state first backward loss')
        ratio=max(es)/np.sqrt(L);worst=max(worst,ratio)
        require(ratio<=2*np.sqrt(2)+1e-12,'initial state backward max defect')
    return worst


if __name__=="__main__":
    print(json.dumps({"stripes":exact_stripes(),"robust_pointwise":robust_pointwise(),
                      "initial_state_two_step_ratio":monitor(),"status":"PASS"},sort_keys=True))
