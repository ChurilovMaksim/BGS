#!/usr/bin/env python3
if not __debug__:
 raise SystemExit('Refuse optimized mode')
import numpy as np
from collections import deque
from math import sqrt,log
S=np.array([[3,4],[2,3]],dtype=np.int64); R=S.T; J=np.array([[0,1],[-1,0]],dtype=np.int64)
def e(x): return np.exp(2j*np.pi*x)
def W(N,w):
 a,b=map(int,w); j=np.arange(N)
 M=np.zeros((N,N),complex); M[j,(j+a)%N]=e(b*(j+a/2)/N)
 return M
def cat(N):
 j=np.arange(N); x,y=np.meshgrid(j,j,indexing='ij')
 return e(-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y)/N)/sqrt(N)
def reps(B):
 d=abs(round(np.linalg.det(B))); adj=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]],dtype=np.int64)
 det=round(np.linalg.det(B)); adj*=1 if det>0 else -1
 seen={}; queue=deque([(0,0)])
 while queue:
  b=np.array(queue.popleft()); k=tuple((adj@b)%d)
  if k in seen: continue
  seen[k]=b
  queue.extend([tuple(b+np.array([1,0])),tuple(b+np.array([0,1]))])
 assert len(seen)==d
 return np.array(list(seen.values())),np.array(list(seen.keys()))/d
def phase_checks():
 out=[]
 for N in (3,5,7,9,17):
  for m in (1,2,3,4):
   B=np.linalg.matrix_power(R,m)-np.eye(2,dtype=np.int64)
   b,theta=reps(B); D=len(b)
   _,x=reps(np.linalg.matrix_power(S,m)-np.eye(2,dtype=np.int64)); X=x
   U=np.linalg.matrix_power(cat(N),m)
   v=-X@J.T; a=np.rint(v@B.T).astype(np.int64)
   chi=(-1.)**(a[:,0]*a[:,1])*e(-np.einsum('ij,jk,ik->i',v,J,a)/2)
   expected=e((3*N-1)*m/8)*(chi**N)/sqrt(D)
   # Use the exact lift theta=B^{-1}b paired with the BFS b representative.
   theta_exact=np.linalg.solve(B,b.T).T
   TT=np.array([e(t@J@vv/(2*N))*np.trace(U@W(N,J@vv)) for vv,t in zip(b,theta_exact)],complex)
   FF=e(-b@X.T).T@TT/D
   err=np.max(abs(FF-expected))
   assert err<1e-10,(N,m,err)
   out.append((N,m,D,err))
 return out

def periodization():
 lam=3+2*sqrt(2); H=log(lam); Pp=(R-(1/lam)*np.eye(2))/(lam-1/lam); Pm=np.eye(2)-Pp
 rng=np.random.default_rng(42); err=0.; count=0
 for m in range(1,33):
  for _ in range(20):
   d=int(rng.integers(0,m)); ni=rng.integers(-7,8,2); nj=rng.integers(-7,8,2)
   # R^d C via exact spectral expression to avoid catastrophically ill-conditioned powers
   RdC= (lam**(d-m)*Pp-lam**(-d)*Pm)/(1-lam**(-m))
   A=-2*np.pi*(RdC@ni)@J@nj
   def q(t):
    return 2*np.pi*lam**(-t)*(Pm@ni)@J@nj if t>=0 else 2*np.pi*lam**(t)*(Pm@nj)@J@ni
   total=sum(q(d+l*m) for l in range(-100,101))
   err=max(err,abs(A-total)); count+=1
 assert err<1e-10
 return count,err
if __name__=='__main__':
 vals=phase_checks()
 print('bare exact phase m1–4, N3,5,7,9,17: tests',len(vals),'max error',max(v[-1] for v in vals))
 print('direct periodization',periodization())
 print('exponent slack',1.2-log(3+2*sqrt(2))/2-.3)
 print('PASS literal bare finite phase and tree-edge periodicization controls')
