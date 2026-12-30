if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Independent finite constructions for the dense Gabor occupation transform. Surrogate small matrices only."""
import itertools as I, json, math
from collections import Counter
import numpy as np
rng=np.random.default_rng(41312151); C=Counter()
def check(v,k):
    if not bool(v): raise RuntimeError(k)
    C[k]+=1
def near(x,y):
    return np.max(abs(np.asarray(x)-np.asarray(y)))<=7e-10*(1+np.max(abs(np.asarray(y))))
def frame(n):
    j=np.arange(n); g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));g/=np.linalg.norm(g)
    q=np.array([np.roll(g,a)*np.exp(2j*np.pi*b*j/n) for a,b in I.product(range(n),repeat=2)])
    return np.einsum('ai,aj->aij',q,q.conj())/n
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z); return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def run(n,m,kind):
    E=frame(n); M=n*n; U=np.eye(n) if kind=='identity' else haar(n)
    words=np.array(list(I.product(range(M),repeat=m)),dtype=int); p=np.trace(np.linalg.matrix_power(U,m))
    mats=np.broadcast_to(np.eye(n,dtype=complex),(len(words),n,n)).copy()
    for t in range(m): mats=(E[words[:,t]]@U)@mats
    amps=np.trace(mats,axis1=-1,axis2=-2)
    check(near(sum(amps),p),'unconditioned-trace-collapse')
    occ=np.array([np.bincount(w,minlength=M) for w in words]); dots=occ@occ.T
    t=rng.normal(size=M)+1j*rng.normal(size=M)
    mult=np.einsum('a,aij->ij',np.exp(t/6),E)@U
    check(near(np.trace(np.linalg.matrix_power(mult,m)),amps@np.exp(occ@t/6)),'single-quenched-nonnormal-matrix-all-dates')
    check(not near(mult.conj().T@mult,np.eye(n)),'nonunitary-negative')
    for j in range(1,4):
        O=occ if j==1 else (occ[:,:,None]*O[:,None,:]).reshape(len(occ),-1)
        coeff=amps.conj()@((dots**j)@amps)
        check(near(coeff,np.linalg.norm(amps@O)**2),'positive-occupation-tensor')
        if j==1:
            km=sum(abs(np.trace(e@np.linalg.matrix_power(U,m)))**2 for e in E)
            check(near(coeff,m*m*km),'first-chaos-normalization')
    # Evaluate Gaussian contractions via a *different numerical construction*:
    # product of one-dimensional real Hermite rules, not the e^(a*b) formula.
    h,ww=np.polynomial.hermite.hermgauss(18); ww/=math.sqrt(math.pi)
    # A standard circular complex Gaussian is the sum of independent i/r components
    # distributed with density exp(-h^2)/sqrt(pi), i.e. variance 1/2.
    for lam in (.13,.7):
        a=math.sqrt(lam/n)
        H=np.array([[sum((ww[:,None]*ww[None,:]*np.exp(a*((b+c)*h[:,None]+1j*(b-c)*h[None,:]))).ravel()) for c in range(m+1)] for b in range(m+1)])
        check(near(H,np.exp(lam*np.outer(np.arange(m+1),np.arange(m+1))/n)),'independent-complex-Gaussian-Hermite-pair-rule')
        realmean=sum(ww*np.exp(np.sqrt(2)*a*h))
        check(realmean>1.001 and near(H[1,0],1),'real-self-variance-negative')
        gram=np.ones((len(occ),len(occ)),complex)
        for k in range(M): gram*=H[occ[:,k,None],occ[None,:,k]]
        Z=amps.conj()@(gram@amps); Delta=Z-abs(p)**2
        check(near(Z,amps.conj()@(np.exp((lam/n)*dots)@amps)),'full-quenched-second-moment')
        check(Delta.real+1e-10>=(lam/n)*m**2*km and abs(Delta.imag)<1e-9,'all-orders-positive-variance')
        for _ in range(20):
            ix,iy=rng.integers(len(words),size=2)
            a1=words[ix];a2=words[iy]
            count=sum(u==v for u,v in I.product(a1,a2))
            check(count==dots[ix,iy] and near(np.prod([1+np.expm1(lam/n)*(u==v) for u,v in I.product(a1,a2)]),np.exp(lam*count/n)),'all-asynchronous-dates-with-multiplicity')
    # arbitrary non-factorable complex temporal weights: product, full edge
    # subset expansion and exact coherent word contraction, including shared dates.
    if m<=3 and n==2:
        W=(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))/(2*m)
        edges=list(I.product(range(m),repeat=2))
        masks=[words[:,i,None]==words[None,:,j] for i,j in edges]
        direct=np.ones((len(words),len(words)),complex)
        for (i,j),m1 in zip(edges,masks): direct*=1+W[i,j]*m1
        exact=0j
        for num in range(1<<len(edges)):
            spatial=np.ones((len(words),len(words)),bool); coeff=1.
            for k,(i,j) in enumerate(edges):
                if (num>>k)&1: spatial &= masks[k]; coeff*=W[i,j]
            exact+=coeff*(amps@spatial@amps.conj())
        check(near(amps@direct@amps.conj(),exact),'arbitrary-complex-temporal-weights-all-connected-subsets')
    if kind=='identity': check(near(km,1) and near(m*m*km,m*m),'identity-obstruction-to-mixing-free-claim')
for n in [2,3]:
    for m in [1,2,3]:
        for kind in ['identity','generic']:run(n,m,kind)
print(json.dumps({'status':'PASS','construction':'direct finite words vs positive tensors and 18x18 independent complex Gaussian quadrature','checks':dict(C),'total':sum(C.values())},sort_keys=True,indent=2))
