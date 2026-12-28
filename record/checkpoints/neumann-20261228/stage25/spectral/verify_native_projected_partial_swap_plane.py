"""Finite exact cross-purity, parity projection and dimension-sensitive guards for 5df7c1fa."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math
import numpy as np
rng=np.random.default_rng(413244)

def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(z)[0]

# Direct independently permuted two-copy swaps and exact projected orthogonal compression.
counts=[0,0,0,0]
for a,b in [(2,2),(2,3),(3,3),(3,4),(3,5),(4,5)]:
    N=a*b;n=N*N;I=np.eye(n)
    fa=np.array([((j//b)*b+(i%b))*N+((i//b)*b+(j%b)) for i in range(N) for j in range(N)])
    fb=np.array([((i//b)*b+(j%b))*N+((j//b)*b+(i%b)) for i in range(N) for j in range(N)])
    f=np.array([j*N+i for i in range(N) for j in range(N)])
    A,B,F=I[fa],I[fb],I[f]
    gram=np.array([[1,1/N],[1/N,1]])
    dot=lambda X,Y:np.vdot(X,Y)/n
    def perp(X):
        c=np.linalg.solve(gram,np.array([dot(I,X),dot(F,X)]));return X-c[0]*I-c[1]*F
    R1=perp(A+B);R2=perp(A-B);G1=R1/math.sqrt(dot(R1,R1).real);G2=R2/math.sqrt(dot(R2,R2).real)
    assert abs(dot(G1,G2))<1e-14
    cplus=(1/a+1/b)**2/(1+1/N);cminus=(1/a-1/b)**2/(1-1/N)
    bp=1+1/N-cplus;bm=1-1/N-cminus
    assert abs(dot(R1,R1)-2*bp)<1e-13 and abs(dot(R2,R2)-2*bm)<1e-13
    for rep in range(10):
        if rep%4==0:W=np.kron(haar(a),haar(b))
        elif rep%4==1 and a==b:
            S=np.eye(N)[[j*a+i for i in range(a) for j in range(a)]];W=np.kron(haar(a),haar(b))@S
        else:W=haar(N)
        X=W.reshape(a,b,a,b)/math.sqrt(N);m=X.transpose(0,2,1,3).reshape(a*a,b*b);mx=X.transpose(0,3,1,2).reshape(N,N)
        p=np.linalg.norm(m@m.conj().T)**2;q=np.linalg.norm(mx@mx.conj().T)**2
        U=np.kron(W,W)
        np.testing.assert_allclose([dot(A,U@A@U.conj().T),dot(B,U@B@U.conj().T),dot(A,U@B@U.conj().T),dot(B,U@A@U.conj().T)],[p,p,q,q],atol=2e-13)
        direct=np.array([[dot(v,U@w@U.conj().T) for w in [G1,G2]] for v in [G1,G2]])
        expected=np.diag([(p+q-cplus)/bp,(p-q-cminus)/bm])
        assert np.max(abs(direct-expected))<3e-13
        rho=max(abs(np.diag(expected)));assert rho<=1+1e-13
        for _ in range(3):
            v=rng.normal(size=2)+1j*rng.normal(size=2);v/=np.linalg.norm(v);w=rng.normal(size=2)+1j*rng.normal(size=2);w/=np.linalg.norm(w)
            assert abs(np.vdot(v,direct@w))<=rho+1e-13;counts[1]+=1
        # Label-specific moving source/target charts preserving actual full swap.
        Ji=haar(N);Jo=haar(N);Ui=np.kron(Ji,Ji);Uo=np.kron(Jo,Jo);native=Jo@W@Ji.conj().T;Un=np.kron(native,native)
        Yin=Ui@G2@Ui.conj().T;Yout=Uo@G1@Uo.conj().T
        assert abs(dot(Yout,Un@Yin@Un.conj().T))<3e-13
        counts[0]+=1

# Direct SVD/no need for full two-copy matrices; stress dimensions and near-product/near-swap orientations.
for a,b in [(2,9),(3,11),(4,17),(5,5),(7,7),(9,9),(11,11),(6,19),(9,13)]:
    N=a*b
    for rep in range(12):
        W=np.kron(haar(a),haar(b));G=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));G=(G+G.conj().T)/2;lam,V=np.linalg.eigh(G);lam/=max(abs(lam));eps=10**rng.uniform(-5,.9);W=((V*np.exp(1j*eps*lam))@V.conj().T)@W
        X=W.reshape(a,b,a,b)/math.sqrt(N);m=X.transpose(0,2,1,3).reshape(a*a,b*b);mx=X.transpose(0,3,1,2).reshape(N,N)
        U,S,Vh=np.linalg.svd(m,full_matrices=False);s=S[0]**2;t=max(0,1-s);A=U[:,0].reshape(a,a);B=Vh[0].reshape(b,b)
        C=(S[0]*np.einsum('ik,jl->ijkl',A,B)).transpose(0,3,1,2).reshape(N,N);D=mx-C
        assert np.linalg.norm(s*A@A.conj().T,2)<=1/a+1e-12 and np.linalg.norm(s*B@B.conj().T,2)<=1/b+1e-12
        assert np.linalg.norm(C,2)<=1/math.sqrt(N*s)+1e-12
        assert abs(np.linalg.norm(D)**2-t)<3e-12
        q=np.linalg.norm(mx@mx.conj().T)**2
        assert math.sqrt(q)<=t+2*math.sqrt(t/(N*s))+1/math.sqrt(N)+2e-9
        cross=np.linalg.svd(mx,compute_uv=False)[0]**2
        assert cross<=min(a,b)**2/N+1e-10
        counts[2]+=1

# Exact rational 41-adic plane normalizations, arithmetic envelope using sqrtN bounded below by 60.
for n in range(2,81):
    N=41**n
    for r in range(1,n):
        a,b=41**r,41**(n-r)
        for j in [-1,1]:
            cc=(Q(1,a)+j*Q(1,b))**2/(1+j*Q(1,N));bb=1+j*Q(1,N)-cc
            assert bb>Q(99,100) and cc<Q(3,1000)
        if a!=b:assert Q(min(a,b)**2,N)<=Q(1,41)
        counts[3]+=1
for s in [Q(i,300) for i in range(100,301)]:
    t=1-s
    for R in [60,80,120,1000]:
        # p+q envelope after sqrt q <= t+5/R; compare using exact turns.
        assert s+(t+Q(5,R))**2<=1-t/6+Q(25,R**2)
print('PASS direct swap/cross/plane conjugation',counts[0],'arbitrary complex coefficient tests',counts[1],'crossed Choi marginal/operator bounds',counts[2],'exact tower parity/unequal-rank fixtures',counts[3])
print('Finite algebra and matrix guard; no full native eigen-section or asymptotic approximation simulated')
