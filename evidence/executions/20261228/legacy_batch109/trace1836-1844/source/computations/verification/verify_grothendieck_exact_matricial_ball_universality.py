#!/usr/bin/env python3
"""Finite exact arithmetic and dense complex spatial-compression tests; not a simulation of the native tower."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import math
import numpy as np

def main():
    rng=np.random.default_rng(591241);cnt={}
    def inc(n):cnt[n]=cnt.get(n,0)+1
    def unit(n):
        X=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));q,r=np.linalg.qr(X)
        return q*np.exp(-1j*np.angle(np.diag(r)))
    def near(a,b,tol=3e-10):assert np.max(np.abs(np.asarray(a)-np.asarray(b)))<tol,(np.max(np.abs(np.asarray(a)-np.asarray(b))),tol)
    def norm(a):return np.linalg.norm(a,2)
    def H(a,z):return (z.conjugate()*a+z*a.conj().T)/2
    for m in range(1,21):
        for j in range(0,m+1):
            # Rational points of the unit circle, including the endpoint with no auxiliary defect.
            t=Q(j,m);s=(1-t*t)/(1+t*t);d=2*t/(1+t*t)
            assert s*s+d*d==1 and s*d+d*(-s)==0 and d*s+(-s)*d==0
            inc('exact_unitary_reflections')
    for k in (1,2,3,5):
        for q in range(k+1):
            for m in (3,5,8):
                y=math.cos(math.pi/(m+1));s=k+q;U=unit(k);V=unit(k)
                sig=np.ones(k)
                if q:sig[:q]=np.linspace(.05,.76,q)
                B=(U*sig)@V.conj().T;target=y*B;core=np.eye(s,dtype=complex)
                for j in range(q):
                    d=math.sqrt(1-sig[j]**2);core[j,j]=sig[j];core[j,k+j]=d;core[k+j,j]=d;core[k+j,k+j]=-sig[j]
                ul=np.eye(s,dtype=complex);ul[:k,:k]=U;vr=np.eye(s,dtype=complex);vr[:k,:k]=V.conj().T;L=ul@core@vr
                near(L.conj().T@L,np.eye(s));near(L@L.conj().T,np.eye(s));near(L[:k,:k],B)
                assert np.count_nonzero(np.linalg.eigvalsh(np.eye(k)-B.conj().T@B)>1e-8)==q
                inc('defect_minimal_unitary_completions')
                # A normal unitary admits an orthonormal eigenbasis; polar normalization handles repeated phases.
                z,T=np.linalg.eig(L);ev,rot=np.linalg.eigh(T.conj().T@T);assert ev[0]>.0001;T=T@(rot*(1/np.sqrt(ev)))@rot.conj().T
                near(T.conj().T@T,np.eye(s));near(T.conj().T@L@T,np.diag(z))
                u=np.sin(np.arange(1,m+1)*math.pi/(m+1));u/=np.linalg.norm(u)
                X=np.zeros((s*m+3,s),complex)
                for i,phase in enumerate(z):X[i*m:(i+1)*m,i]=phase**(-np.arange(m))*u
                A=np.zeros((len(X),len(X)),complex);A[:s*m,:s*m]=np.kron(np.eye(s),np.diag(np.ones(m-1),-1));W=(X@T.conj().T)[:,:k]
                near(W.conj().T@W,np.eye(k));near(W.conj().T@A@W,target)
                basis=unit(len(X));A=basis@A@basis.conj().T;W=basis@W;garbage=basis[:,-2:];rand=rng.standard_normal((len(X),2))+1j*rng.standard_normal((len(X),2));R=2e3*rand@garbage.conj().T
                near(garbage.conj().T@W,0);near(R@W,0);near(W.conj().T@(A+R)@W,target);assert norm(R)>1000
                inc('dense_spatial_ball_and_large_noise')
                if k>1 and norm(target.conj().T@target-target@target.conj().T)>.01:inc('genuinely_nonnormal_targets')
    for n in (3,6,9,13):
        for p in range(0,min(5,n)):
            A=unit(n)@np.diag(np.linspace(.1,1,n))@unit(n);R=unit(n)[:,:p]@np.diag(np.linspace(.5,8,p))@unit(n)[:p,:]
            for z in np.exp(1j*np.array([0.,.28,1.3,1.75,3.8,5.1])):
                h=H(A,z);w,Qm=np.linalg.eigh(h);v=np.linalg.eigvalsh(H(A+R,z))
                for y in (.05,.22,.52,.79,1.1):
                    a=np.count_nonzero(w>=y);b=np.count_nonzero(v>=y);assert abs(a-b)<=p;inc('all_phase_directional_rank_interlacing')
                    P=Qm[:,w>=y]@Qm[:,w>=y].conj().T;AA=A-3*z*P
                    assert np.count_nonzero(np.linalg.eigvalsh(H(AA,z))>=y)==0
                    assert np.count_nonzero(np.linalg.svd(AA-A,compute_uv=False)>1e-9)==a
                    G=np.eye(n)-P;AA=G@A@G;assert norm(AA)<=1+1e-10 and np.max(np.linalg.eigvalsh(H(AA,z)))<y+1e-12
                    assert np.count_nonzero(np.linalg.svd(AA-A,compute_uv=False)>1e-9)<=2*a;inc('rank_optimal_deletion_or_double_rank_contractive')
    # Inclusive threshold with non-Hermitian rank-one noise, Hermitian change of rank TWO.
    A=np.zeros((2,2));R=np.array([[0,1],[0,0.]]);near(np.linalg.eigvalsh(H(R,1)),[-.5,.5]);assert np.linalg.matrix_rank(H(R,1))==2 and np.linalg.matrix_rank(R)==1
    assert np.count_nonzero(np.linalg.eigvalsh(H(R,1))>=.5)==1
    assert Q(1,2)**2!=0 and (Q(1,2)+Q(1,2))==1;inc('inclusive_threshold_and_nonmultiplicativity')
    print('PASS: spatial matrix ball and finite-rank guards')
    print('; '.join(f'{k}={v}' for k,v in sorted(cnt.items())))
    print('Dense compression equality checked numerically; exact finite rational pair identities and symbolic theorem remain distinct. No claim for powers or native finite-level sampling.')

if __name__=='__main__':main()
