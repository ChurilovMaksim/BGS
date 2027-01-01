"""Finite checks of global Fejer majorant, transported soft masks, partial-trace duality,
exact raw exterior reconstruction and compatible primitive rank. Generic fixtures and
moderate algebraic native-family specializations, not an asymptotic simulation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math, numpy as np
from collections import Counter, defaultdict


def pt(B,n):return np.trace(B.reshape(n,n,n,n),axis1=1,axis2=3)

def tnorm(X):return float(np.linalg.svd(X,compute_uv=False).sum())

def scalar_f(theta,a,N):return 1/(1+(a*N)**2*np.sin(theta/2)**2)

def fejer(theta,m):
    theta=np.asarray(theta);q=np.ones_like(theta)*m
    z=abs(theta)>1e-15;q[z]=(np.sin(m*theta[z]/2)**2)/(m*np.sin(theta[z]/2)**2)
    return q

def reconstruct(A,a,n,u):
    I=np.eye(len(A));H=A@np.linalg.solve(A+A.conj().T,A.conj().T);T=-np.linalg.solve(A,A.conj().T);Ti=np.linalg.inv(T)
    e=np.exp(2j*np.pi*u/n);g=1/scalar_f(2*np.pi*u/n,a,n)
    F=np.linalg.inv(I+(a*n)**2/2*(I-(e*Ti+e.conjugate()*T)/2))
    return I/g+H@(F-I/g)

def native_moderate(n,t):
    p=np.arange(n);x=p/n;h=pow(2,-1,n);ang=(-3-4j)/5
    rr=lambda q:(1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
    d=np.cos(14*np.pi*x)+rr(x)*(.1+.01*np.sin(2*np.pi*x))-.1
    A=np.diag(d.astype(complex));v=rr(((p+h)%n)/n)*ang/200
    for k in range(n):A[k,(k+1)%n]+=v[k];A[(k+1)%n,k]+=v[k].conjugate()
    u=p[:,None];v=p[None,:];M=np.exp(-2j*np.pi*((3*u*u-2*u*v+3*v*v)*pow(8,-1,n)%n)/n)/np.sqrt(n)
    a,R=np.linalg.eigh(A);return (R*np.exp(1j*t*a))@R.conj().T@M

def main():
    rng=np.random.default_rng(202701011712);counts=Counter();worst=defaultdict(float)
    def unit(n):
        Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return Q*(np.diag(R)/abs(np.diag(R)))
    def check(err,tag,tol=1e-8):
        err=float(err);worst[tag]=max(worst[tag],err);assert err<tol,(tag,err);counts[tag]+=1
    for N in (3,41,1681,41**4,41**8):
      for m in (1,2,5,17,51):
        for a in (.01,.3,1,7,100):
            theta=np.unique(np.r_[np.linspace(-np.pi,np.pi,401),0,1/m,-1/m,2*np.pi*np.arange(-m//2,m//2+1)/m]);theta=(theta+np.pi)%(2*np.pi)-np.pi
            y=scalar_f(theta,a,N);f=np.pi**2/(4*m)*fejer(theta,m)+np.pi**2*m*m/(a*a*N*N)
            assert np.all(y<=f+1e-10);counts['global_fejer_scalar_points']+=len(theta)
    for n in (3,4,5,7,9):
      for typ in (0,1):
        if typ==1 and (n%2==0 or n==7):continue
        for trial in range(5):
            if typ==0:
                R=unit(n);lam=np.exp(1j*rng.uniform(-np.pi,np.pi,n));U=(R*lam)@R.conj().T
            else:
                U=native_moderate(n,.7+trial*.31);lam,R=np.linalg.eig(U);R/=np.linalg.norm(R,axis=0);assert np.linalg.norm(R.conj().T@R-np.eye(n))<1e-8
                counts['moderate_native_family_fixtures']+=1
            E=np.kron(R,R.conj());phase=np.angle(np.tile(lam.conj(),n)*np.repeat(lam,n));W=np.kron(U,U.conj());p=np.array([i*n+i for i in range(n)]);q=np.array([i for i in range(n*n) if i not in p]);A=np.eye(len(q))-W[np.ix_(q,q)]
            cond=np.linalg.cond(A+A.conj().T)
            for m in (1,2,3,5):
              # Explicit finite entry budget C=3 always valid n≤9 even for diagonal U.
              C=3.;d0=C**m/np.sqrt(n)
              assert np.max(abs(np.linalg.matrix_power(U,m)))<=d0+1e-12
              for a,u in ((.1,.2),(.7,-.9),(1.2,0),(3.1,2.1)):
                phi=2*np.pi*u/n;vals=scalar_f(phase+phi,a,n);B=(E*vals)@E.conj().T
                assert np.linalg.eigvalsh(B).min()>-1e-12
                # Explicit finite majorant accounting for all m<M, no asymptotic replacement.
                K=np.pi**2/(4*m)*(1+2*sum(C**l/np.sqrt(n) for l in range(1,m)))+np.pi**2*m*m/(a*a*n*n)
                for soft in (False,True):
                    w=np.zeros(n*n);ids=rng.choice(n*n,rng.integers(1,n*n+1),replace=False);w[ids]=rng.uniform(.01,1,len(ids)) if soft else 1
                    J=np.sqrt(1-w);P=1-J;d=w.sum();Pdiag=np.diag(P);JB=J[:,None]*B*J[None,:]
                    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));X/=np.linalg.norm(X,2);XX=np.kron(X,np.eye(n));PX=XX@Pdiag@XX.conj().T
                    vp=float(np.trace(Pdiag@B).real);vx=float(np.trace(PX@B).real);bound=K*d
                    assert vp<=bound+1e-9 and vx<=bound+1e-9
                    direct=abs(np.trace(XX@Pdiag@B));assert direct<=math.sqrt(max(0,vp*vx))+1e-10
                    counts['transported_soft_weight_and_dual_CS']+=1
                    assert tnorm(pt(Pdiag@B,n))<=bound+1e-9
                    delt=tnorm(pt(B-JB,n));assert delt<=3*bound+1e-9
                    R0=np.linalg.inv(np.eye(n)+a*pt(B,n));R1=np.linalg.inv(np.eye(n)+a*pt(JB,n));assert tnorm(R0-R1)<=a*delt+1e-9
                    counts['soft_partial_trace_and_reciprocal']+=1
                if cond<1e10 and np.linalg.cond(A)<1e8:
                    BQ=reconstruct(A,a,n,u);check(np.linalg.norm(BQ-B[np.ix_(q,q)]),'raw_exterior_exact_postcompression',2e-6)
                    ev=np.linalg.eigvalsh((BQ+BQ.conj().T)/2);assert ev.min()>-1e-6 and ev.max()<1+1e-6
                    # Controlled distinction: ordinary pre-compressed real-part resolvent is not the true Q f(W) Q.
                    C0=np.eye(len(A))-A;Uc=np.exp(1j*phi)*C0;bad=np.linalg.inv(np.eye(len(A))+(a*n)**2/2*(np.eye(len(A))-(Uc+Uc.conj().T)/2))
                    if np.linalg.norm(bad-BQ)>1e-6:counts['precalculus_adverse_distinct']+=1
                else:counts['raw_condition_skips']+=1
    # Compatible primitive low-rank perturbations: exact embedding into a full pair-sized physical space.
    for n in (3,4,5,7):
      d=n*n-n;p=np.array([i*n+i for i in range(n)]);q=np.array([i for i in range(n*n) if i not in p])
      for trial in range(8):
        D=np.zeros((n,d),complex);D[np.arange(n),np.arange(n)]=rng.uniform(.1,.8,n)
        DD=D.copy();DD[0,0]*=1.2
        lam=np.exp(1j*rng.uniform(-np.pi,np.pi,d));ll=lam.copy();ll[1]*=np.exp(.1j)
        def make(D,l):
            F=np.vstack([np.eye(d),D]);ev,V=np.linalg.eigh(F.conj().T@F);S=(V/np.sqrt(ev))@V.conj().T;Y=F@S
            return S@((1-l)[:,None]*S), Y
        A,Y=make(D,lam);AA,YY=make(DD,ll);b=np.linalg.matrix_rank(A-AA,tol=1e-8);assert b>0
        for a,u in ((.2,0),(.7,.5),(5,-1.7)):
            B=reconstruct(A,a,n,u);BB=reconstruct(AA,a,n,u);assert np.linalg.matrix_rank(B-BB,tol=1e-7)<=8*b
            assert tnorm(B-BB)<=8*b+1e-7
            E00=np.eye(d+n)-Y@Y.conj().T;true=scalar_f(2*np.pi*u/n,a,n)*E00+Y@((scalar_f(np.angle(lam)+2*np.pi*u/n,a,n))[:,None]*Y.conj().T)
            check(np.linalg.norm(B-true[:d,:d]),'compatible_positive_reconstruction',2e-6)
            Bbig=np.zeros((n*n,n*n),complex);BBbig=Bbig.copy();Bbig[np.ix_(q,q)]=B;BBbig[np.ix_(q,q)]=BB
            U=np.linalg.inv(np.eye(n)+a*pt(Bbig,n));UU=np.linalg.inv(np.eye(n)+a*pt(BBbig,n))
            assert tnorm(U-UU)<=8*a*b+1e-6;counts['primitive_rank_and_reciprocal']+=1
    print(json.dumps({'status':'PASS','counts':dict(counts),'worst_errors':dict(worst)},indent=2,sort_keys=True))
if __name__=='__main__':main()
