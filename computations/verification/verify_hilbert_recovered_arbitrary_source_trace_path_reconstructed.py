#!/usr/bin/env python3
"""Fresh finite normalized matrix Ito drift/bracket and Gaussian Gram controls.
Not a proof of the path limit or literal native noncollapse.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,sys,numpy as np
rng=np.random.default_rng(2027010166);counts=dict(drift=0,bracket=0,gram=0);worst=0.
for n in (1,2,3,5,7,9):
    I=np.eye(n);B=[]
    for i in range(n):
        X=np.zeros((n,n),complex);X[i,i]=1/np.sqrt(n);B.append(X)
    for i in range(n):
      for j in range(i+1,n):
        X=np.zeros((n,n),complex);X[i,j]=X[j,i]=1/np.sqrt(2*n);B.append(X)
        X=np.zeros((n,n),complex);X[i,j]=-1j/np.sqrt(2*n);X[j,i]=1j/np.sqrt(2*n);B.append(X)
    B=np.array(B)
    for t in range(10):
        Q=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        if t==0:z=np.ones(n,complex)
        elif t==1:z=np.exp(2j*np.pi*np.arange(n)/n)
        else:z=np.exp(1j*rng.uniform(-np.pi,np.pi,n))
        U=(Q*z)@Q.conj().T
        K=5;p=[np.linalg.matrix_power(U,k)for k in range(2*K+1)]
        T=np.array([np.trace(A)for A in p]);m=T/n
        D=np.array([[1j*k*np.trace(A@p[k])for A in B]for k in range(1,K+1)])
        for k in range(1,K+1):
            # Half second directional derivative of trace (e^{isA} U)^k at s=0.
            # One second derivative insertion, plus all ordered double first derivatives.
            direct=0j
            for A in B:
                direct+=-k*np.trace(A@A@p[k])/2
                for l in range(1,k):
                    direct+=-(k/2)*np.trace(A@p[l]@A@p[k-l])
            expected=-(k/2)*(T[k]+sum(T[l]*T[k-l]for l in range(1,k))/n)
            err=abs(direct-expected);worst=max(worst,err);assert err<2e-10
            counts['drift']+=1
            for l in range(1,K+1):
                ex1=k*l*(m[k-l]if k>=l else m[l-k].conjugate())
                ex2=-k*l*m[k+l]
                err=max(abs(np.dot(D[k-1],D[l-1].conj())-ex1),abs(np.dot(D[k-1],D[l-1])-ex2))
                worst=max(worst,err);assert err<2e-10;counts['bracket']+=1
        DR=np.vstack([D.real,D.imag]);G=DR@DR.T
        V=np.array([1j*k*z**k for k in range(1,K+1)])
        VR=np.vstack([V.real,V.imag]);GG=VR@VR.T/n
        err=np.max(abs(G-GG));worst=max(worst,err);assert err<2e-10 and np.linalg.eigvalsh(G).min()>-1e-10
        counts['gram']+=1
print(json.dumps(dict(status='PASS',scope='finite true matrix Ito trace generator and bracket; no asymptotic or native result',counts=counts,max_residual=worst),indent=2,sort_keys=True))
