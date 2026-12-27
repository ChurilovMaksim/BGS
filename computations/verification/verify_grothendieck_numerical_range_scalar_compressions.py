#!/usr/bin/env python3
"""Finite mixed exact/numerical controls for numerical-range transfer; no sampling of native quantum levels."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import math
import numpy as np

def main():
    rng=np.random.default_rng(295031);cnt={};inc=lambda k:cnt.__setitem__(k,cnt.get(k,0)+1)
    def unit(n):
        X=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
        q,r=np.linalg.qr(X);return q*np.exp(-1j*np.angle(np.diag(r)))
    def H(A,z):return (z.conjugate()*A+z*A.conj().T)/2
    def norm(A):return np.linalg.norm(A,2)
    def powers(A,m):
        out=[np.eye(A.shape[0],dtype=complex)]
        for _ in range(m):out.append(A@out[-1])
        return out
    def shift(n):return np.diag(np.ones(n-1),-1)
    def near(A,B,eps=1e-10):assert np.max(np.abs(np.asarray(A)-np.asarray(B)))<eps,(np.max(np.abs(np.asarray(A)-np.asarray(B))),eps)
    def scalar(a):return float(np.real(a))
    for a,b in [(0,1),(3,5),(5,13),(7,25),(8,17),(12,13),(20,29),(24,25)]:
        w=Q(a,b);z=Q(1)-w*w
        for m in range(1,12):
            assert sum(z*w**(2*j) for j in range(m))==1-w**(2*m)
            assert sum(z*w**(2*j+1) for j in range(m))+w**(2*m+1)==w
            inc('exact_telescoping_and_bilinear')
    phases=[np.exp(1j*a) for a in (0,.23,1.1,math.pi/2,2.4,math.pi,-.7)]
    for n in (3,5,8,11):
        for trial in range(4):
            s=np.linspace(.13,.96,n);s[-1]=1-0.01*trial
            A=unit(n)@np.diag(s)@unit(n);I=np.eye(n);d,U=np.linalg.eigh(I-A.conj().T@A);F=(U*np.sqrt(np.maximum(0,d)))@U.conj().T
            for m in (2,3,5,8):
                ps=powers(A,m+1);O=np.vstack([F@p for p in ps[:m]]);J=shift(m)
                near(O.conj().T@O,I-ps[m].conj().T@ps[m]);near(O@A-np.kron(J.T,I)@O,np.vstack([np.zeros((n*(m-1),n)),F@ps[m]]));near(A,O.conj().T@O@A+ps[m].conj().T@ps[m+1]);inc('dense_observation_identities')
                eps=np.linalg.svd(ps[m],compute_uv=False)
                hm=math.cos(math.pi/(m+1))
                for z in phases:
                    near(np.linalg.eigvalsh(H(J,z))[-1],hm)
                    ev=np.linalg.eigvalsh(H(A,z))[::-1]
                    for q in range(n):
                        assert ev[q]<=hm+eps[q]+eps[q]**2+1e-12
                        inc('dense_all_rank_bounds')
    for m in (2,3,4,6,9,13):
        hm=math.cos(math.pi/(m+1));u=np.sin(np.arange(1,m+1)*math.pi/(m+1));B=(m+1)/2
        near(u@u,B);near(u[:-1]@u[1:],hm*B)
        for k in (2,3):
            block=np.kron(np.eye(k),shift(m+1));n=len(block);U=unit(n);A0=U@block@U.conj().T;X=U[:,::m+1]
            for perturb in (0,1e-5,1e-4):
                A=(1-perturb)*A0+perturb*unit(n);ps=powers(A,m)
                def cross(p,j):return (ps[p]@X).conj().T@(ps[j]@X)
                # Full matrix norm is stronger than the stipulated quadratic-form error.
                eta=max(norm(cross(p,j)-(np.eye(k) if p==j else 0)) for p in range(m) for j in range(m+1))
                assert m*eta<1/4
                for z in phases:
                    V=sum(z**(-j)*u[j]*(ps[j]@X) for j in range(m));G=V.conj().T@V;e,T=np.linalg.eigh(G);W=V@(T*(1/np.sqrt(e)))@T.conj().T
                    near(W.conj().T@W,np.eye(k));Aq=np.linalg.eigvalsh(W.conj().T@H(A,z)@W)
                    assert e[0]>=B-m*m*eta-1e-10 and np.max(np.abs(Aq-hm))<=8*m*eta+1e-10
                    assert np.linalg.eigvalsh(H(A,z))[-k]>=hm-8*m*eta-1e-10
                    inc('colored_quadratic_subspace_transfers')
        # Dropping protected final date is false: early orbit is exactly orthogonal,
        # but a negative feedback closes the m-cycle and defeats the purported lower.
        C=shift(m);C[0,-1]=-1
        near(np.linalg.eigvalsh(H(C,1))[-1],math.cos(math.pi/m));assert math.cos(math.pi/m)<hm-1e-4
        inc('negative_unprotected_last_date')
        # Opposite phase in the trial vector reverses the expectation for z=i.
        V=(1j)**np.arange(m)*u/np.sqrt(B);near(scalar(V.conj()@H(shift(m),1j)@V),-hm);inc('negative_reversed_phase')
    for m in (3,5,8):
        k=4;n=k*m;U=unit(n);A=U@np.kron(np.eye(k),shift(m))@U.conj().T;hm=math.cos(math.pi/(m+1));u=np.sin(np.arange(1,m+1)*math.pi/(m+1));e0=np.eye(m)[0]
        for z in phases:
            hz=H(A,z);ev,T=np.linalg.eigh(hz)
            near(ev[-k:],np.repeat(hm,k));assert ev[-k-1]<hm-1e-3
            # Adversarially remove all k extremal directions vs only k-1.
            near(np.linalg.eigvalsh(T[:,:n-k].conj().T@hz@T[:,:n-k])[-1],ev[-k-1])
            near(np.linalg.eigvalsh(T[:,:n-k+1].conj().T@hz@T[:,:n-k+1])[-1],hm);inc('sharp_adversarial_deletions')
            for g in (0,1,2,3):
                V=unit(n)[:,:n-g];assert np.linalg.eigvalsh(V.conj().T@hz@V)[-1]>=hm-1e-10;inc('random_adversarial_subspaces')
            for radius in (0,.15*hm,.66*hm,hm):
                lo,hi=0.,1.
                for _ in range(64):
                    p=(lo+hi)/2;a=(1-p)*e0+p*u;a/=np.linalg.norm(a);v=float(a[:-1]@a[1:])
                    if v<radius:lo=p
                    else:hi=p
                a=((1-(lo+hi)/2)*e0+((lo+hi)/2)*u);a/=np.linalg.norm(a);v=z**(-np.arange(m))*a
                X=U@np.kron(np.eye(k),v.reshape(m,1));near(X.conj().T@X,np.eye(k));near(X.conj().T@A@X,z*radius*np.eye(k))
                assert norm(A@X-z*radius*X)>.01;inc('numeric_scalar_compression_fixtures')
    for m in range(2,2049):
        gap=math.cos(math.pi/(m+2))-math.cos(math.pi/(m+1));assert 1<m**3*gap<11;inc('one_clock_gap')
    for L in range(20,360):
        for b in (1,2,5,12,30):
            y=1-b/L**2;t=math.pi/math.acos(y)-1;lo=math.floor(t);hi=math.ceil(t)
            assert math.cos(math.pi/(lo+1))<=y+1e-13 and math.cos(math.pi/(hi+1))>=y-1e-13
            assert abs(t-(math.pi*L/math.sqrt(2*b)-1))<=2*math.sqrt(b)/L;inc('moving_threshold_clock')
    print('PASS: finite identity/phase/boundary checks')
    print('; '.join(f'{k}={v}' for k,v in sorted(cnt.items())))
    print('No finite model stands in for native orbit/pressure estimates or proves an unmonitored law.')

if __name__=='__main__':main()
