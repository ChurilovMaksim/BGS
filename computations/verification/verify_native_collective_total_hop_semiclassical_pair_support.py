#!/usr/bin/env python3
"""Finite Weyl vectorization, literal Lie interpolation and obstruction controls.

These are constituent checks for the qualitative four-endpoint support theorem,
not a numerical resolution of the physical semiclassical near-loss limit.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
from collections import defaultdict
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


def W(n,a,b):
    js=np.arange(n,dtype=np.int64); inv2=pow(2,-1,n)
    out=np.zeros((n,n),complex)
    out[js,(js+a)%n]=(-1)**(a*b)*np.exp(2j*np.pi*((b*(js+inv2*a))%n)/n)
    return out


def vectorization():
    rng=np.random.default_rng(5163); mx=0.; cases=0
    for n in (3,5,7):
        d=n*n; Z=W(n,0,1); d0=np.kron(Z,Z)
        charges=(np.arange(n)[:,None]+np.arange(n)[None,:]).ravel()%n
        mask=charges[:,None]==charges[None,:]
        for _ in range(10):
            Y,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))*mask
            X/=np.linalg.norm(X,'fro')
            two=np.kron(Y,Y); vec=X.ravel()
            direct=(two@X@two.conj().T).ravel()
            vectorized=np.kron(two,two.conj())@vec
            e=np.linalg.norm(direct-vectorized)
            require(e<3e-12,'exact physical vectorization orientation')
            M=W(n,1,-1)
            ep=np.linalg.norm(Y.T@M.T@Y.conj()-(Y.conj().T@M@Y).T,'fro')
            require(ep<3e-12,'transpose incoming Egorov covariance')
            eq=np.linalg.norm(np.kron(d0,d0.conj())@vec-vec)
            require(eq<3e-12,'exact total physical phase constraint')
            mx=max(mx,float(e),float(ep),float(eq));cases+=1
    return {'cases':cases,'maximum_defect':mx}


w=np.array([-4,3],int);k=np.array([7,-5],int)
def omega(a,b):
    return int(a[0])*int(b[1])-int(a[1])*int(b[0])


def bracket_labels():
    nodes=0;depth=0;maxlen=0;count=0
    def phys(q):
        return q[0]*w+q[1]*k
    def record(a,b):
        nonlocal nodes,maxlen
        aa,bb=phys(a),phys(b)
        require(omega(aa,bb)!=0,'nonparallel normalized bracket')
        c=(a[0]+b[0],a[1]+b[1]);nodes+=1
        maxlen=max(maxlen,int(np.sum(np.abs(phys(c)))))
        return c
    def build(a,b):
        if abs(a)+abs(b)==1:
            return (a,b),0
        if a==0:
            q,d=build(1,b);return record(q,(-1,0)),d+1
        if b==0:
            q,d=build(a,1);return record(q,(0,-1)),d+1
        sa=1 if a>0 else -1; sb=1 if b>0 else -1
        if abs(a)>1:
            q,d=build(a-sa,b);return record(q,(sa,0)),d+1
        q,d=build(a,b-sb);return record(q,(0,sb)),d+1
    for a,b in product(range(-4,5),repeat=2):
        if 0<abs(a)+abs(b)<=4:
            q,d=build(a,b)
            require(q==(a,b),'target Lie label')
            require(d<=5,'five bracket depth')
            depth=max(depth,d);count+=1
    require(maxlen<=55,'uniform physical intermediate length')
    # Exact signs and native source labels in the actual direct stripe basis.
    support=list(product(range(-1,2),range(-9,10)))
    require({q for q in support if 3*q[0]-4*q[1]==-4}=={(0,1)},'direct collective position')
    require(not {q for q in support if 17*q[0]-24*q[1]==-4},'no doubled pure position source')
    require({q for q in support if 3*q[0]-4*q[1]==7}=={(1,-1)},'direct collective mixed')
    require(np.array_equal(5*w+3*k,[1,0]) and np.array_equal(7*w+4*k,[0,1]),'exact lattice inverse')
    return {'targets':count,'bracket_operations':nodes,'maximum_depth':depth,'maximum_physical_length':maxlen}


def conv(a,b):
    out=defaultdict(complex)
    for (i,j),u in a.items():
        for (r,s),v in b.items():
            out[(i+r,j+s)]+=u*v
    return out


def phase_basis(z):
    return np.array([np.dot(w,z),np.dot(k,z)])


def jet_interpolation():
    rng=np.random.default_rng(5164);cases=0;worst=0.;maxmass=0.;minsep=1.
    for r in (1,2,3,4):
        for _ in range(180):
            while True:
                zs=rng.random((r,2))
                dd=zs[:,None,:]-zs[None,:,:]
                dd-=np.round(dd)
                dist=np.max(np.abs(dd),axis=2)+np.eye(r)
                if np.min(dist)>=.1:
                    break
            uv=np.array([phase_basis(z) for z in zs])
            for i in range(r):
                polys=[]
                for axis in (0,1):
                    q=(1,0) if axis==0 else (0,1)
                    u=uv[i,axis]
                    sin= {(q[0],q[1]):np.exp(-2j*np.pi*u)/(4j*np.pi),
                          (-q[0],-q[1]):-np.exp(2j*np.pi*u)/(4j*np.pi)}
                    f=sin
                    for j in range(r):
                        if j==i:
                            continue
                        delta=uv[i]-uv[j]
                        dj=2-np.cos(2*np.pi*delta[0])-np.cos(2*np.pi*delta[1])
                        require(dj>=8/110**2-1e-14,'fixed separated denominator')
                        minsep=min(minsep,float(dj))
                        D={(0,0):2/dj,
                           (1,0):-np.exp(-2j*np.pi*uv[j,0])/(2*dj),
                           (-1,0):-np.exp(2j*np.pi*uv[j,0])/(2*dj),
                           (0,1):-np.exp(-2j*np.pi*uv[j,1])/(2*dj),
                           (0,-1):-np.exp(2j*np.pi*uv[j,1])/(2*dj)}
                        f=conv(f,D)
                    require(max(abs(a)+abs(b) for a,b in f)<=4,'interpolation degree ≤4')
                    mass=sum(abs(c) for c in f.values())
                    maxmass=max(maxmass,float(mass));require(mass<1e12,'uniform Fourier mass')
                    values=[]
                    for t,z in enumerate(zs):
                        grad=np.zeros(2,complex)
                        for (a,b),c in f.items():
                            ell=a*w+b*k
                            grad+=2j*np.pi*ell*c*np.exp(2j*np.pi*np.dot(ell,z))
                        goal=(w if axis==0 else k) if i==t else np.zeros(2)
                        err=np.linalg.norm(grad-goal)
                        worst=max(worst,float(err));require(err<1e-6,'jet interpolation gradient and zero cross gradients')
                    cases+=1
    return {'polynomials':cases,'maximum_gradient_error':worst,'maximum_coefficient_mass':maxmass,
            'minimum_observed_denominator':minsep}


def first_jet_obstruction():
    # A true negative control: odd v-exponents cancel on antipodal pair and
    # exponents divisible by four coincide under a quarter turn.
    # Work in the (w, k_base) basis, k_base=(3,-2)=w+k.
    # First coordinate of every transformed native label retains the
    # zero mod4 / odd mod4 dichotomy.
    # S mod4 has top row (3,0) in physical Fourier conventions.
    S1=np.array([[3,-4],[-2,3]],int)%4
    M=np.eye(2,dtype=int);a0=list(product(range(-1,2),range(-9,10)))
    for _ in range(64):
        for a,b in a0:
            h=int((M@np.array([a,b]))[0]%4)
            require(h in ((0,) if a==0 else (1,3)),'all transformed native first exponents')
            p=(1+(-1)**h)
            q=(1j)**h+(-1j)**h
            require(abs(p-q)<1e-12,'quarter-turn antipodal first-jet obstruction')
        M=M@S1%4
    # A bracket producing v² (with one arbitrary u factor) separates this.
    require(1+(-1)**2==2 and (1j)**2+(-1j)**2==-2,'even second phase breaks obstruction')
    return 64*len(a0)


if __name__=="__main__":
    print(json.dumps({'vectorization':vectorization(),'bracket_labels':bracket_labels(),
                      'jet_interpolation':jet_interpolation(),
                      'first_jet_negative_control_cases':first_jet_obstruction(),
                      'status':'PASS'},sort_keys=True))
