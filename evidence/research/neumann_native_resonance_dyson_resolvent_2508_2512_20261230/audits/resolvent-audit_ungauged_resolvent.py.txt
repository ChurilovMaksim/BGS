#!/usr/bin/env python3
"""Independent finite algebra audit for 22361108, not a Monte Carlo proof of asymptotic bounds."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm
from itertools import product
import json
rng=np.random.default_rng(5505)
def req(x,t):
    if not x:raise RuntimeError(t)
def err(x):return float(np.max(np.abs(x)))
def tensor(xs):
    a=np.ones((1,1),complex)
    for x in xs:a=np.kron(a,x)
    return a
def sector(U,p,q):return tensor([U]*p+[U.conj()]*q)
def induced(H,p,q):
    k=p+q;In=np.eye(len(H))
    return sum(tensor([In]*l+([H] if l<p else [-H.conj()])+[In]*(k-1-l)) for l in range(k))
def randomU(n):
    t=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(t)[0]
def frame(n):
    j=np.arange(n);g=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-5,6));g/=np.linalg.norm(g)
    gs=np.array([np.roll(g,q)*np.exp(2j*np.pi*p*j/n) for p,q in product(range(n),repeat=2)])
    return gs[:,:,None]*gs.conj()[:,None,:]/n
counts=dict(wick=0,dependence_negative=0,spectator_bounds=0,gauge_identity=0,coboundary=0,poisson=0,omitted_gauge_negative=0)
worst={'wick':0.,'commutator':0.,'gauge':0.,'poisson':0.}
# Exact degree-4 Gaussian contractions via a product of 3-point Gauss-Hermite rules.
for n in (2,3,7):
    for ns in (2,3,4):
        for r in range(4):
            As=[];bs=[]
            for j in range(ns):
                H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));As.append((H+H.conj().T)/2)
                bs.append(rng.normal(size=n)+1j*rng.normal(size=n))
            A=np.array(As);b=np.array(bs)
            z=A[:,None]@b[:,:,None][None,:];z=z[:,:,:,0]
            x=sum(np.linalg.norm(v)**2 for v in z.reshape(-1,n));y=sum(np.vdot(z[i,j],z[j,i]) for i,j in product(range(ns),repeat=2));w=np.linalg.norm(sum(z[i,i] for i in range(ns)))**2
            tot=float((x+y+w).real);rhs=3*np.linalg.eigvalsh(sum(h@h for h in A))[-1]*sum(np.linalg.norm(v)**2 for v in b)
            qtot=0.;opts=[(-np.sqrt(3),1/6),(0.,2/3),(np.sqrt(3),1/6)]
            for a in product(opts,repeat=ns):
                coef=np.array([x[0] for x in a]);pp=np.prod([x[1] for x in a])
                val=np.linalg.norm(np.tensordot(coef,A,axes=1)@np.tensordot(coef,b,axes=1))**2;qtot+=pp*val
            delta=abs(qtot-tot);worst['wick']=max(worst['wick'],delta);req(delta<1e-10 and qtot<=rhs+1e-9,"same-real fourth moment")
            counts['wick']+=1;counts['dependence_negative']+=int(abs(qtot-x)>1e-3)
for n in (3,5):
    U=randomU(n);Is=np.eye(n);E=frame(n);L=4
    powers=[np.linalg.matrix_power(U,j) for j in range(L)]
    A=np.array([sum(v@e@v.conj().T for v in powers)/L for e in E])
    Z=np.array([sum((L-1-j)*v@e@v.conj().T for j,v in enumerate(powers))/L for e in E])
    for p,q in ((1,0),(0,1),(1,1),(2,0),(1,2)):
        if n>3 and p+q>2:continue
        k=p+q;U0=sector(U,p,q);dim=len(U0);I=np.eye(dim)
        E0=np.array([induced(i,p,q) for i in E]);A0=np.array([induced(i,p,q) for i in A]);Z0=np.array([induced(i,p,q) for i in Z])
        for a in (.06,.81):
            z=np.exp(-a/n+.31j);R=np.linalg.inv(I-z*U0)
            agg=sum((R@i).conj().T@(R@i) for i in E0)
            phases=np.linalg.eigvals(U)
            max1=0.
            for l in range(k):
                spec=[phases if j<p else phases.conj() for j in range(k) if j!=l]
                for sp in product(*spec):
                    RR=np.linalg.inv(Is-z*np.prod(sp)*(U if l<p else U.conj()));Es=E if l<p else E.conj()
                    C=sum((RR@i).conj().T@(RR@i) for i in Es);max1=max(max1,float(np.linalg.eigvalsh(C)[-1]))
            req(np.linalg.eigvalsh(agg)[-1]<=k*k*max1+1e-9,"spectator leg shift quadratic bound");counts['spectator_bounds']+=1
            for i,zz in enumerate(Z0):
                test=(R@zz-zz@R)-z*R@(A0[i]-E0[i])@U0@R
                zzerr=err(test);worst['commutator']=max(worst['commutator'],zzerr);req(zzerr<2e-10,"exact signed coboundary/commutator");counts['coboundary']+=1
            for t in (.013,.074):
                xi=rng.normal(size=n*n);X=np.tensordot(xi,E,axes=1);Zx=np.tensordot(xi,Z0,axes=1)
                G=expm(-1j*t*Zx);V=sector(expm(1j*t*X)@U,p,q);W=G@V@G.conj().T
                RW=np.linalg.inv(I-z*W);RV=np.linalg.inv(I-z*V)
                terms=(RW-R)+(RW-R)@(G-I)+(R@G-G@R)
                gg=err((RV-R)-G.conj().T@terms);worst['gauge']=max(worst['gauge'],gg);req(gg<1e-10,"actual original-basis identity")
                counts['gauge_identity']+=1;counts['omitted_gauge_negative']+=int(err((RV-R)-terms)>1e-7)
                po=err(RV+RV.conj().T-I-(1-abs(z)**2)*(RV.conj().T@RV));worst['poisson']=max(worst['poisson'],po);req(po<1e-9,"complex Poisson");counts['poisson']+=1
req(counts['dependence_negative']>=30 and counts['omitted_gauge_negative']>=15,"adverse cases")
print(json.dumps(dict(status='PASS',counts=counts,max_errors=worst),indent=2,sort_keys=True))
