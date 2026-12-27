#!/usr/bin/env python3
"""Independent exact rational Schaeffer-register and genuine perturbed-Gram tests, not proofs of native geometry."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import numpy as np


def main():
    rng=np.random.default_rng(433610);count={}
    def inc(n,k=1):count[n]=count.get(n,0)+k
    def qeye(n):return np.array([[Q(i==j) for j in range(n)] for i in range(n)],dtype=object)
    def qzero(m,n):return np.full((m,n),Q(0),dtype=object)
    def qp(a,m):return np.linalg.matrix_power(a,m)
    def exact(a,b):assert np.array_equal(a,b)
    def unit(n):
        z=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));q,r=np.linalg.qr(z);return q*np.exp(-1j*np.angle(np.diag(r)))
    def op(a):return float(np.linalg.norm(a,2))
    def near(a,b,t=2e-8):assert op(a-b)<t
    def qtwin(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
    L=np.array([[Q(3,5),Q(-4,5)],[Q(4,5),Q(3,5)]],dtype=object);V=np.array([[Q(5,13),Q(-12,13)],[Q(12,13),Q(5,13)]],dtype=object);k=2;I=qeye(k)
    for t1,t2 in ((Q(1,2),Q(2,3)),(Q(1),Q(1)),(Q(1,100),Q(1,3))):
        aa,dd=map(list,zip(qtwin(t1),qtwin(t2)));B=L@np.diag(aa)@V.T;F=V@np.diag(dd)@V.T;Finv=V@np.diag([1/x for x in dd])@V.T;exact(B.T@B+F@F,I);exact(F@Finv,I)
        if t1!=t2:assert not np.array_equal(B.T@B,B@B.T);inc('exact_nonnormal_targets')
        for p in (1,2,4,6):
            # p certified outgoing and one extra uncontrolled register beyond them.
            n=(p+2)*k;U=qeye(n);Z=U[:,:k];D=qzero(n,n);D[:k,:k]=B;D[k:2*k,:k]=F
            for j in range(1,p):D[(j+1)*k:(j+2)*k,j*k:(j+1)*k]=I
            cols=[Z]
            for i in range(p):cols.append(D@cols[-1])
            es=[]
            for j in range(1,p+1):
                exact(Z.T@cols[j],qp(B,j));C=cols[j]-cols[j-1]@B;E=C@Finv;es.append(E);exact(Z.T@E,qzero(k,k));exact(E,U[:,j*k:(j+1)*k]);exact(cols[j].T@(U-Z@Z.T)@cols[j],I-qp(B,j).T@qp(B,j));inc('exact_foreground_escape_covariances')
            for i in range(p+1):
                for j in range(p+1):
                    T=qp(B,j-i) if j>=i else qp(B,i-j).T;exact(cols[i].T@cols[j],T);inc('exact_unequal_time_gram')
            Qall=np.hstack([Z,*es]);exact(Qall.T@Qall,qeye((p+1)*k));A=qzero((p+1)*k,p*k);A[:k,:k]=B;A[k:2*k,:k]=F
            for j in range(1,p):A[(j+1)*k:(j+2)*k,j*k:(j+1)*k]=I
            exact(D@Qall[:,:p*k],Qall@A);exact(A.T@A,qeye(p*k));inc('exact_full_column_register_identities')
            R=qzero(n,n);R[:k,-k:]=10**(3*p)*L;exact(R@Qall,qzero(n,(p+1)*k));x=Z
            for j in range(p+1):exact(x,cols[j]);inc('exact_unbounded_constrained_trajectory');x=(D+R)@x
            if p>=2:
                R=qzero(n,n);R[:k,k:2*k]=17*I;exact(R@Z,qzero(n,k));exact((D+R)@(D+R)@Z-cols[2],17*Z@F);assert (Z@F!=0).any();inc('negative_start_only_perturbation')
    # Genuine, slightly overlapping escape registers, exact foreground moments, and polar correction.
    for k in (1,2,3):
        for p in (2,3,5,7):
            N=(p+1)*k;A=unit(k)@np.diag(np.linspace(.19,.89,k))@unit(k);v,w=np.linalg.eigh(np.eye(k)-A.conj().T@A);F=(w*np.sqrt(v))@w.conj().T;Finv=(w*(1/np.sqrt(v)))@w.conj().T;Z=np.eye(N,dtype=complex)[:,:k];D=np.zeros((N,N),complex);D[:k,:k]=A;D[k:2*k,:k]=F;tail=np.kron(np.diag(np.ones(p-1),-1),np.eye(k));rngmap=np.zeros_like(tail,dtype=complex);rngmap[k:,:]=unit(p*k)[:(p-1)*k,:];D[k:,k:]=.999*tail+.001*rngmap
            assert op(D)<=1+1e-10;cc=[Z];[cc.append(D@cc[-1]) for _ in range(p)];C=[cc[j]-cc[j-1]@A for j in range(1,p+1)];E=np.hstack([x@Finv for x in C]);gg=E.conj().T@E;u,vv=np.linalg.eigh(gg);assert .90<min(u)<=max(u)<1.02;H=E@(vv*(1/np.sqrt(u)))@vv.conj().T;Qall=np.hstack((Z,H));near(Qall.conj().T@Qall,np.eye((p+1)*k));near(Z.conj().T@E,np.zeros((k,p*k)));eps=0.
            for i in range(p+1):
                for j in range(p+1):
                    target=qp(A,j-i) if j>=i else qp(A,i-j).conj().T;eps=max(eps,op(cc[i].conj().T@cc[j]-target))
            assert op(gg-np.eye(p*k))<=4*p*eps/min(np.linalg.eigvalsh(F@F))+1e-9
            for j in range(p+1):near(Z.conj().T@cc[j],qp(A,j));inc('floating_overlapping_foreground_exact')
            Rg=np.zeros(((p+1)*k,p*k),complex);Rg[:k,:k]=A;Rg[k:2*k,:k]=F
            for j in range(1,p):Rg[(j+1)*k:(j+2)*k,j*k:(j+1)*k]=np.eye(k)
            near(np.hstack((Z,E))@Rg,D@np.hstack((Z,E))[:,:p*k]);assert op(D@Qall[:,:p*k]-Qall@Rg)<=2*op(H-E)+2e-9;inc('global_polar_correction_bound')
            if p>=3:assert op(gg-np.diag(np.diag(gg)))>1e-6;inc('truly_nondiagonal_escape_grams')
    print('PASS: independent actual defect-register algebra and finite counterexamples')
    print('; '.join(f'{k}={count[k]}' for k in sorted(count)))
    print('Rational complete trajectory/delay identities and dense complex polar tests only, not a proof of native asymptotic orbit estimates.')

if __name__=='__main__':main()
