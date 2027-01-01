#!/usr/bin/env python3
"""Bounded exact formal vacuum tests; numeric actual Feshbach/log/positive-SP identities.
Does not prove native packet hypotheses or geometric scalar-mark equivalence."""
import numpy as np
import math,json
from fractions import Fraction as F

def check(x):
    if not x: raise RuntimeError('failed')

def kron_Q(Q):return np.kron(np.eye(4,dtype=Q.dtype),Q)
def block_model(U,Bs,dtype=complex):
    # P0=block 0, transverse blocks1,2,3. There are constant offdiagonal
    # P0->1 and 3->P0, but no closed excursion except two ζ² edges 1->2->3.
    n=len(U); A0=np.zeros((4*n,4*n),dtype=dtype); A2=A0.copy()
    A0[:n,:n]=U
    for j in range(1,4):A0[j*n:(j+1)*n,j*n:(j+1)*n]=Bs[j-1]
    A0[n:2*n,:n]=Bs[3]; A0[:n,3*n:4*n]=Bs[4]
    A2[2*n:3*n,n:2*n]=Bs[5]; A2[3*n:4*n,2*n:3*n]=Bs[6]
    return [A0,np.zeros_like(A0),A2,np.zeros_like(A0)]

rng=np.random.default_rng(763102)
formal=0
for n in (1,2,3):
 for trial in range(7):
    U=np.array(rng.integers(-2,3,size=(n,n)),dtype=object)*F(1,3)
    Q=np.array(rng.integers(-2,3,size=(n,n)),dtype=object)*F(1,5)
    Bs=[np.array(rng.integers(-2,3,size=(n,n)),dtype=object)*F(1,7) for _ in range(7)]
    A=[kron_Q(Q)@z for z in block_model(U,Bs,object)]
    W=[np.eye(4*n,dtype=object)]+[np.zeros((4*n,4*n),dtype=object) for _ in range(3)]
    phys=np.eye(n,dtype=object)
    for m in range(9):
      for j in range(4):
        expected=phys if j==0 else np.zeros((n,n),dtype=object); check(np.array_equal(W[j][:n,:n],expected)); formal+=1
      W=[sum(A[i]@W[j-i] for i in range(j+1)) for j in range(4)]; phys=Q@U@phys

# Independent complex Feshbach / determinant and quartic remainder.
maxdet=0.; maxscaled=0.; detcount=0; logcount=0; maxlogratio=0.
for n in (2,4,8):
 for trial in range(4):
    U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]; Q=V@np.diag(rng.uniform(0,1,size=n))@V.conj().T
    Bs=[]
    for j in range(7):
        B=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); B*=.15/np.linalg.norm(B,2); Bs.append(B)
    Aq=[kron_Q(Q)@a for a in block_model(U,Bs)]
    for eps in (.05,.1,.2):
        A=sum(a*eps**j for j,a in enumerate(Aq)); T=A[n:,n:]
        for z in (.3+.4j,.9+.2j,1.3j,1.4):
            W=A[:n,:n]+z*A[:n,n:]@np.linalg.solve(np.eye(3*n)-z*T,A[n:,:n]);
            R=W-Q@U; scaled=float(np.linalg.norm(R,2)/eps**4);maxscaled=max(maxscaled,scaled); check(scaled<1)
            d=np.linalg.det(np.eye(4*n)-z*A); d2=np.linalg.det(np.eye(3*n)-z*T)*np.linalg.det(np.eye(n)-z*W); err=abs(d-d2)/max(1.,abs(d)); check(err<1e-10); maxdet=max(maxdet,err); detcount+=1
        # verify L2 logdet residual inequality using actual Frobenius resolvent parseval upper.
        r=.97; logs=[]; maxR=0.
        for th in np.linspace(0,2*np.pi,200,endpoint=False):
            z=r*np.exp(1j*th); W=A[:n,:n]+z*A[:n,n:]@np.linalg.solve(np.eye(3*n)-z*T,A[n:,:n]); R=W-Q@U; G=np.linalg.solve(np.eye(n)-z*Q@U,np.eye(n)); X=z*G@R; check(np.linalg.norm(X,2)<.5)
            L=sum(np.log(1-np.linalg.eigvals(X))); logs.append(abs(L)**2); maxR=max(maxR,np.linalg.norm(R,'fro')); logcount+=1
        act=math.sqrt(np.mean(logs)); bound=2*maxR*math.sqrt(n/(1-r*r)); check(act<=bound+1e-13); maxlogratio=max(maxlogratio,act/bound)

# Positive scalar ratio and low-prefix transfer, use finite coefficient recursion.
from math import log
spcount=0; maxspratio=0.
for N in (3,7,13):
 for trial in range(12):
    U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
    V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]; ee=rng.uniform(0,.8,size=N); E=V@np.diag(ee)@V.conj().T; B=(np.eye(N)-E)@U
    v=.3/N; c=1-v; s=2.; r=math.exp(-s/N); M=60
    def coeff(X):
      # log ratio coeff = -(1-c^m)Tr X^m/m
      lam=np.linalg.eigvals(X); b=np.zeros(M+1,dtype=complex)
      for m in range(1,M+1):b[m]=-(1-c**m)*sum(lam**m)/m
      arr=np.zeros(M+1,dtype=complex);arr[0]=1
      for p in range(1,M+1):arr[p]=sum(j*b[j]*arr[p-j] for j in range(1,p+1))/p
      return arr
    A1,A2=coeff(U),coeff(B); lhs=math.sqrt(sum(c**N*r**(2*p)*abs(A1[p]-A2[p])**2 for p in range(M+1)))
    bound=(.3/(math.e*s))*math.sqrt(4*log(2))*sum(np.sqrt(ee)); check(lhs<=bound+1e-12); maxspratio=max(maxspratio,lhs/bound);spcount+=1
    for theta in np.linspace(0,2*np.pi,10):
      z=r*np.exp(1j*theta)
      for X in (U,B):
        check(c**(N/2)*abs(np.linalg.det(np.eye(N)-z*X)/np.linalg.det(np.eye(N)-c*z*X))<=1+1e-12)
print(json.dumps(dict(status='PASS',exact_formal_vacuum=formal,determinant_checks=detcount,max_rel_det_error=maxdet,max_quartic_scaled=maxscaled,log_resolvent_checks=logcount,max_log_bound_ratio=maxlogratio,SP_prefix_checks=spcount,max_SP_bound_ratio=maxspratio),sort_keys=True))
