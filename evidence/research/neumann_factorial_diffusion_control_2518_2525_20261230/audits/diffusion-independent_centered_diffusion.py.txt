#!/usr/bin/env python3
"""Independent finite color-diffusion/Weyl replay; no stochastic-time discretization claimed exact."""
import numpy as np,itertools as it,math,json
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(41312251)
def ck(v,k):
    if not bool(v):raise RuntimeError(k)
    cc[k]+=1
def same(x,y,k,tol=4e-9):
    e=np.max(abs(np.asarray(x)-np.asarray(y)));mx[k]=max(mx.get(k,0.),float(e));ck(e<=tol*(1+np.max(abs(np.asarray(y)))),k)
def adj(x):return x.conj().T
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
def expi(s,x):
    l,q=np.linalg.eigh(x);return (q*np.exp(1j*s*l)[None,:])@adj(q)
for n in [3,5,7,9,11]:
    x=list(it.product(range(-(n//2),n//2+1),repeat=2));j=np.arange(n)
    M=np.array([np.exp(1j*np.pi*a*b/n)*np.diag(np.exp(2j*np.pi*b*j/n))@np.roll(np.eye(n),-a,axis=0) for a,b in x])
    gp=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));gp/=np.linalg.norm(gp);G=M@gp
    def theta(a,b):
        return sum((-1)**((b*t+a*v+n*t*v)%2)*np.exp(-np.pi*((a+n*t)**2+(b+n*v)**2)/(2*n)) for t,v in it.product(range(-5,6),repeat=2))
    t0=theta(0,0);gd=abs(np.einsum('i,aij,j->a',gp.conj(),M,gp));g2=gd**2;g4=gd**4
    same(gd,[abs(theta(*d)/t0) for d in x],'all-exact-odd-torus-ambiguity-relative-images')
    for u,(a,b) in enumerate(x):
        base=np.exp(-np.pi*(a*a+b*b)/(2*n))/t0
        ck(.5<gd[u]/base<1.5,'no-even-seam-extrapolation-relative-floor')
    g4[x.index((0,0))]=0.;idx=g4>0;ck(1e-2*np.exp(-np.pi*(n-1)**2/n)<min(g4[idx])<100*np.exp(-np.pi*(n-1)**2/n),'qmin-scale')
    E=np.array([np.outer(h,h.conj()) for h in G])/n;C=abs(G@adj(G))**2-np.ones((n*n,n*n))/n;l,z=np.linalg.eigh(C);H=np.einsum('xy,yij->xij',(z*np.sqrt(np.maximum(l,0))[None,:]).T,E)
    sigma=sum(g4)/n
    same(sum(H@H),sigma*np.eye(n),'color-horizontal-quadratic-variation-is-scalar')
    X=haar(n);same(sum(H@X@H),sum(q*w@X@adj(w) for q,w in zip(g4,M))/n,'non-Hermitian-averaged-channel-Weyl-twirl')
    for v,(e,W) in enumerate(zip(x,M)):
        gamma=sum(q*(1-np.cos(2*np.pi*(a*e[1]-b*e[0])/n)) for q,(a,b) in zip(g4,x))/n**2
        act=sum((h@W@h-(h@h@W+W@h@h)/2)/n for h in H)
        same(act,-gamma*W,'true-adjoint-generator-each-Weyl-character')
    if n<=7:
        Q=haar(n);th=np.arange(n)*4/n+.16;U=(Q*np.exp(1j*th)[None,:])@adj(Q)
        inb=adj(Q)@H@Q;L=np.sum(abs(inb)**2,axis=0);A=np.array([np.diag(y).real for y in inb]);vel=A.T@A
        same(L.sum(axis=1),np.ones(n)*sigma,'offplusdiagonal-row-normalization')
        same(vel.sum(axis=1),np.zeros(n),'no-invisible-scalar-velocity-direction')
        # Direct second-order central power using paths M(s) and Hungarian angular assignment.
        from scipy.optimize import linear_sum_assignment
        for b in H[::max(1,n*n//8)]:
            true=adj(Q)@b@Q;dts=[]
            for t in [1e-4,-1e-4]:
                ev=np.linalg.eigvals(expi(t,b)@U);w=np.angle(ev[None,:]*np.exp(-1j*th[:,None]));ids=linear_sum_assignment(abs(w))[1];dts.append(w[np.arange(n),ids])
            target=np.array([sum(abs(true[i,jj])**2/np.tan((th[i]-th[jj])/2) for jj in range(n) if jj!=i) for i in range(n)])
            same((dts[0]+dts[1])/1e-8,target,'cot-drift-phase-curvature-sign-and-factor',3e-6)
    # Position and cat reciprocal small modes, not phase independence or actual eigenbasis.
    v0=np.eye(n)[0];v1=np.eye(n)[n//2];cp=(v0+v1)/math.sqrt(2);cm=(v0-v1)/math.sqrt(2)
    L01=sum(abs(v0@b@v1)**2 for b in H);D=sum((np.real(cp@b@cp)-np.real(cm@b@cm))**2 for b in H)
    if n>=7:ck(L01<.05/n and D<.2/n,'wrong-uniform-offdiag-or-relative-wise-floor-falsified')
# Haar Vandermonde exponents from exact finite polynomial degree at interior
# collision profiles with k distinct microscopic offsets, all spectators separated.
for n in range(2,8):
    for k in range(2,n+1):
        a=np.linspace(.03,.93,k);b=np.linspace(1.5,4.7,n-k)
        def density(t):return math.prod(abs(np.exp(1j*x)-np.exp(1j*y))**2 for x,y in it.combinations(np.r_[t*a,b],2))
        y=density(1e-5)/density(2e-5);same(y,0.5**(k*(k-1)),'fixed-dimension-local-Vandermonde-contact-order',8e-5)
        ck(k*(k-1)+k==k*k and k*(k-1)+k-1==k*k-1,'free-anchor-vs-independent-origin-power')
print(json.dumps({'status':'PASS','construction':'direct finite theta+Gram Gaussian and double-commutator, cyclic cot phases and Haar contact polynomial','total':sum(cc.values()),'checks':dict(cc),'max_errors':mx},sort_keys=True,indent=2))
