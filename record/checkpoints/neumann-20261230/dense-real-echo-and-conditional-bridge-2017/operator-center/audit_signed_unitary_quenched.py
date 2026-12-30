#!/usr/bin/env python3
"""Independent matrix controls for signed Gabor 834e87bf; larger test strengths are nonliteral."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm, expm_frechet
from numpy.polynomial.legendre import leggauss
import json
rng=np.random.default_rng(442991)
def need(x,reason):
    if not x: raise RuntimeError(reason)
def err(A,B):return float(np.max(np.abs(A-B)))
def frames(n):
    j=np.arange(n);g=np.exp(-np.pi*np.minimum(j,n-j)**2/n);g/=np.linalg.norm(g)
    return np.array([np.roll(g,v)*np.exp(2j*np.pi*u*j/n) for u in range(n) for v in range(n)])
def uni(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(z)[0]
worst={k:0. for k in ('slope','short','cov_moment','duhamel','state_mass')}
counts=dict(repeated_blocks=0,velocities=0,short_gram=0,trace_derivatives=0,wrong_sign=0,ignoring_rotation=0,fejer_blocks=0)
for n in (3,5,7,9):
    G=frames(n);E=G[:,:,None]*G.conj()[:,None,:]/n
    need(err(E.sum(axis=0),np.eye(n))<1e-14,"tight frame")
    h=rng.normal(size=n*n);X=np.einsum('x,xij->ij',h,E)
    U=uni(n);W=uni(n); labels=np.array([k//2 for k in range(n)])
    ang=.12+labels*.75
    R=(W*np.exp(1j*ang))@W.conj().T
    # Symmetric random forcing of a unitary with nontrivial exact blocks.
    for eps in (3.e-6,-3.e-6):
        T=expm(1j*eps*X)@R
        roots=np.angle(np.linalg.eigvals(T))
        for band in np.unique(labels):
            ii=np.flatnonzero(labels==band);c=ang[ii[0]]
            ds=np.angle(np.exp(1j*(roots-c))); ds=ds[np.argsort(abs(ds))[:len(ii)]]
            slope=np.sort(ds/eps); restricted=W[:,ii].conj().T@X@W[:,ii]; truth=np.linalg.eigvalsh(restricted)
            es=err(slope,truth);worst['slope']=max(worst['slope'],es);need(es<1e-5,"multiplicity polar slopes")
            counts['repeated_blocks']+=int(len(ii)>1);counts['velocities']+=len(ii)
    C=(E.reshape(n*n,-1)@E.reshape(n*n,-1).conj().T).real
    need(err(np.trace(C),1)<1e-14,"real gaussian covariance trace")
    fourth=(np.trace(C)**2+2*np.trace(C@C))
    # independent finite Gaussian moment contraction, using E traces instead of C.
    fourth2=sum(np.trace(a@a).real*np.trace(b@b).real+2*np.trace(a@b).real**2 for a in E for b in E)
    ec=abs(fourth-fourth2);worst['cov_moment']=max(worst['cov_moment'],ec);need(fourth<=3+1e-12 and ec<1e-12,"Gaussian HS fourth")
    for L in (2,3,5):
        ks=[sum(abs(g.conj()@np.linalg.matrix_power(U,j)@g)**2 for g in G)/n**2 for j in range(L)]
        diag=0
        for e in E:
            mean=sum(np.linalg.matrix_power(U,-j)@e@np.linalg.matrix_power(U,j) for j in range(L))/L
            diag+=np.linalg.norm(mean)**2
        expected=(L*ks[0]+2*sum((L-j)*ks[j] for j in range(1,L)))/L**2
        eq=abs(diag-expected);worst['short']=max(worst['short'],eq);need(eq<1e-13,"quenched same-generator contraction");counts['short_gram']+=1
    nodes,weights=leggauss(16);nodes=(nodes+1)/2;weights/=2
    for s in (.13,.41):
        V=expm(1j*s*X)@U
        for m in (1,3,8):
            Vm=np.linalg.matrix_power(V,m)
            for x in range(n*n):
                dV=expm_frechet(1j*s*X,1j*s*E[x],compute_expm=False)@U
                truth=m*np.trace(np.linalg.matrix_power(V,m-1)@dV)
                calc=wrong=0j
                for z,w in zip(nodes,weights):
                    Y=expm(1j*z*s*X);calc+=w*np.trace(Y@E[x]@Y.conj().T@Vm)
                    wrong+=w*np.trace(Y.conj().T@E[x]@Y@Vm)
                calc*=1j*s*m;wrong*=1j*s*m;ed=abs(calc-truth)
                need(ed<1e-12,"rotated trace derivative");worst['duhamel']=max(worst['duhamel'],ed);counts['trace_derivatives']+=1
                counts['wrong_sign']+=int(abs(wrong-truth)>1e-5);counts['ignoring_rotation']+=int(abs(1j*s*m*np.trace(E[x]@Vm)-truth)>1e-5)
        for z in (.17,.61):
            Y=expm(1j*z*s*X); Gz=(Y@G.T).T
            k=[sum(abs(g.conj()@np.linalg.matrix_power(V,j)@g)**2 for g in Gz)/n**2 for j in range(80)]
            worst['state_mass']=max(worst['state_mass'],abs(k[0]-1));need(abs(k[0]-1)<1e-12,"conditional mass")
            toe=np.array([[k[abs(j-i)] for i in range(16)] for j in range(16)])
            need(min(k)>=0 and min(np.linalg.eigvalsh(toe))>-1e-12,"nonnegative *and* positive definite")
            for L in (2,4,8):
                for H in (3,7,20):
                    for A in (2,13,35):
                        need(sum(k[A:A+H])<=10*(1+H/L)*(1+2*sum(k[1:L+1])),"translated finite positive band")
                        counts['fejer_blocks']+=1
need(counts['wrong_sign']>100 and counts['ignoring_rotation']>100,"perturbed packet genuinely matters")
print(json.dumps(dict(status='PASS',counts=counts,max_errors=worst,scope='Nonliteral finite matrices validate algebra, not the native asymptotic or vanishing bias.'),sort_keys=True,indent=2))
