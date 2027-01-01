if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import hashlib, json, numpy as np
R=np.random.default_rng(413192)
proof=Path(__file__).resolve().parents[2]/'generic_signed/out/native_full_weak_law_from_one_raw_exterior_and_supercritical_positive_aperture_erasure.md';sha='abe71f74b936054a38f59eb15bbad32ae9f3d151feaa2171652a5f5c4a10052b';assert hashlib.sha256(proof.read_bytes()).hexdigest()==sha

def tn(A):return float(np.linalg.svd(A,compute_uv=False).sum())
def ptr(A,n):return np.trace(A.reshape(n,n,n,n),axis1=1,axis2=3)
def unit(n):return np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]
def f(theta,a,n):return 1/(1+(a*n)**2*np.sin(theta/2)**2)
def calc(W,a,n,phi):
    z=np.exp(1j*phi)*W;return np.linalg.inv(np.eye(n*n)+(a*n)**2/2*(np.eye(n*n)-(z+z.conj().T)/2))
def recover(C,a,n,phi):
    m=len(C);A=np.eye(m)-C;H=A@np.linalg.solve(A+A.conj().T,A.conj().T);T=-np.linalg.solve(A,A.conj().T);Z=np.linalg.inv(T)
    f1=f(phi,a,n);den=np.eye(m)+(a*n)**2/2*(np.eye(m)-(np.exp(1j*phi)*Z+np.exp(-1j*phi)*T)/2)
    return f1*np.eye(m)+H@(np.linalg.inv(den)-f1*np.eye(m))
majorants=0
for n in (41,1681,68921):
    for a in (.001,.02,.1,.7,2.):
        for M in (1,2,4,8,15,31):
            theta=np.r_[np.linspace(-np.pi,np.pi,8192),0,1/M,-1/M,2*np.pi/M,-2*np.pi/M];z=np.exp(1j*theta);Fm=abs(sum(z**j for j in range(M)))**2/M
            rhs=np.pi**2/(4*M)*Fm+np.pi**2*M*M/(a*a*n*n);assert np.all(f(theta,a,n)<=rhs+1e-10);majorants+=len(theta)

bound=cs=erasure=raw=rank=adverse=factor=0;worst=0.;rankmax=0
for n in (3,4,5,7):
    for it in range(7):
        U=unit(n);W=np.kron(U,U.conj());Qix=[i*n+j for i in range(n) for j in range(n) if i!=j]
        D=R.uniform(0,1,size=n*n);D[it%n]=0;D[(it+1)%n]=1;J=np.diag(np.sqrt(1-D));P=np.eye(n*n)-J;d=float(np.sum(D))
        X=unit(n)@np.diag(R.uniform(0,1,n))@unit(n);Xp=np.kron(X,np.eye(n));PX=Xp@P@Xp.conj().T
        M=3;d_m=[max(abs(np.diag(np.linalg.matrix_power(U,m)))) for m in range(1,M)]
        for m in (1,2,3):
            Um=np.linalg.matrix_power(U,m);lhs=np.trace(PX@np.linalg.matrix_power(W,m));G=X.conj().T@Um@X
            rhs=sum(P[x*n+y,x*n+y]*G[x,x]*np.conj(Um[y,y]) for x in range(n) for y in range(n))
            assert abs(lhs-rhs)<1e-10;factor+=1
        for a in (.01,.1,.7,2.1):
            phi=float(R.uniform(-np.pi,np.pi));B=calc(W,a,n,phi);pweight=np.trace(P@B).real;xweight=np.trace(PX@B).real
            cap=d*(np.pi**2/(4*M)*(1+2*sum(d_m))+np.pi**2*M*M/(a*a*n*n))
            assert pweight<=cap+1e-10 and xweight<=cap+1e-10;bound+=1
            test=abs(np.trace(Xp@P@B));assert test<=np.sqrt(pweight*xweight)+1e-10;cs+=1
            loss=tn(ptr(B-J@B@J,n));assert loss<=3*cap+1e-10;erasure+=1
            C=W[np.ix_(Qix,Qix)];Bq=recover(C,a,n,phi)
            err=np.max(abs(Bq-B[np.ix_(Qix,Qix)]));assert err<1e-7;worst=max(worst,float(err));raw+=1
            naive=np.linalg.inv(np.eye(len(Qix))+(a*n)**2/2*(np.eye(len(Qix))-(np.exp(1j*phi)*C+np.exp(-1j*phi)*C.conj().T)/2))
            adverse+=int(np.max(abs(naive-Bq))>1e-5)
for n in (3,4,5,6):
    N=n*n;Qix=[i*n+j for i in range(n) for j in range(n) if i!=j];m=len(Qix)
    for it in range(9):
        V=unit(N);theta=np.r_[np.zeros(n),R.uniform(.15,2.9,size=m)];U=(V*np.exp(1j*theta))@V.conj().T
        j=int(R.integers(n,N));delta=float(R.uniform(.02,.12));theta2=theta.copy();theta2[j]+=delta;Up=(V*np.exp(1j*theta2))@V.conj().T
        C=U[np.ix_(Qix,Qix)];Cp=Up[np.ix_(Qix,Qix)];r=np.linalg.matrix_rank(C-Cp,tol=1e-8);assert r==1
        for a in (.1,.6,1.8):
            phi=R.uniform(-np.pi,np.pi);B=recover(C,a,n,phi);Bp=recover(Cp,a,n,phi)
            assert max(np.linalg.eigvalsh((B+B.conj().T)/2))<=1+1e-7 and min(np.linalg.eigvalsh((B+B.conj().T)/2))>=-1e-7
            rr=np.linalg.matrix_rank(B-Bp,tol=1e-7);assert rr<=8*r;rankmax=max(rankmax,rr);rank+=1
            assert tn(B-Bp)<=8*r+1e-6
out=dict(proof_sha256=sha,global_fejer_scalar_controls=majorants,exact_physical_tensor_trace_controls=factor,transported_soft_aperture_caps=bound,trace_dual_hs_controls=cs,postcalculus_erasure_controls=erasure,raw_exterior_exact_reconstruction_controls=raw,max_raw_reconstruction_error=worst,compatible_primitive_rank_controls=rank,max_observed_output_rank=int(rankmax),naive_precompression_adverse_controls=adverse,scope='independent general finite unitary controls; native log estimate from proved short-power source, asymptotic weak law open')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
