if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from itertools import product, combinations
from fractions import Fraction as F
import hashlib, json, numpy as np
R=np.random.default_rng(413865)
base=Path(__file__).resolve().parents[2]
proofs={'generic_signed/out/positive_raw_exterior_transfer_for_every_contraction_rank_surgery.md':'da2320af6a5991022b0ba87ddadb18b0d4c4e9fda1e566561a21444cfeadaaff','root_bott/native_third_clock_rank_two_pure_state_exception_classification.md':'94f76d0b5a5d1007d840ca4b0759ca816311dda153ad6e1cb6a26025009dead5'}
for src,sha in proofs.items():assert hashlib.sha256((base/src).read_bytes()).hexdigest()==sha

def unit(n):return np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]
def hsqrt(A):
    z,V=np.linalg.eigh((A+A.conj().T)/2);assert min(z)>-1e-8;return (V*np.sqrt(np.maximum(0,z)))@V.conj().T
def fn(Z,a,N,phi):
    n=len(Z);return np.linalg.inv(np.eye(n)+(a*N)**2/2*(np.eye(n)-(np.exp(1j*phi)*Z+np.exp(-1j*phi)*np.linalg.inv(Z))/2))
def rec(C,a,N,phi):
    n=len(C);A=np.eye(n)-C;H=A@np.linalg.solve(A+A.conj().T,A.conj().T);T=-np.linalg.solve(A,A.conj().T);Z=np.linalg.inv(T);f1=1/(1+(a*N)**2*np.sin(phi/2)**2)
    return f1*np.eye(n)+H@(fn(Z,a,N,phi)-f1*np.eye(n)),H,T
def tn(A):return np.linalg.svd(A,compute_uv=False).sum()
core=dil=rank=radial=comp=normadv=0;worst=0.
for n in (2,3,5,8,11):
    for _ in range(10):
        U,V=unit(n),unit(n);C=U@np.diag(R.uniform(0,.98,n))@V.conj().T
        a=float(R.uniform(.1,2));phi=float(R.uniform(-3,3));N=11
        B,H,T=rec(C,a,N,phi);J=hsqrt(H);W=J@np.linalg.inv(T)@np.linalg.inv(J)
        assert np.linalg.norm(W.conj().T@W-np.eye(n))<1e-9 and max(np.linalg.eigvalsh(H))<=1+1e-9
        assert min(np.linalg.eigvalsh((B+B.conj().T)/2))>=-1e-9 and max(np.linalg.eigvalsh((B+B.conj().T)/2))<=1+1e-9;core+=1
        Fm=np.vstack((np.eye(n),hsqrt(np.linalg.inv(H)-np.eye(n))));A=np.eye(n)-C;Wd=np.eye(2*n)-Fm@A@Fm.conj().T
        assert np.linalg.norm(Wd.conj().T@Wd-np.eye(2*n))<1e-8 and np.max(abs(Wd[:n,:n]-C))<1e-10
        err=np.max(abs(fn(Wd,a,N,phi)[:n,:n]-B));assert err<1e-8;worst=max(worst,float(err));dil+=1
        # Rank-one perturbation staying inside strict contraction ball.
        z=R.normal(size=n)+1j*R.normal(size=n);w=R.normal(size=n)+1j*R.normal(size=n);z/=np.linalg.norm(z);w/=np.linalg.norm(w)
        Cp=C+((1-np.linalg.svd(C,compute_uv=False)[0])/3)*np.outer(z,w.conj())
        Bp,_,_=rec(Cp,a,N,phi);assert np.linalg.matrix_rank(Bp-B,tol=1e-7)<=8 and tn(Bp-B)<=8+1e-8;rank+=1
        k=int(R.integers(1,n));Jc=unit(n)[:,:n-k];Bc,_,_=rec(Jc.conj().T@C@Jc,a,N,phi);assert tn(B-Jc@Bc@Jc.conj().T)<=17*k+1e-8;comp+=1
        # Fixed eigenvalue 1 exact radial extension on a nontrivial block.
        k=max(1,n//2);C0=C[k:,k:];S=unit(n);Cf=S@np.block([[np.eye(k),np.zeros((k,n-k))],[np.zeros((n-k,k)),C0]])@S.conj().T
        B0,_,_=rec(C0,a,N,phi);f1=1/(1+(a*N)**2*np.sin(phi/2)**2);Bf=S@np.block([[f1*np.eye(k),np.zeros((k,n-k))],[np.zeros((n-k,k)),B0]])@S.conj().T
        for eps in (1e-5,1e-7):
            Be,_,_=rec((1-eps)*Cf,a,N,phi);assert np.linalg.norm(Be-Bf,'fro')<200*eps;radial+=1
B=np.array([[.5,.25],[0,.5]]);H=B@np.linalg.inv(B+B.T)@B.T;assert np.max(abs(H-np.array([[4/15,1/15],[1/15,4/15]])))<1e-14
for N in (10,100,1000,100000):
    B0,H0,T0=rec(np.eye(2)-B,.7,N,0.);B1,H1,T1=rec(.5*np.eye(2),.7,N,0.)
    for e in (.1,.01,1e-5,1e-50):
        D=np.diag([1,e]);A=D@B@D;A0=D@(.5*np.eye(2))@D;assert abs(np.linalg.norm(A-A0,2)-e/4)<1e-14
        # Congruence avoids unstable tiny-e inversion while retaining exact identity.
        delta=D@(B0-B1)@D;assert abs(delta[0,0]-(B0-B1)[0,0])<1e-14
        if N>=10000:assert abs(delta[0,0]+1/60)<1e-6
        normadv+=1

# Independent exact rank-two classification on integer matrices with all tested
# principal triangle products unequal and all cross minors full rank.
p=1000003
def rankmod(A):
    A=np.array(A,dtype=np.int64)%p;n,m=A.shape;r=0
    for j in range(m):
        i=next((k for k in range(r,n) if A[k,j]),None)
        if i is None:continue
        A[[r,i]]=A[[i,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        for k in range(r+1,n):
            if A[k,j]:A[k]=(A[k]-A[k,j]*A[r])%p
        r+=1
        if r==n:break
    return r
r2=tri=planes=0
for n in range(3,8):
    while True:
        B=R.integers(1,100,size=(n,n),dtype=np.int64)
        if rankmod(B)!=n:continue
        if not all(int(B[i,j]*B[j,k]*B[k,i]-B[i,k]*B[k,j]*B[j,i])%p for i,j,k in combinations(range(n),3)):continue
        good=True
        for mask in product((0,1),repeat=n):
            I=[i for i in range(n) if mask[i]];J=[i for i in range(n) if not mask[i]]
            if I and J and (rankmod(B[np.ix_(I,J)])!=min(len(I),len(J)) or rankmod(B[np.ix_(J,I)])!=min(len(I),len(J))):good=False;break
        if good:break
    for h in product((0,1,2),repeat=n):
        h=np.array(h);comm=(h[:,None]-h[None,:])*B;r=rankmod(comm);u=np.unique(h)
        if len(u)==1:assert r==0
        elif len(u)==2:
            j=int(np.sum(h==u[0]));assert r==2*min(j,n-j);assert (r==2)==(min(j,n-j)==1)
        else:
            i,j,k=[int(np.flatnonzero(h==v)[0]) for v in u];assert rankmod(comm[np.ix_((i,j,k),(i,j,k))])==3 and r>=3;tri+=1
        r2+=1
    U=unit(n)
    for i in range(n):
        x=np.eye(n)[:,i];y=U.conj().T@x;C=np.outer(y,y.conj())-np.outer(x,x.conj());z,V=np.linalg.eigh(C);plus=V[:,-1];minus=V[:,0]
        for th in (.15,.45,.8):
            v=np.cos(th)*plus+np.sin(th)*minus;w=np.sin(th)*plus+np.cos(th)*minus;D=np.outer(v,v.conj())-np.outer(w,w.conj())
            assert np.linalg.norm(D-np.cos(2*th)/z[-1]*C)<1e-10 and np.linalg.matrix_rank(np.c_[x,y,v,w],tol=1e-8)==2;planes+=1
out=dict(proofs=proofs,all_contraction_core_controls=core,stationary_dilation_controls=dil,max_dilation_calculus_error=worst,rank_one_controls=rank,fixed_sector_radial_controls=radial,raw_codimension_controls=comp,norm_discontinuity_controls=normadv,exact_rank_two_potential_controls=r2,exact_three_value_minor_controls=tri,pure_plane_exception_controls=planes,scope='independent finite controls; actual source triangles and rank3 kernel external')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
