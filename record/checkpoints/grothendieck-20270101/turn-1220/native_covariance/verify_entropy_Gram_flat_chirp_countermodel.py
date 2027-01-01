"""Finite two-sided flat chirp countermodel and exact projected Fourier Gram controls."""
if not __debug__:
    raise RuntimeError("refuse optimized mode")
import numpy as np,json
from pathlib import Path
rng=np.random.default_rng(2027)
def ef(x,m):return np.exp(2j*np.pi*x/m)
def fftunit(x):return np.fft.fftn(x)/x.size
def weyl(n,a,b):
    j=np.arange(n);W=np.zeros((n,n),complex)
    W[j,(j+a)%n]=(-1)**(a*b)*ef(b*(j+pow(2,-1,n)*a),n)
    return W
settings=[]
for N,M0,M1 in [(3,7,11),(5,11,13),(7,17,19)]:
    amps=[];row_gaps=[];center_norm_err=[]
    for M in (M0,M1):
        a=[i for i in range(M) if (4*i-1)%M][:N]
        f=[]
        gam,om=np.meshgrid(np.arange(M),np.arange(M),indexing='ij')
        for ai in a:
            z=ef(ai*gam*gam+gam*om+om*om,M)
            # N-dimensional extra anti CAZAC
            zz=z[:,:,None]*ef(np.arange(N)[None,None,:]**2,N)
            f.append(fftunit(zz))
            assert np.max(abs(abs(f[-1])-1/(M*np.sqrt(N))))<2e-14
            assert np.max(abs(z[0]-ef(np.arange(M)**2,M)))<2e-14
        Y=np.reshape(np.array(f),(N*M,M*N))
        # every center-row norm² = 1/M; same i,diff c zero; distinct i sqrt Gauss.
        Gram=Y@Y.conj().T
        normerr=float(np.max(abs(np.diag(Gram)-1/M)))
        off=Gram-np.diag(np.diag(Gram))
        ratio=float(np.max(abs(off))*M)
        row_gaps.append(ratio);center_norm_err.append(normerr)
        assert abs(ratio-1/np.sqrt(M))<3e-13
    # flat overlaps of all normalized Weyl coordinates with normalized rank-one |i><f_j|
    F=ef(np.arange(N)[:,None]*np.arange(N)[None,:],N)/np.sqrt(N)
    p=[]
    for i in range(N):
        for j in range(N):
            rank=np.zeros((N,N),complex);rank[i,:]=np.sqrt(N)*F[:,j].conj()
            p.append(np.array([np.trace(weyl(N,a,b).conj().T@rank)/N for a in range(N) for b in range(N)]))
    flat=float(np.max(abs(abs(np.array(p))-1/N)))
    orth=float(np.max(abs(np.array(p)@np.array(p).conj().T-np.eye(N*N))))
    assert max(flat,orth)<2e-13
    # anti subgroup alpha=gamma=0 makes both physical unitary halves scalar for all local omega,s
    E=N*N
    settings.append(dict(N=N,M0=M0,M1=M1,relative_center_pair_bound=max(row_gaps),flat_direction_error=flat,orth_error=orth,center_norm_error=max(center_norm_err),anti_E=E))
# Exact projected Gram formula in toy finite product group with normalized actual unitaries.
A=7;W=9;D=4
ell=np.empty((A,W,D*D),complex)
for ai in range(A):
    for wi in range(W):
        U,_=np.linalg.qr(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))
        ell[ai,wi]=U.ravel()/np.sqrt(D)
coeff=np.fft.fftn(ell,axes=(0,1))/(A*W)
v=[];vf=[];x=np.arange(A)[:,None];y=np.arange(W)[None,:]
for a in range(A):
    for b in range(W):
        shifted=coeff*ef(a*x,A)[:,:,None]*ef(b*y,W)[:,:,None]
        projected=np.repeat(np.mean(shifted,axis=0,keepdims=True),A,axis=0)
        v.append(np.sqrt(A)*projected.ravel())
        vf.append(np.roll(np.roll(ell,-a,axis=0),-b,axis=1)[0].ravel()/np.sqrt(W))
G=np.array(v).conj()@np.array(v).T
Gf=np.array(vf).conj()@np.array(vf).T
err=float(np.max(abs(G-Gf)))
assert err<2e-13
# fixed anti coset circulant spectrum.
G0=G[:W,:W];ev=np.sort(np.linalg.eigvalsh(G0))
fv=np.fft.fft(ell[0],axis=0)/W;evf=np.sort(W*np.sum(abs(fv)**2,axis=1))
spectralerr=float(np.max(abs(ev-evf)))
assert spectralerr<2e-13
out={'scope':'Finite abstract countermodel and exact Fourier algebra, not BGS model','chirps':settings,'projected_Gram_error':err,'anti_circulant_spectral_error':spectralerr,'status':'PASS'}
Path(__file__).with_name('entropy_Gram_flat_chirp_countermodel_finite.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
