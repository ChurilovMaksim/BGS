import numpy as np
from math import ceil
def req(v,msg):
    if not v: raise RuntimeError(msg)
for N in (401,801,1601,3201):
    alpha=.6;b=.85
    l=np.array([int(N**alpha),int(N**alpha)+1]);w=np.array([l[1],-l[0]])
    h=N**(alpha-b);L=ceil(np.linalg.norm(w)/h)
    # A finite atomic singular target: dwell at 3 points, closed connector.
    points=[np.array([.1,.2]),np.array([.3,.7]),np.array([.8,.4])]
    steps=[w.astype(float)/L]*L
    # last part: zero-winding connectors through the 3 dwell points
    cons=[]
    for i in range(3):
        q=points[(i+1)%3]-points[i];k=ceil(np.linalg.norm(q)/h)
        cons.append([q/k]*k)
    P=L+sum(map(len,cons));q0=(N-P)//3
    req(P<N,'pre-asymptotic count')
    for i in range(3):
        steps += [np.zeros(2)]*(q0 if i<2 else N-P-2*q0)+cons[i]
    ds=np.array(steps);req(len(ds)==N,'N')
    x=points[0]+np.vstack([np.zeros((1,2)),np.cumsum(ds[:-1],axis=0)])
    x%=1
    H=np.exp(2j*np.pi*x)
    K=np.angle(np.roll(H,-1,axis=0)*np.conj(H))
    Km=np.angle(np.conj(np.roll(H,1,axis=0))*H)
    req(np.max(abs(K-2*np.pi*ds))<2e-10,'branch')
    req(np.max(abs(Km-2*np.pi*np.roll(ds,1,axis=0)))<2e-10,'negative sign')
    Y=N/(2*np.linalg.norm(l))*(K+Km)
    req(np.max(abs(Y.mean(axis=0)-2*np.pi*w/np.linalg.norm(l)))<1e-10,'flux')
    centered=Y-Y.mean(axis=0)
    hs=np.sqrt(np.mean(np.sum(centered**2,axis=1)))
    req(hs>.5*N**((1-b)/2),'growth')
    for a0 in range(-2,3):
      for a1 in range(-2,3):
        a=np.array([a0,a1]);z=np.exp(2j*np.pi*(x@a));err=abs(np.mean((Y@a)*z))
        req(err<=40*(a@a)*N**(alpha+1-2*b)+1e-9,'divergence')
    # All monomial conjugates stay diagonal; verify exact offdiag overlap
    n=13;d=np.diag(Y[:n,0]);S=np.roll(np.eye(n),-1,axis=0);D=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    for a in range(n):
      for c in range(n):
        U=np.linalg.matrix_power(D,c)@np.linalg.matrix_power(S,a)
        T=U@d@U.conj().T
        req(np.max(abs(T-np.diag(np.diag(T))))==0,'covariance null')
    print(N,'flux, paired log, divergence, null covariance PASS', 'HS',hs,'winding points',L)
# Exact one-copy finite basis test on arbitrary dense A
rng=np.random.default_rng(42)
for n in (9,15,21):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    D=np.diag(np.exp(2j*np.pi*np.arange(n)/n));S=np.roll(np.eye(n),-1,axis=0)
    val=sum(abs(np.trace(A@np.linalg.matrix_power(D,b)@np.linalg.matrix_power(S,a)))**2 for a in range(n) for b in range(n))/n**2
    req(abs(val-np.trace(A@A.conj().T).real/n)<1e-10,'design')
print('orthonormal Weyl one-copy tests PASS')
for K in (11,21,41):
    j=np.arange(K);D=np.diag(np.exp(2j*np.pi*j/K));S=np.roll(np.eye(K),-1,axis=0)
    C=S@D@S.conj().T@D.conj().T
    req(np.linalg.norm(C-np.diag(np.diag(C)))==0,'primitive diag')
    req(abs(np.sum(np.angle(np.diag(C)))/(2*np.pi)-1)<1e-12,'primitive index')
print('reserved Weyl block primitive index PASS')
