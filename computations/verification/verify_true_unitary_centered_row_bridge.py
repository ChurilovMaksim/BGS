if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""True static unitary transport, signed row, clustered-drift controls. Finite, not a proof of native asymptotics."""
import numpy as np, itertools as it, math, json
from collections import Counter
rng=np.random.default_rng(20261230); C=Counter(); worst={}
def check(a,k):
    if not bool(a): raise RuntimeError(k)
    C[k]+=1
def err(x,y):return np.max(np.abs(np.asarray(x)-np.asarray(y)))
def same(x,y,k,tol=4e-9):
    e=err(x,y);worst[k]=max(worst.get(k,0.),float(e));check(e<=tol*(1+np.max(np.abs(y))),k)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def frame(n):
    j=np.arange(n);v=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6)); v/=np.linalg.norm(v)
    g=np.array([np.roll(v,a)*np.exp(2j*np.pi*b*j/n) for a,b in it.product(range(n),repeat=2)]).T
    return g,np.array([np.outer(x,x.conj())/n for x in g.T])
def expi(s,x):
    l,q=np.linalg.eigh(x);return (q*np.exp(1j*s*l)[None,:])@q.conj().T
def op(a):return np.linalg.norm(a,2)
def herm(a):return (a+a.conj().T)/2
def kernel(n,x,d=0):
    m=np.arange(n,2*n+1);w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2
    return sum((2j*np.pi*m0/n)**d*w0*np.exp(2j*np.pi*m0*np.asarray(x)/n) for m0,w0 in zip(m,w))/n
def energy(n,w):
    return sum(16*max(0,1-4*abs(m/n-1.5))**2*abs(np.trace(np.linalg.matrix_power(w,m)))**2 for m in range(n,2*n+1))/n**2
def setup(n,cluster,L):
    G,E=frame(n); Q=haar(n)
    if cluster: theta=2*np.pi*(np.arange(n)%cluster)/cluster
    else:theta=np.sort(rng.uniform(-np.pi,np.pi,size=n))
    U=(Q*np.exp(1j*theta)[None,:])@Q.conj().T; T=lambda A:U@A@U.conj().T
    pows=[np.linalg.matrix_power(U,j) for j in range(L+1)]
    EE=np.array([[p@e@p.conj().T for e in E] for p in pows[:L]])
    A=sum(EE)/L; Zcoef=sum((L-1-j)*EE[j] for j in range(L-1))/L
    same(E-A,Zcoef-T(Zcoef),'exact-signed-coboundary')
    same(sum(A),np.eye(n),'averaged-positive-resolution')
    variance=sum(a@a for a in A)
    coh=1+2*sum(max(abs(np.diag(G.conj().T@p@G))) for p in pows[1:L])
    check(op(variance)<=coh/(n*L)+1e-10,'variance-operator-from-native-coherent-Gram-envelope')
    for a,g in zip(A,G.T):
        H=np.array([p@g for p in pows[:L]]).T
        same(op(a),op(H.conj().T@H)/(n*L),'synthesis-Gram-frame-divisor')
        check(min(np.linalg.eigvalsh(a))>=-1e-10,'positive-Gram')
    k=[sum(abs(np.trace(e@p))**2 for e in E) for p in pows]
    same(np.trace(variance),sum(k[abs(i-j)] for i,j in it.product(range(L),repeat=2))/L**2,'static-not-resampled-mean-square')
    negative=0; rowD=np.zeros(n); rowD2=np.zeros(n); native=energy(n,U); echange=0; grav=0; avgBasis=np.zeros_like(A[0])
    if n==2:
        # Positive 3-point static standard-Gaussian cubature reproduces degree <=5 expectations per dimension.
        quad=[(np.array(v),math.prod(2/3 if q==0 else 1/6 for q in v)) for v in it.product([0.,math.sqrt(3),-math.sqrt(3)],repeat=4)]
    else:
        samples=rng.normal(size=(12,n*n));quad=[(b,1/24) for s in samples for b in (s,-s)]
    for coeff,pb in quad:
        X=np.einsum('a,aij->ij',coeff,E);Y=np.einsum('a,aij->ij',coeff,A);Z=np.einsum('a,aij->ij',coeff,Zcoef)
        s=.057; V=expi(s,X)@U
        W=expi(-s,Z)@V@expi(s,Z)
        Wwrong=expi(s,Z)@V@expi(-s,Z)
        remainder=(2*op(Z)+op(X))**2*s*s/2
        check(op(W-(np.eye(n)+1j*s*Y)@U)<=remainder+1e-12,'unitary-Taylor-with-global-constant')
        if op(Wwrong-(np.eye(n)+1j*s*Y)@U)>remainder+1e-9:negative+=1
        same(np.trace(W),np.trace(V),'gauge-preserves-trace')
        # Diagonalize by Schur (unitary normals; handles multiplicities stably).
        from scipy.linalg import schur
        D,H=schur(W,output='complex')
        alpha=np.angle(np.diag(D));B=abs(Q.conj().T@H)**2
        disp=np.angle(np.exp(1j*(alpha[None,:]-theta[:,None])))*n/(2*np.pi)
        same(np.sum(B,axis=1),np.ones(n),'overlap-rows');same(np.sum(B,axis=0),np.ones(n),'overlap-columns')
        chord=np.exp(1j*(alpha[None,:]-theta[:,None]))-1
        same(np.sum(B*abs(chord)**2,axis=1),np.sum(abs((W-U)@Q)**2,axis=0),'every-source-row-chord-square')
        same(np.sum(B*chord,axis=1),np.exp(-1j*theta)*np.diag(Q.conj().T@(W-U)@Q),'every-source-row-signed-chord')
        rowD+=pb*np.sum(B*disp,axis=1);rowD2+=pb*np.sum(B*disp**2,axis=1)
        chk=0j
        z=n*theta/(2*np.pi);zp=n*alpha/(2*np.pi)
        K2=kernel(n,zp[:,None]-zp[None,:]); K1=kernel(n,z[:,None]-z[None,:])
        for i,k1 in it.product(range(n),repeat=2):
            weight=np.outer(B[i],B[k1])
            delta=(disp[i,:,None]-disp[k1,None,:])
            same(np.sum(weight*delta),np.dot(B[i],disp[i])-np.dot(B[k1],disp[k1]),'conditional-product-first-marginals')
            same(kernel(n,z[i]-z[k1]+delta),K2,'antipodal-and-periodic-pair-phases')
            chk+=np.sum(weight*(K2-K1[i,k1]))/n
        same(chk,energy(n,V)-native,'conditional-product-is-literal-canonical-even-on-diagonal')
        echange+=pb*chk.real; grav+=pb*op(X)**2
        avgBasis+=pb*(Y@Y)
    if cluster==1: check(negative==0,'scalar-phase-gauge-orders-must-coincide')
    else: check(negative>0,'wrong-gauge-order-falsified')
    # Uniform finite inequalities with precise constants from triangle/row chord formulas.
    if n==2:
        same(avgBasis,variance,'exact-9x9-product-cubature-operator-variance')
        # N/(4) chord, 2-term square, Taylor constant <=(2L+1)^2/2.
        bound=n*n/16*(2*s*s*op(variance)+2*s**4*((2*L+1)**2/2+.5)**2*(3/n))
        check(max(rowD2)<=bound+1e-12,'finite-row-microscopic-second-bound')
    check(max(abs(rowD))<=n/(2*np.pi)*(s*s*(2*L+1)**2*grav/2)+2*np.pi/n*max(rowD2)+1e-10,'centered-magnitude-not-absolute-first-moment')
def exact_cluster(n,q):
    G,E=frame(n); Q=haar(n);z=np.exp(2j*np.pi*(np.arange(n)%q)/q);V=(Q*z[None,:])@Q.conj().T
    Ps=[Q[:,np.arange(n)%q==t]@Q[:,np.arange(n)%q==t].conj().T for t in range(q)]
    h=1e-4; S=0; negnum=0
    for m in range(1,2*q+3):
        F=np.trace(np.linalg.matrix_power(V,m)); expected2=0.
        for e in E:
            # F'(0),F''(0) through independent marked date recursion; compare both signs central finite differences.
            v1=1j*e@V;v2=-e@e@V;zero=np.eye(n,dtype=complex);d1=0*zero;d2=0*zero
            for _ in range(m): zero,d1,d2=V@zero,v1@zero+V@d1,v2@zero+2*v1@d1+V@d2
            g2=2*abs(np.trace(d1))**2+2*np.real(np.conj(F)*np.trace(d2)); expected2+=g2
            ge=lambda t:abs(np.trace(np.linalg.matrix_power(expi(t,e)@V,m)))**2
            same((ge(h)+ge(-h)-2*ge(0))/h**2,g2,'trace-true-second-derivative-numerical',3e-4)
        pin=sum(np.trace(sum(P@e@P for P in Ps)@sum(P@e@P for P in Ps)).real for e in E)
        check(pin+1e-10>=1/q,'pinching-reversal-mass-floor')
        if m%q==0:
            should=2*m*m*(1-n*pin);negnum+=should<-1e-9
        else:should=2*m*m*sum(abs(np.trace(e@np.linalg.matrix_power(V,m)))**2 for e in E)
        same(expected2,should,'clustered-coherent-curvature-expectation')
    check(negnum>=1,'real-recurrent-curvature-strictly-negative')
for n in (2,3,5):
    setup(n,0,3)
    setup(n,1 if n==2 else n,4) # true degeneracy and simple root-of-unity sectors
for n,q in [(4,2),(6,2),(6,3)]:exact_cluster(n,q)
print(json.dumps({'status':'PASS','construction':'genuine static Hermitian matrix; cubature, source overlap rows, pair Fourier, finite derivative','total':sum(C.values()),'checks':dict(C),'max_errors':worst},sort_keys=True,indent=2))
