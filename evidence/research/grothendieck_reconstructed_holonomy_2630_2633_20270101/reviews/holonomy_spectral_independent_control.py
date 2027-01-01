"""Finite two-gauge check of the abelian endomorphism-section identity and true triangular weights.
This finite comparison does not have the continuum hyperbolic normalization of the W atom theorem."""
import numpy as np, itertools, json
if not __debug__: raise SystemExit('refuse optimized assertions')
r=np.random.default_rng(1005279);counts={}
def add(s,n=1):counts[s]=counts.get(s,0)+n
def st(X):return X.conj().swapaxes(-1,-2)
def U(n):return np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0]
for p in (3,5,7,11):
 d=3;x=np.arange(p)
 a=np.array([U(d) for _ in x]);b=np.array([U(d) for _ in x])
 h,k=U(d),U(d)
 H0=h@np.diag(np.exp(2j*np.pi*np.array([0,1,2])/p))@st(h)
 K0=k@np.diag(np.exp(2j*np.pi*np.array([1,0,2])/p))@st(k)
 test=np.array([U(d) for _ in x]);I=np.repeat(np.eye(d)[None,:,:],p,axis=0)
 def act(z,M):
    i,j=z;s=(i+j)%p;rot=(x+s)%p
    S=a@np.linalg.matrix_power(H0,s)@st(a[rot])
    T=b@np.linalg.matrix_power(K0,(i+2*j)%p)@st(b[rot])
    return S@M[rot]@st(T)
 group=list(itertools.product(x,x))
 H=dict((z,act(z,I)) for z in group)
 for z in group:
    for t in group:
        zz=tuple((u+v)%p for u,v in zip(z,t))
        assert np.allclose(act(t,act(z,test)),act(zz,test),rtol=0,atol=2e-12)
        add('noncommuting_gauge_abelian_section_pairs')
 chi=np.array([np.trace(H[z],axis1=1,axis2=2).mean()/d for z in group]).reshape(p,p)
 ms=np.fft.fft2(chi)/(p*p)
 assert np.max(abs(ms.imag))<1e-12 and min(ms.real.ravel())>-1e-12 and abs(ms.sum()-1)<1e-12
 assert abs(ms[0,0].real-sum(np.linalg.norm(i)**2 for i in sum(H.values())/(p*p))/(p*d))<1e-12
 for _ in range(10):
    pv=r.random((p,p))**3;pv/=pv.sum()
    avg=sum(pv[z]*H[z] for z in group)
    lhs=np.linalg.norm(avg)**2/p
    coeff=np.fft.ifft2(pv)*p*p
    assert abs(lhs-d*np.sum(ms.real*abs(coeff)**2))<1e-11
    nud=np.fft.ifft2(abs(np.fft.fft2(pv))**2).real
    assert min(nud.ravel())>-1e-12 and abs(lhs-d*np.sum(nud*chi))<1e-11
    add('positive_measure_and_triangular_law_checks')
for a in range(-73,74):
 for b in range(-73,74):
    if a or b:
        assert abs(b*b-2*a*a)>=1;add('exact_native_quadratic_gap_nonzero_differences')
print(json.dumps(dict(status='PASS',counts=counts),sort_keys=True,indent=2))
