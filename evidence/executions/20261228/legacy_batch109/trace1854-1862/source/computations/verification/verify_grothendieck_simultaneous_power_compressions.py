#!/usr/bin/env python3
"""Finite rational and dense complex replay of the actual-power/target filter constructions, not a tower simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import math
import numpy as np

def main():
    rng=np.random.default_rng(108723);counts={}
    def inc(n):counts[n]=counts.get(n,0)+1
    def unit(n):
        X=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));q,r=np.linalg.qr(X)
        return q*np.exp(-1j*np.angle(np.diag(r)))
    def op(a):return float(np.linalg.norm(a,2))
    def near(a,b,eps=1e-10):assert np.max(np.abs(np.asarray(a)-np.asarray(b)))<eps,(np.max(np.abs(np.asarray(a)-np.asarray(b))),eps)
    def posroot(a):
        e,v=np.linalg.eigh((a+a.conj().T)/2);assert e[0]>-1e-10;return (v*np.sqrt(np.maximum(e,0)))@v.conj().T
    def invroot(a):
        e,v=np.linalg.eigh((a+a.conj().T)/2);assert e[0]>.4;return (v*(1/np.sqrt(e)))@v.conj().T
    def pwr(a,n):
        out=[np.eye(len(a),dtype=complex)]
        for _ in range(n):out.append(a@out[-1])
        return out
    def delay(b,p):
        n=len(b);I=np.eye(n);U=np.zeros(((p+1)*n,(p+1)*n),complex);U[:n,:n]=b;U[:n,-n:]=posroot(I-b@b.conj().T);U[n:2*n,:n]=posroot(I-b.conj().T@b);U[n:2*n,-n:]=-b.conj().T
        for j in range(1,p):U[(j+1)*n:(j+2)*n,j*n:(j+1)*n]=I
        near(U.conj().T@U,np.eye((p+1)*n),8e-8);return U
    for m in (8,12,16):
        ell=3*m//4;p=max(1,m//8);f=(p+1)*2;n=(m+2)*f;I=np.eye(f);source=np.eye(n)[:,:f]
        base=np.zeros((n,n),complex)
        for t in range(m+1):base[(t+1)*f:(t+2)*f,t*f:(t+1)*f]=unit(f)
        base[:f,-f:]=.73*unit(f);J=np.kron(np.diag(np.ones(ell-1),-1),I)
        for noise in (0.,2e-6):
            A=(1-noise)*base+noise*unit(n);aps=pwr(A,max(m,p));cols=[a@source for a in aps];Y=np.hstack(cols[:ell])
            err=max(op(cols[q].conj().T@cols[j]-(I if q==j else 0)) for q in range(ell) for j in range(m+1));delta=max(ell*err,1e-13)
            W=Y@invroot(Y.conj().T@Y);near(W.conj().T@W,np.eye(ell*f));sp=pwr(J,p)
            for s in range(p+1):
                assert op(Y.conj().T@aps[s]@Y-sp[s])<=delta+2e-11
                assert op(W.conj().T@aps[s]@W-sp[s])<=8*delta+2e-11
                inc('single_gram_true_moment_transfer')
            if not noise:
                # The low-rank perturbation annihilates the whole pre-terminal orbit.
                R=np.zeros((n,n),complex);R[:f,-f:]=420*unit(f)
                ap=pwr(A+R,p)
                for s in range(p+1):near(ap[s]@W,aps[s]@W);inc('arbitrary_magnitude_noise_same_code')
            u=np.sin(np.arange(1,ell+1)*math.pi/(ell+1));UB=u@u;B=unit(2)@np.diag([.8,.26])@unit(2)
            for target in (B,.83j*np.eye(2),np.diag([.5,-.4]),unit(2)):
                U=delay(target,p);Up=pwr(U,ell);Bp=pwr(target,p);T=np.vstack([u[j]*Up[j].conj().T[:,:2] for j in range(ell)])/math.sqrt(UB)
                near(T.conj().T@T,np.eye(2),2e-7);Z=W@T
                for s in range(p+1):
                    near(Up[s][:2,:2],Bp[s],2e-7)
                    gamma=(u[:ell-s]@u[s:])/UB;near(T.conj().T@sp[s]@T,gamma*Bp[s],2e-7)
                    assert 0.<=1-gamma+1e-12 and 1-gamma<=s*s*(1-math.cos(math.pi/(ell+1)))+1e-12
                    assert op(Z.conj().T@aps[s]@Z-gamma*Bp[s])<=8*delta+2e-7
                    inc('unit_delay_and_filtered_native_powers')
            rho=.69;B=rho*(unit(f)@np.diag(np.linspace(.1,1,f))@unit(f));F=posroot(I-B.conj().T@B);Bps=pwr(B,ell)
            TB=np.vstack([F@b for b in Bps[:ell]]);GB=I-Bps[ell].conj().T@Bps[ell];near(TB.conj().T@TB,GB);rev=np.kron(np.eye(ell)[::-1],I);Z=W@rev@TB@invroot(GB)
            near(Z.conj().T@Z,I)
            for s in range(p+1):
                expected=Bps[s]-Bps[ell-s].conj().T@Bps[ell];near(TB.conj().T@sp[s].conj().T@TB,expected)
                assert op(Z.conj().T@aps[s]@Z-Bps[s])<=8*delta+9*rho**(2*ell-s)+3e-10;inc('strict_noncommuting_unfiltered_powers')
            cz=.5j;zb=np.eye(f)*cz;zs=pwr(zb,ell);zP=np.vstack([math.sqrt(1-abs(cz)**2)*v for v in zs[:ell]])
            near(zP.conj().T@J@zP,(1-abs(cz)**(2*(ell-1)))*cz.conjugate()*I);assert op(zP.conj().T@J@zP-zb)>.8;inc('negative_reversal_orientation')
    for p in (1,2,3,7):
        U=delay(np.zeros((1,1)),p);ps=pwr(U,p+1);assert all(abs(ps[s][0,0])<1e-12 for s in range(1,p+1)) and abs(ps[p+1][0,0]-1)<1e-12;inc('negative_delay_feedback')
    for num,den in ((0,1),(3,5),(5,13),(8,17),(12,13)):
        b=Q(num,den);f2=1-b*b
        for ell in range(1,15):
            for s in range(ell):
                assert sum(f2*b**(2*j+s) for j in range(ell-s))==b**s-b**(2*ell-s);inc('exact_poisson_moments')
    for ell in range(4,102):
        u=np.sin(np.arange(1,ell+1)*math.pi/(ell+1));UB=u@u
        for s in range(ell//4+1):
            gamma=u[:ell-s]@u[s:]/UB;assert gamma>=1-math.pi**2/32-3e-12 and 1-gamma<=s*s*(1-math.cos(math.pi/(ell+1)))+3e-12;inc('positive_sine_filter_corridor')
    print('PASS: common true-power, target dilation and Poisson-defect checks')
    print('; '.join(f'{k}={v}' for k,v in sorted(counts.items())))
    print('Dense floating and exact rational tests are finite controls, not proofs of the native colored-subspace input or of unmonitored dynamics.')

if __name__=='__main__':main()
