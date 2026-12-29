#!/usr/bin/env python3
"""Independent bare quantum channel/discrete frame controls plus arithmetic cone tests.
The native nonlinear Fourier integral estimate is checked by proof, not by these finite examples.
"""
if not __debug__:raise RuntimeError('Assertions disabled')
from collections import Counter
import itertools, json, math
import numpy as np
rng=np.random.default_rng(625915)
c=Counter()
def ck(v,name):
    if not v:raise ArithmeticError(name)
    c[name]+=1
def mul(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
C=(3,4,2,3); dirs=[(x,y) for x in range(7) for y in range(7) if math.gcd(x,y)==1]
for k in range(1,6):
    for seq in itertools.product((C,(5,2,2,1),(2,1,1,1)),repeat=k):
        A=(1,0,0,1)
        for t in seq:A=mul(t,A)
        a,b,d,e=A
        for x,y in dirs:
            for u,v in dirs:
                jac=u*(a*x+b*y)+v*(d*x+e*y)
                ck(1<=jac<=sum(A)*(x+y)*(u+v),"exact_cover_cone")
for N in (3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45):
    x=np.arange(N);xx,yy=np.meshgrid(x,x,indexing='ij');z=np.exp(2j*np.pi*x/N)
    F=z[(-xx*yy)%N]/math.sqrt(N)
    M=z[(-pow(8,-1,N)*(3*xx*xx-2*xx*yy+3*yy*yy))%N]/math.sqrt(N)
    A=(1,0,0,1); Y=np.eye(N); I=np.eye(N); bases=(I,F); allB=np.hstack(bases)
    for m in range(1,7):
        A=mul(C,A);a,b,c0,d=A
        wi=int(rng.integers(N)); wj=int(rng.integers(N))
        W=z[(wj*(x+pow(2,-1,N)*wi))%N,None]*np.roll(I,wi,axis=1)
        Y=W@M@Y
        for i,j,entry in ((0,0,b),(0,1,d),(1,0,a),(1,1,c0)):
            T=bases[j].conj().T@Y@bases[i]
            w=abs(T)**2*N
            gd=math.gcd(entry,N)
            ck(np.max(np.minimum(w,abs(w-gd)))<4e-9 and abs(w.max()-gd)<4e-9,"exact_gauss_support_four_bases")
        if m<=3:
            K=int(math.sqrt(N)/2);Tmax=np.max(abs(allB.conj().T@Y@allB))
            for rr in range(1,max(K,1)+1):
                for ss in range(1,max(K,1)+1):
                    E,G=[allB[:,rng.choice(2*N,r,replace=False)] for r in (rr,ss)]
                    ve,vev=np.linalg.eigh(E.conj().T@E);vg,vgv=np.linalg.eigh(G.conj().T@G)
                    Je=(E@vev/np.sqrt(ve))@vev.conj().T;Jg=(G@vgv/np.sqrt(vg))@vgv.conj().T
                    top=np.linalg.svd(Je.conj().T@Y@Jg,compute_uv=False)[0]
                    upper=Tmax*math.sqrt(rr*ss/((1-rr/math.sqrt(N))*(1-ss/math.sqrt(N))))
                    ck(top<=upper+5e-9,"all_coherent_sparse_subspaces")
# Fourier self-duality of the discrete periodized (unshifted) Gaussian as declared.
for n in (*range(3,43,2),101,203):
    x=np.arange(n);x=(x+n//2)%n-n//2
    g=sum(np.exp(-math.pi*(x+l*n)**2/n) for l in range(-9,10));g/=np.linalg.norm(g)
    ck(np.linalg.norm(np.fft.fft(g,norm='ortho')-g)<7e-13,"gaussian_fourier_equality")
# Arc-information statement with genuinely joint / non-product mixed state.
for r in (2,3,4,6):
    for d in (1,2,3,5):
        h=r*d
        A=rng.normal(size=(h,h))+1j*rng.normal(size=(h,h));st=A@A.conj().T;st/=st.trace()
        B=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)); B=(B+B.conj().T)/2
        out=np.einsum('ij,jxiy->xy',B,st.reshape(r,d,r,d))
        ck(np.sum(abs(np.linalg.eigvalsh(out)))<=np.max(abs(np.linalg.eigvalsh(B)))+1e-10,"operator_valued_measurement_bound")
print(json.dumps({"checks":dict(sorted(c.items())),"status":"PASS"},sort_keys=True))
