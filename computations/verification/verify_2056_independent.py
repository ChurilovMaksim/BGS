#!/usr/bin/env python3
"""Independent finite controls for mixed-state relative chord laws,
cutoff positivity, cotangent inverse cancellation, and exact binary closure.
No large native gap is inferred by finite tests.
"""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math
from fractions import Fraction
from itertools import product
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
def main():
    rng=np.random.default_rng(2056)
    def rcomplex(*shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
    def raw(N,u):
        a,b=u;h=pow(2,-1,N)
        M=np.zeros((N,N),complex)
        x=np.arange(N);M[x,(x+a)%N]=np.exp(2j*np.pi*((b*(x+h*a))%N)/N)
        return M*((-1)**(a*b))
    def trnorm(H):return np.sum(np.abs(np.linalg.eigvalsh((H+H.conj().T)/2)))
    reld=0; strip=0
    for N in (3,5,9):
        labs=list(product(range(-(N//2),N//2+1),repeat=2))
        E=np.column_stack([raw(N,u).reshape(-1)/np.sqrt(N) for u in labs])
        assert np.max(np.abs(E.conj().T@E-np.eye(N*N)))<1e-12
        B=rcomplex(N*N,4);rho=B@B.conj().T;rho/=rho.trace()
        assert np.max(np.abs(rho-np.diag(rho.diagonal())))>1e-3
        for v in labs[:min(20,len(labs))]:
            W=raw(N,v);D=E.conj().T@np.kron(W,W.conj())@E
            d=np.exp(2j*np.pi*np.array([(v[0]*u[1]-v[1]*u[0])%N for u in labs])/N)
            assert np.max(np.abs(D-np.diag(d)))<2e-12,(N,v)
            assert abs(np.trace(rho@D)-np.dot(rho.diagonal(),d))<2e-12
            reld+=1
        # In r=2 representation ordered outgoing 1,2 then incoming 1,2,
        # insertion of a normalized identity produces exactly one matching.
        for a,b in product(range(2),repeat=2):
            ins=np.zeros((N,)*4,complex)
            match=np.zeros_like(ins)
            for ix in product(range(N),repeat=4):
                if ix[a]==ix[2+b] and ix[1-a]==ix[2+1-b]:
                    ins[ix]=1/N
                if (ix[0]==ix[2] and ix[1]==ix[3]) if a==b else (ix[0]==ix[3] and ix[1]==ix[2]):
                    match[ix]=1/N
            assert np.array_equal(ins,match) and abs(np.linalg.norm(ins)-1)<1e-12
            strip+=1
    reduced=0
    for d,e in ((3,2),(4,5),(9,3)):
        for _ in range(50):
            X=rcomplex(d,e);X/=np.linalg.norm(X)
            H=rcomplex(d,e);Y=X+0.02*H;Y/=np.linalg.norm(Y)
            Y*=np.exp(2j*np.pi*rng.random())
            v=np.vdot(X,Y);full=2*np.sqrt(max(0,1-abs(v)**2))
            assert trnorm(X@X.conj().T-Y@Y.conj().T)<=full+2e-14
            assert full<=2*np.linalg.norm(X-Y*np.exp(-1j*np.angle(v)))+2e-14
            reduced+=1
    # A positive smooth angular symbol f* f. Use a simple logarithmic cutoff and
    # exact finite shift multiplication; test arbitrary mixed coherences as well.
    angular=[]
    for N,R,S in ((97,5,9),(193,10,18),(385,20,36)):
        axis=np.arange(-(N//2),N//2+1);w0,w1=np.meshgrid(axis,axis,indexing='ij')
        rad=np.maximum(np.hypot(w0,w1),1);u=w0/rad;v=w1/rad
        t=min(math.log(R),math.log(N/S))/3
        def smoothstep(x):
            y=np.clip(x+1,0,1);return y*y*(3-2*y)
        b=smoothstep((np.log(rad)-math.log(R))/t)*smoothstep((math.log(S)-np.log(rad))/t)
        chi=b*b
        z={(0,0):0.7+0.15*u,(1,0):0.4+0.21j*v,(0,1):0.23*u-0.18j*v}
        prodc={}
        for l,a in z.items():
            for m,c in z.items():
                k=(m[0]-l[0],m[1]-l[1]);prodc[k]=prodc.get(k,0)+np.conj(a)*c
        ix=np.arange(N*N).reshape(N,N)
        def quant(c):
            return sum((sparse.csr_matrix((np.broadcast_to(zv,(N,N)).reshape(-1),
                       (ix.reshape(-1),np.roll(np.roll(ix,k[0],axis=0),k[1],axis=1).reshape(-1))),shape=(N*N,N*N))
                       for k,zv in c.items()),sparse.csr_matrix((N*N,N*N),dtype=complex))
        F=quant({k:b*a for k,a in z.items()});A=quant({k:chi*a for k,a in prodc.items()})
        D=(F.getH()@F-A)
        row=np.max(np.asarray(np.abs(D).sum(axis=1)))
        col=np.max(np.asarray(np.abs(D).sum(axis=0)))
        bound=np.sqrt(row*col)
        assert bound<2 and np.isfinite(bound)
        X=rcomplex(N*N,3);X/=np.linalg.norm(X);expect=np.vdot(X,A@X)
        assert expect.real>=-bound-1e-12
        assert abs(expect-np.vdot(X,F.getH()@(F@X)))<=bound+1e-12
        angular.append(float(bound))
    assert angular[-1]<angular[0]
    cot=0
    J=np.array([[0.,-1.],[1.,0.]])
    for _ in range(400):
        t,k=rng.normal(size=2)
        A=np.array([[1.,t],[0.,1.]])@np.array([[1.,0.],[k,1.]])
        u=rng.normal(size=2);u/=np.linalg.norm(u)
        B=np.linalg.inv(A).T;z=B@u;l=np.log(np.linalg.norm(z));z/=np.linalg.norm(z)
        assert np.max(np.abs(B-J@A@J.T))<1e-12
        assert abs(l+np.log(np.linalg.norm(A.T@z)))<1e-12
        assert abs(l-np.log(np.linalg.norm(A@J.T@u)))<1e-12
        cot+=1
    # Closure recurrence and normalization with actual trace-6 det-one C,
    # primitive v=(0,1), odd composite denominator and seam offsets.
    def C(z,N):return ((3*z[0]+4*z[1])%N,(2*z[0]+3*z[1])%N)
    def step(a,b,N):x,y=C(a,N);return (x,(y+b)%N)
    N=9;K=3;h=N//K;offset=[h-1,1,1];d=len(offset)
    allchoices=list(product(range(K),(0,1)))
    paths=[]
    for marks in product(allchoices,repeat=d):
        a=(0,0);f=1+0j
        for j,(u,bit) in enumerate(marks):
            a=step(a,offset[j]+h*u+bit,N)
            f*=np.exp(2j*np.pi*(u+2*bit+j)/7)
        paths.append((a,f))
    D=len(paths);targets=set(a for a,f in paths)
    chars=list(product(range(N),repeat=2));closure=0
    for y in targets:
        selected=[f for a,f in paths if a==y]
        exact=sum(selected)/len(selected);p=Fraction(len(selected),D)
        numerator=0+0j
        for l in chars:
            contribution=sum(f*np.exp(2j*np.pi*((l[0]*(a[0]-y[0])+l[1]*(a[1]-y[1]))%N)/N) for a,f in paths)/D
            numerator+=contribution/N**2
        assert abs(numerator/float(p)-exact)<2e-12
        closure+=1
    counts={}
    for N,K in ((9,3),(15,3),(21,7),(9,9)):
        h=N//K;dist={(0,0):1}
        d=320
        for j in range(d):
            new={}
            b=(h-1 if j%2==0 else 0)
            for a,w in dist.items():
                for u,bit in product(range(K),(0,1)):
                    q=step(a,b+h*u+bit,N);new[q]=new.get(q,0)+w
            dist=new
        den=(2*K)**d
        assert sum(dist.values())==den and len(dist)==N*N
        err=max(abs(Fraction(N*N*w,den)-1) for w in dist.values())
        print("exact closure",N,K,"relative",float(err));assert err<Fraction(1,100000)
        if h==1:assert err==0
        counts[N,K]=float(err)
    print('PASS mixed chord basis tests',reld,'pair stripping',strip,'partial trace defects',reduced,'angular operator norm bounds',angular,'cotangent inverses',cot,'exact Fourier-normalized closure targets',closure,'long exact closure errors',counts)

if __name__ == "__main__":
    main()
