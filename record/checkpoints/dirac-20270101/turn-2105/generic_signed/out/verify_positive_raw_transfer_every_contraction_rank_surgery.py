"""Finite arbitrary nonnormal contraction transfer/dilation, fixed-sector radial limit,
rank/compression stability, and exact sub-Planck norm adverse construction."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
import json, numpy as np, sympy as sp

def main():
    rng=np.random.default_rng(202701011758);counts=Counter();worst=defaultdict(float)
    def unit(n):
        Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return Q*(np.diag(R)/abs(np.diag(R)))
    def check(err,tag,tol=1e-8):
        err=float(err);worst[tag]=max(worst[tag],err);assert err<tol,(tag,err);counts[tag]+=1
    def f_U(U,N,a,u):
        I=np.eye(len(U));z=np.exp(2j*np.pi*u/N)*U;return np.linalg.inv(I+(a*N)**2/2*(I-(z+z.conj().T)/2))
    def calc(C,N,a,u,ret=False):
        n=len(C);I=np.eye(n);A=I-C;S=A+A.conj().T
        sv,E=np.linalg.eigh(S);k=int(sum(sv<1e-10));f1=1/(1+(a*N)**2*np.sin(np.pi*u/N)**2)
        if k:
            if k==n:return f1*I
            J=E[:,k:];return f1*E[:,:k]@E[:,:k].conj().T+J@calc(J.conj().T@C@J,N,a,u)@J.conj().T
        H=A@np.linalg.solve(S,A.conj().T);e,V=np.linalg.eigh((H+H.conj().T)/2);HH=(V*np.sqrt(e))@V.conj().T;Hi=(V/np.sqrt(e))@V.conj().T;W=I-Hi@A@Hi;T=-np.linalg.solve(A,A.conj().T);Ti=np.linalg.inv(T)
        B=f1*(I-H)+HH@f_U(W,N,a,u)@HH
        s=np.exp(2j*np.pi*u/N);F=np.linalg.inv(I+(a*N)**2/2*(I-(s*Ti+s.conjugate()*T)/2));check(np.linalg.norm(B-(f1*I+H@(F-f1*I))),'rational_transfer',1e-7)
        if ret:return H,W,B
        return B
    def trace_norm(A):return float(np.linalg.svd(A,compute_uv=False).sum())
    for n in (3,5,8,13,22):
        for trial in range(8):
            X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));C=.9*X/np.linalg.norm(X,2)
            if trial%3==0:C=.998*unit(n) # nearly unitary normal fixture
            for N,a,u in ((3,.2,0),(41,.7,.5),(1681,1.3,-1.7)):
                H,W,B=calc(C,N,a,u,True);I=np.eye(n)
                check(np.linalg.norm(W.conj().T@W-I),'unitary_core');ev=np.linalg.eigvalsh((H+H.conj().T)/2);assert ev.min()>0 and ev.max()<=1+1e-8
                check(np.linalg.norm(B-B.conj().T),'positive_transfer_hermitian');ev=np.linalg.eigvalsh((B+B.conj().T)/2);assert ev.min()>=-1e-8 and ev.max()<=1+1e-8
                e,V=np.linalg.eigh((np.linalg.inv(H)+np.linalg.inv(H).conj().T)/2-I);assert e.min()>-1e-8;D=(V*np.sqrt(np.maximum(0,e)))@V.conj().T;F=np.vstack([I,D]);Y=np.eye(2*n)-F@(I-C)@F.conj().T
                check(np.linalg.norm(Y.conj().T@Y-np.eye(2*n)),'canonical_unitary_dilation',1e-7)
                check(np.linalg.norm(f_U(Y,N,a,u)[:n,:n]-B),'dilation_exact_postcompression',1e-7)
                # arbitrary compatible or incompatible contraction rank-one replacement
                x=rng.normal(size=(n,1))+1j*rng.normal(size=(n,1));y=rng.normal(size=(1,n))+1j*rng.normal(size=(1,n));D0=x@y;DD=C+.001*D0/np.linalg.norm(D0,2);assert np.linalg.norm(DD,2)<1
                BB=calc(DD,N,a,u);rank=lambda X:np.linalg.matrix_rank(X,tol=1e-6);assert rank(B-BB)<=8 and trace_norm(B-BB)<=8+1e-8;counts['arbitrary_rank_one']+=1
                for b in (1,2,min(5,n-1)):
                    J=unit(n)[:,:n-b];Xc=J.conj().T@C@J;BC=J@calc(Xc,N,a,u)@J.conj().T;assert trace_norm(B-BC)<=17*b+1e-8;counts['arbitrary_codim_compression']+=1
            # fixed eigenvalue sector with nonnormal complement, independent arbitrary rotation
            rot=unit(n+1);C0=rot@np.block([[np.ones((1,1)),np.zeros((1,n))],[np.zeros((n,1)),C]])@rot.conj().T
            N,a,u=41,.7,.25;B=calc(C0,N,a,u);f1=1/(1+(a*N)**2*np.sin(np.pi*u/N)**2);expect=rot@np.block([[np.array([[f1]]),np.zeros((1,n))],[np.zeros((n,1)),calc(C,N,a,u)]])@rot.conj().T
            check(np.linalg.norm(B-expect),'fixed_sector_transfer')
            # exact radial definition; limit fixed block differs O(eps), remaining smooth in eps.
            eps=1e-6;Br=calc((1-eps)*C0,N,a,u);assert np.linalg.norm(B-Br)<.003;counts['fixed_sector_radial_limit']+=1
            DD=C0-(1e-4)*np.outer(rot[:,0],rot[:,0].conj());assert np.linalg.norm(DD,2)<=1+1e-9;BB=calc(DD,N,a,u);assert rank(B-BB)<=8 and trace_norm(B-BB)<=8+1e-8;counts['rank_one_cross_fixed_sector']+=1
    # Exact rational adverse example for all N: direct diagonal congruence for epsilon=10^-1000.
    B=sp.Matrix([[sp.Rational(1,2),sp.Rational(1,4)],[0,sp.Rational(1,2)]]);I=sp.eye(2);T=-B.inv()*B.T;H=B*(B+B.T).inv()*B.T
    assert H==sp.Matrix([[sp.Rational(4,15),sp.Rational(1,15)],[sp.Rational(1,15),sp.Rational(4,15)]])
    for N in (3,41,1681,41**4,41**8):
        m=sp.Rational(N*N,2);f=(I+m*(I-(T+T.inv())/2)).inv();X=I+H*(f-I);q0=1+sp.Rational(1,4)*(1/(1+2*m)-1)
        de=sp.Rational(1,10)**1000;D=sp.diag(1,de);A=D*B*D;HA=A*(A+A.T).inv()*A.T;TA=-A.inv()*A.T
        assert HA==D*H*D and TA==D.inv()*T*D;fA=(I+m*(I-(TA+TA.inv())/2)).inv();Q=I+HA*(fA-I);assert Q[0,0]==X[0,0]
        if N>10000:assert abs(float(X[0,0]-q0)+1/60)<1e-8
        counts['exact_arbitrarily_small_norm_adverse']+=1
    print(json.dumps({'status':'PASS','counts':dict(counts),'worst_errors':dict(worst)},indent=2,sort_keys=True))
if __name__=='__main__':main()
