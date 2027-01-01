#!/usr/bin/env python3
import json, hashlib, numpy as np
from pathlib import Path
if not __debug__: raise RuntimeError('optimized execution forbidden')
rng=np.random.default_rng(20270101)
counts={k:0 for k in ['core','gram','unitary_alignment','resolvent','weighted_absolute','weighted_relative','trace_gram','parallel_sum','order','fixed','full_rank','adverse']}
I=lambda d:np.eye(d,dtype=complex)
HS=lambda X:np.linalg.norm(X,'fro')
OP=lambda X:np.linalg.norm(X,2)
TN=lambda X:np.linalg.svd(X,compute_uv=False).sum()

def sqrt_psd(X):
    v,U=np.linalg.eigh((X+X.conj().T)/2)
    assert v.min()>-1e-8
    return (U*np.sqrt(np.maximum(v,0)))@U.conj().T

def Cmake(d):
    X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return X*(rng.uniform(.01,.95)/OP(X))

def coords(C):
    A=I(len(C))-C; S=A+A.conj().T; Sh=sqrt_psd(S); Shi=np.linalg.inv(Sh)
    B=Shi@((A-A.conj().T)/1j)@Shi; L=Shi@A.conj().T; H=L.conj().T@L
    return B,L,H,sqrt_psd(I(len(C))-H),S,A

def K(B,c):
    P=(1+c)*I(len(B))-1j*(1-c)*B
    return (1-abs(c))*(I(len(B))-1j*B)@np.linalg.inv(P), P

def frame(B,L,D0,c):
    kc,P=K(B,c); s=(1-abs(c))**2/abs(1-c)**2
    return np.vstack([np.sqrt(s)*D0,kc@L]),kc,P,s

def direct(C,c):
    B,L,H,D0,S,A=coords(C); Hh=sqrt_psd(H); Hhi=np.linalg.inv(Hh)
    V=I(len(C))-Hhi@A@Hhi; assert OP(V.conj().T@V-I(len(C)))<2e-8; counts['core']+=1
    Z=np.linalg.inv(I(len(C))-c*V); s=(1-abs(c))**2/abs(1-c)**2
    return s*(I(len(C))-H)+(1-abs(c))**2*Hh@Z.conj().T@Z@Hh

def close(A,B,tol=2e-8): return HS(A-B)<=tol*(1+HS(A)+HS(B))
for d in range(1,10):
 for iteration in range(32):
    C,Cp=Cmake(d),Cmake(d); B,L,H,D0,S,A=coords(C); Bp,Lp,Hp,D0p,Sp,Ap=coords(Cp)
    E=Bp-B
    for r in [.1,.5,.9,.99,.9999]:
     for shift in [-2.,0.,1.4]:
      c=r*np.exp(1j*shift*(1-r)); M=abs(1-c)/(1-r)
      Y,k,p,s=frame(B,L,D0,c); Yp,kp,pp,sp=frame(Bp,Lp,D0p,c)
      G=Y.conj().T@Y; Gp=Yp.conj().T@Yp
      assert close(G,direct(C,c)); counts['gram']+=1
      assert np.linalg.eigvalsh(G).min()>-1e-10 and np.linalg.eigvalsh(G).max()<1+1e-10
      J,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
      Yj,_,_,_=frame(J@B@J.conj().T,J@L,D0,c)
      assert close(Yj.conj().T@Yj,G);counts['unitary_alignment']+=1
      assert OP(np.linalg.inv(p))<=abs(1-c)/(1-r*r)+1e-10;counts['resolvent']+=1
      lhs=HS((kp-k)@L); absbound=2*r*(1-r)*OP(np.linalg.inv(pp))*HS(E@np.linalg.inv(p)@L)
      assert lhs<=absbound+1e-10;counts['weighted_absolute']+=1
      rel=2*r*M/(1+r)*OP(E@np.linalg.inv(I(d)-1j*B))*HS(k@L)
      assert lhs<=rel+1e-10;counts['weighted_relative']+=1
      e=np.sqrt(s)*HS(D0p-D0)+HS(Lp-L)+absbound
      assert TN(Gp-G)<=(2*HS(Y)+e)*e+1e-9;counts['trace_gram']+=1
      if shift==0:
       alpha=(1-r)**2/r
       parallel=np.linalg.inv(np.linalg.inv(H)+alpha*np.linalg.inv(S))
       assert close(I(d)-G,parallel);counts['parallel_sum']+=1
       Jp=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); Jp=Jp@Jp.conj().T*.1
       parallel2=np.linalg.inv(np.linalg.inv(H+Jp)+alpha*np.linalg.inv(S+Jp))
       assert np.linalg.eigvalsh(parallel2-parallel).min()>-1e-8;counts['order']+=1
       # Counterchecks: naive formulas miss the stationary defect and misorder the Cayley coordinates.
       if d>1 and OP(G-(k@L).conj().T@(k@L))>1e-4:counts['adverse']+=1
    # Fixed subspace via direct sum, with arbitrary coordinate B on fixed block.
    Bd=np.zeros((d+1,d+1),complex);Ld=Bd.copy();Dd=Bd.copy();Bd[:d,:d]=B; Bd[d,d]=10000;Ld[:d,:d]=L;Dd[:d,:d]=D0;Dd[d,d]=1
    c=.97*np.exp(.02j);yd,_,_,s=frame(Bd,Ld,Dd,c); y,_,_,_=frame(B,L,D0,c)
    assert close((yd.conj().T@yd)[:d,:d],y.conj().T@y) and abs((yd.conj().T@yd)[d,d]-s)<1e-10;counts['fixed']+=1
# Full-rank concrete family with H=I, B=bI, S=4/(1+b²)I; C is unitary scalar.
# Use N^2 exterior dimension conceptually; N nontrivial b's at b~N, others at b~1. 
# For a commuting phase deformation E=0.1 N^(1/4) I, all ranks change, benchmark trace O(N).
# Align polar L to L'=I by phase; compare transfer in normalized trace.
full=[]
for N in [100,400,1600,6400,25600]:
 r=1-1/N; E=.1*N**.25; ks=lambda b:abs((1-r)*(1-1j*b)/((1+r)-1j*(1-r)*b))**2
 trace0=N*ks(N)+(N*N-N)*ks(1); trace_delta=(N*abs(ks(N+E)-ks(N))+(N*N-N)*abs(ks(1+E)-ks(1)))/N
 assert trace0/N<2 and trace_delta<1;counts['full_rank']+=1;full.append([N,E,trace0/N,trace_delta])
# Distinct check of the wrong naive raw-operator-norm metric in the known high-conditioning example.
for eps in [1e-1,1e-2,1e-3]:
 D=np.diag([1,eps]); C=I(2)-D@np.array([[.5,.25],[0,.5]])@D; Cp=I(2)-D@np.eye(2)*.5@D
 B,L,H,D0,S,A=coords(C); Bp,Lp,Hp,D0p,Sp,Ap=coords(Cp)
 assert abs(OP(C-Cp)-eps/4)<1e-12
 f=direct(C,.999); g=direct(Cp,.999)
 assert abs((f-g)[0,0])>.01;counts['adverse']+=1
result={'counts':counts,'full_rank_scaling':full,'proof_sha256':hashlib.sha256((Path(__file__).parent/'weighted_cayley_transfer_stability.md').read_bytes()).hexdigest()}
print(json.dumps(result,sort_keys=True,indent=2))
