"""Independent finite Wick, same-field spectral trace and divided-difference checks, no project imports."""
import itertools, json, math
import numpy as np
from scipy.linalg import schur
rng=np.random.default_rng(99862041)
def pairing(k):
    if not k: yield []; return
    a=k[0]
    for i,b in enumerate(k[1:]):
        rest=k[1:i+1]+k[i+2:]
        for v in pairing(rest): yield [(a,b)]+v
def crossing(ch):
    return [(u,v) for u,(a,b) in enumerate(ch) for v,(c,d) in enumerate(ch) if a<c<b<d]
def frame(n):
    w=np.exp(2j*np.pi/n); inv2=pow(2,-1,n); x=np.arange(n)
    g=sum(np.exp(-np.pi*(x+j*n)**2/n) for j in range(-8,9));g/=np.linalg.norm(g)
    ds=list(itertools.product(range(n),repeat=2)); W=[]; q=[]
    for a,b in ds:
        V=np.roll(np.eye(n,dtype=complex),a,axis=0)*np.exp(2j*np.pi*((b*x+a*b*inv2)%n)/n)
        W.append(V);q.append(abs(np.vdot(g,V@g))**4 if a or b else 0.)
    W=np.array(W);q=np.array(q); B=[]
    for i,(a,b) in enumerate(ds):
        if i==0 or i>((-a)%n)*n+(-b)%n:continue
        X=W[i]*math.sqrt(q[i]/(2*n))
        B.extend([X+X.conj().T,(X-X.conj().T)/1j])
    return np.array(ds),W,q,np.array(B)
def trace(A):return np.trace(A)/A.shape[-1]
cnt=dict(real_wick_pairings=0,symplectic_wick_pairings=0,sampled_oriented_words=0,wrong_orientations_detected=0,
         chord_formula_moments=0,spectral_Fourier=0,static_nested=0,incorrect_refresh_detected=0,normalized_chord=0,arbitrarily_tiny_Dh=0)
err=dict(real_wick=0.,word_phases=0.,cross_spectrum=0.,nested=0.,chord=0.,tiny=0.)
moment={}
for n in (3,5):
 ds,W,q,B=frame(n)
 u=ds[:,1,None]*ds[None,:,0]-ds[:,0,None]*ds[None,:,1]
 for k in (1,2,3):
    K=np.indices((len(B),)*k).reshape(k,-1);L=np.indices((len(W),)*k).reshape(k,-1)
    weights=np.prod(q[L]/n,axis=0)
    for ch in pairing(list(range(2*k))):
        seq={i:a for a,h in enumerate(ch) for i in h}
        X=B[K[seq[0]]].copy()
        for j in range(1,2*k):X=X@B[K[seq[j]]]
        mreal=(np.trace(X,axis1=-2,axis2=-1).sum()/n).real
        phase=np.zeros(L.shape[1],dtype=int)
        for a,b in crossing(ch):phase+=u[L[a],L[b]]
        z=np.sum(weights*np.exp(2j*np.pi*(phase%n)/n))
        e=abs(mreal-z);err['real_wick']=max(err['real_wick'],e);assert e<2e-12
        cnt['real_wick_pairings']+=1;cnt['symplectic_wick_pairings']+=1
 for k in (2,3,4,5):
    cs=list(pairing(list(range(2*k))))
    for rep in range(130):
        ch=cs[rng.integers(len(cs))];L=rng.integers(1,n*n,k);seq={}
        for i,(a,b) in enumerate(ch):seq[a]=W[L[i]];seq[b]=W[L[i]].conj().T
        X=np.eye(n,dtype=complex)
        for j in range(2*k):X=X@seq[j]
        p=sum(u[L[a],L[b]] for a,b in crossing(ch));z=np.exp(2j*np.pi*(p%n)/n)
        e=np.linalg.norm(X-np.eye(n)*z);err['word_phases']=max(err['word_phases'],e);assert e<2e-12
        cnt['sampled_oriented_words']+=1
        if crossing(ch):
            a,b=crossing(ch)[0];bad=np.exp(2j*np.pi*((p-2*u[L[a],L[b]])%n)/n)
            cnt['wrong_orientations_detected']+=int(abs(bad-z)>1e-6)
for k in range(1,6):
    v=0
    for ch in pairing(list(range(2*k))):
        D=np.zeros((k,k))
        for a,b in crossing(ch):D[a,b]=1;D[b,a]=-1
        m2=int(round(np.linalg.det(2*np.eye(k)+D)))
        v+=1/m2;cnt['chord_formula_moments']+=1
    moment[2*k]=v
assert abs(moment[2]-.5)<1e-13 and abs(moment[4]-.7)<1e-13
def md(H,u):
 e,Z=np.linalg.eigh(H);return (Z*np.exp(1j*u*e))@Z.conj().T
def Dh(H,u):
 e,Z=np.linalg.eigh(H);return (Z*(e*np.exp(1j*u*e/2)*np.sinc(u*e/2/np.pi)))@Z.conj().T
def eig(U):
 T,A=schur(U,output='complex');return np.diag(T),A
def power(U,m):return np.linalg.matrix_power(U,m)
def cat(n):
 x=np.arange(n);v=(3*x[:,None]**2-2*x[:,None]*x+3*x**2)*pow(8,-1,n)
 return np.exp(2j*np.pi*(v%n)/n)/np.sqrt(n)
for n in [5,9,13,17,41]:
 ds,W,q,B=frame(n);U=cat(n)
 H=np.einsum('a,aij->ij',rng.normal(size=len(B)),B);assert np.linalg.norm(H-H.conj().T)<1e-13
 t=.37;V=md(H,t)@U;e0,F=eig(V)
 for h in [-.63,.18,.003,.000001,1.e-30]:
    s=t+h;Vs=md(H,s)@U;e1,E=eig(Vs)
    phases=e1[:,None]*e0[None,:].conj(); wgt=abs(E.conj().T@F)**2/n
    DD=Dh(H,h); din=H
    for m in [0,1,2,3,5]:
        src=power(Vs,m)@power(V.conj().T,m);z=trace(src);zp=np.sum(wgt*phases**m)
        e=abs(z-zp);err['cross_spectrum']=max(err['cross_spectrum'],e);assert e<3e-13;cnt['spectral_Fourier']+=1
        L=np.eye(n,dtype=complex);R=L.copy();Vstatic=L.copy()
        for j in range(m):
            hu=power(U,j)@H@power(U.conj().T,j)
            L=L@md(hu,s);R=md(hu,-t)@R
            # Adverse different field at different dates, not the same physical experiment
            Hfresh=np.einsum('a,aij->ij',rng.normal(size=len(B)),B) if j>=1 else H
            Vstatic=Vstatic@md(power(U,j)@Hfresh@power(U.conj().T,j),s-t)
        e=abs(trace(L@R)-z);err['nested']=max(err['nested'],e);assert e<1e-12;cnt['static_nested']+=1
        if m>=2 and abs(h)>.01:cnt['incorrect_refresh_detected']+=int(abs(trace(Vstatic)-z)>1e-7)
        exact=trace(DD.conj().T@power(Vs,m)@DD@power(V.conj().T,m))
        if abs(h)>=1e-6:
            zc=np.sum(abs((e1[:,None]-e0[None,:])/h)**2*wgt*phases**m)
            ee=abs(zc-exact);err['chord']=max(err['chord'],ee);assert ee<2e-8;cnt['normalized_chord']+=1
        if abs(h)<1e-20:
            zz=trace(H@power(V,m)@H@power(V.conj().T,m))
            ee=abs(zz-exact);err['tiny']=max(err['tiny'],ee);assert ee<1e-12;cnt['arbitrarily_tiny_Dh']+=1
print(json.dumps({'status':'pass','counts':cnt,'max_errors':err,'gaussian_determinant_moments':moment,
    'scope':'Hermitian same-frame finite tests with actual Gaussian seed and bare cat comparators; not an asymptotic proof, independent fresh fields are used only as negative controls'},indent=2))
