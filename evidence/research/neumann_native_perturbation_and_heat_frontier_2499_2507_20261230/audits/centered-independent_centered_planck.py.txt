#!/usr/bin/env python3
"""Independent matrix-coordinate replay for centered physical Weyl/time susceptibility."""
import numpy as np, itertools as it, math,json
from collections import Counter
rng=np.random.default_rng(45133121);C=Counter();worst={}
def ck(b,k):
    if not b: raise RuntimeError(k)
    C[k]+=1
def same(x,y,k,tol=3e-9):
    e=np.max(abs(np.asarray(x)-np.asarray(y)));worst[k]=max(worst.get(k,0.),float(e));ck(e<=tol*(1+np.max(abs(y))),k)
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q@(np.diag(np.diag(r)/np.abs(np.diag(r))))
def expi(s,x):
    l,q=np.linalg.eigh(x);return (q*np.exp(1j*s*l)[None,:])@q.conj().T
def run(n,kind):
    X=list(it.product(range(n),repeat=2));j=np.arange(n)
    W=np.array([np.diag(np.exp(2j*np.pi*b*j/n))@np.roll(np.eye(n),a,axis=0) for a,b in X])
    g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));g/=np.linalg.norm(g)
    GX=W@g; p=np.array([np.outer(h,h.conj()) for h in GX]);B=abs(GX@GX.conj().T)**2
    cen=B-np.ones_like(B)/n;evals,Z=np.linalg.eigh(cen)
    same(min(evals),0.,'scalar-null-covariance')
    same(cen@np.ones(n*n),np.zeros(n*n),'full-scalar-removed')
    G=abs(np.einsum('i,aij,j->a',g.conj(),W,g))
    signs=np.array([[np.exp(2j*np.pi*(a*d-b*c)/n) for a,b in X] for c,d in X])
    same(signs@(G**2)/n,G**2,'Moyal-self-duality-direct')
    V=haar(n) if kind=='generic' else W[n]
    modes=(Z*np.sqrt(np.maximum(evals,0))[None,:]).T
    H=np.array([np.einsum('a,aij->ij',row,p/n) for row in modes])
    ck(max(abs(np.trace(h)) for h in H)<2e-7,'real-Hermitian-traceless-static-directions')
    D={};u={};prs={}
    for m in range(-20,21):
        vm=np.linalg.matrix_power(V,m);q=np.array([h.conj()@vm@h for h in GX])
        us=np.trace(W.conj().transpose(0,2,1)@vm,axis1=-1,axis2=-2)/n;u[m]=us;prs[m]=np.trace(vm)
        s=(q.conj()@(cen@q)).real/n**2;D[m]=s
        same(s,n*sum((G[1:]**4)*abs(us[1:])**2),'contracted-centered-operator-Frourier-energy')
        same(s,sum(abs(np.trace(h@vm))**2 for h in H),'real-perturbation-susceptibility')
        if m in [1,3]:
            h=.00001
            slopes=np.array([(np.trace(np.linalg.matrix_power(expi(h,z)@V,m))-np.trace(np.linalg.matrix_power(expi(-h,z)@V,m)))/(2*h) for z in H])
            same(s,np.sum(abs(slopes)**2)/m**2,'direct-noncommuting-trace-variation',2e-7)
        if m>0:same(s,D[-m],'signed-clock-reversal')
    for s0 in [2,3]:
        S=X[:s0*s0] if s0*s0<=len(X) else X
        rho=min(G[((a-c)%n)*n+(b-d)%n]**4 for a,b in S for c,d in S if (a,b)!=(c,d))
        P=np.array([W[a*n+b] for a,b in S]);sz=len(S)
        for l in [3,4,5]:
            dates=list(range(1-l,l));wt=np.array([1-abs(d)/l for d in dates])/l
            E=lambda a:sum(w*abs(prs[a+d])**2/n for w,d in zip(wt,dates))
            Q=lambda a:sum(w*D[a+d] for w,d in zip(wt,dates))
            for a0 in [0,2,4,6]:
                F=np.array([(z@np.linalg.matrix_power(V,t)).ravel()/math.sqrt(n) for t in range(l) for z in P])
                F2=np.array([(z@np.linalg.matrix_power(V,t+a0)).ravel()/math.sqrt(n) for t in range(l) for z in P])
                cross=np.sum(abs(F.conj()@F2.T)**2)
                independently=0.
                for (i,j1),(k,j2) in it.product(S,repeat=2):
                    independently+=sum(l*l*w*abs(u[a0+d][((i-k)%n)*n+(j1-j2)%n])**2 for w,d in zip(wt,dates))
                same(cross,independently,'translated-time-Weyl-cross-Gram')
                ck(Q(0)+1e-8>=rho*(sz/n-E(0)) and Q(a0)+Q(0)+1e-8>=rho*(2*sz/n-E(a0)-E(0)),'two-window-centered-scalar-alternative')
        for _ in range(5):
            phi=haar(n)[:,0]
            vals=[abs(phi.conj()@w@phi)**2 for w in W]
            ck(np.dot(G[1:]**4,vals[1:])+1e-8>=rho*(sz/n-1),'individual-vector-Weyl-uncertainty')
    if n<=5:
        # Exact finite uniform product phases for balanced exponents up to four.
        Q=haar(n)
        ZG=np.array([G[1:]**2*np.einsum('i,aij,j->a',Q[:,k].conj(),W[1:].conj().transpose(0,2,1),Q[:,k]) for k in range(n)])
        H0=ZG.conj()@ZG.T
        phases=np.exp(2j*np.pi*np.array(list(it.product(range(5),repeat=n)))/5)
        ds=np.sum(abs(phases@ZG)**2,axis=1)/n
        same(ds.mean(),np.trace(H0)/n,'phase-ensemble-actual-mean')
        same((ds**2).mean(),(np.trace(H0)**2+np.trace(H0@H0)-sum(np.diag(H0)**2))/n**2,'finite-balanced-4th-moment')
        ck(np.mean(ds>=ds.mean()/2)>=1/8,'phase-positive-fraction')
    if kind=='clock' and n>=5:
        m=math.ceil(1.25*n)
        ck(abs(prs[m])<1e-8 and np.sum(abs(u[m])>1e-8)==1,'native-tent-negative-remembered-bare-clock')
for n in (3,5,7):
    for kind in ('generic','clock'):run(n,kind)
print(json.dumps({'status':'PASS','construction':'direct finite Weyls and independent unitary susceptibility, translated frame Gram and exact finite phase quadrature','total':sum(C.values()),'checks':dict(C),'max_errors':worst},sort_keys=True,indent=2))
