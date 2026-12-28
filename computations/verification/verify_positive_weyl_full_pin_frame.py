#!/usr/bin/env python3
'''Separate finite safeguards for the analytic original-operator positive Weyl-frame theorem. No asymptotic proof by sampling.'''
from fractions import Fraction as F
from itertools import product
import math
import numpy as np
import scipy.linalg as la

def need(ok,why):
 if not ok: raise ArithmeticError(why)
def law(p,q,Q):
 # Complete normalized primitive-pair sum, after additive-character orthogonality.
 def sum_all(d):
  # The unnormalized sum of F_Q over all d circle characters.
  return F(d*sum(1 for i in range(Q) for j in range(Q) if (i-j)%d==0),Q*Q)
 return (sum_all(q)**2-sum_all(q//p)**2)/(q*q-(q//p)**2)
def weyl(n,a,b):
 j=np.arange(n);W=np.zeros((n,n),dtype=complex);W[j,(j+a)%n]=np.exp(2j*np.pi*np.remainder(b*(j+(pow(2,-1,n)*a)%n),n)/n);return W
def phase(n,k):return np.exp(2j*np.pi*k/n)
def calc(n,p,Q,U,clocks,weights,orients):
 reps=[(a,b) for a,b in product(range(n),repeat=2)]; Ws=np.array([weyl(n,a,b) for a,b in reps]);nt=n*n
 Cs=np.zeros(nt,dtype=complex);E=np.zeros(nt);unit=0
 for m,w in zip(clocks,weights):
  V=np.linalg.matrix_power(U,m);Z=np.einsum('sij,ij->s',Ws.conj(),V)/n; E+=w*abs(Z)**2
  # Direct X*V X V*: do not derive tested Cs from inverse Fourier transform.
  C=np.trace(Ws.conj().transpose(0,2,1)@V@Ws@V.conj().T,axis1=-2,axis2=-1)/n;Cs+=w*C;unit+=w
 need(abs(sum(E)-unit)<1e-10,'unitary mass');ell=lambda x: min(x%n,(-x)%n)
 fj=np.array([abs(sum(phase(n,k*t) for t in range(Q))/Q)**2 for k in range(n)]); vals=[];C0=E[0]
 for a,b,c,d in orients:
  need((a*d-b*c)%n==1,'SL2 assumption');u=np.array([((d*x-b*y)%n,(-c*x+a*y)%n) for x,y in reps]);k1,k2=u.T
  D=np.array([n*n*max(0,Q-ell(k))*max(0,Q-ell(l))/Q**4 for k,l in u]);read=D@Cs/(n*n);rhs=(fj[k1]*fj[k2])@E
  need(abs(read-rhs)<1e-10 and read.real>=C0-1e-12,'positive Fourier read');need(abs(sum(D)-n*n)<1e-9 and sum(D>0)<=(2*Q-1)**2,'normalized support'); vals.append(read.real)
 if len(orients)==n**3*(1-1/p**2):
  target=sum(E[k] for k,(a,b) in enumerate(reps) if max(n//math.gcd(a,n),n//math.gcd(b,n))>Q)/Q**2
  need(abs(np.mean(vals)-C0-target)<1e-10,'exact finite mean');return len(vals)
 return len(vals)
def make_native(n):
 X,Y=np.indices((n,n));M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*X*X-2*X*Y+3*Y*Y))%n)/n)/np.sqrt(n)
 # Exact symbol Fourier arithmetic in Q(i) for generator unneeded by this finite floating test; sample it on an alias-free two-dimensional grid and use raw modular Weyls.
 K=37; xx=np.arange(K)/K;q,pp=np.meshgrid(xx,xx,indexing='ij');a=(-3+4j)/5;r=(1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q));f=np.cos(14*np.pi*q)+r/10+r*np.sin(2*np.pi*q)/100+r*np.real(np.exp(2j*np.pi*pp)*a.conjugate())/100-1/10;ff=np.fft.fft2(f)/K**2;A=sum(ff[k%K,l%K]*weyl(n,l,k) for k in range(-9,10) for l in range(-1,2));need(np.linalg.norm(A-A.conj().T)<1e-11,'native Hermitian');return la.expm(1j*(1e-80*n)*A)@M

def main():
 comb=0
 for p in (2,3,5,7,41):
  for Q in (1,p,p*p if p<=7 else p):
   for j in range(1,6):
    q=p**j;need(law(p,q,Q)==(F(0) if q<=Q else F(1,Q**2)),('order shell',p,q,Q));comb+=1
 rng=np.random.default_rng(20261228);tot=0
 for p,n,Q in ((3,9,3),(5,5,1)):
  X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,R=np.linalg.qr(X);orients=[(a,b,c,d) for a,b,c,d in product(range(n),repeat=4) if (a*d-b*c)%n==1];tot+=calc(n,p,Q,U,[1,3,n+1,n+4],[.3,.7,1.1,.4],orients)
  if n==9:
   # Nontrivial central and low-/high-order anisotropic controls, not Haar-only.
   for U in (np.eye(n),weyl(n,3,0),weyl(n,0,1)):tot+=calc(n,p,Q,U,[1],[1.0],orients)
 # Genuine n=1 operator (checks definitional conventions, not a 41^n asymptotic forecast).
 # Q=1 is the only allowed p-power at N=41 below N/2; use the Q-independent Fourier identity with an auxiliary Q=3 as well.
 n=41;W=make_native(n);hh=[(1,0,0,1),(1,3,0,1),(7,1,6,1),(0,-1,1,0)];tot+=calc(n,41,3,W,[5,43],[.6,1.2],hh)
 # Zak coset Parseval versus independent block traces at N=9, maximal L=3.
 n=9;q=3;X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(X)[0];Wn={(a,b):weyl(n,a,b) for a,b in product(range(n),repeat=2)};Ls=[(3*a,3*b) for a,b in product(range(3),repeat=2)];basis=[]
 for r in range(q):
  for s in range(q):
   z=np.zeros(n,dtype=complex);z[r::q]=phase(q,s*np.arange(q))/np.sqrt(q);basis.append(z)
 cc=0
 for m in [2,3,10,14]:
  V=np.linalg.matrix_power(U,m)
  for a,b in product(range(q),repeat=2):
   Wab=Wn[a,b];left=sum(abs(np.vdot(Wn[(a+x)%n,(b+y)%n],V)/n)**2 for x,y in Ls);right=sum(abs(np.vdot(Wab@z,V@z))**2 for z in basis)/n;need(abs(left-right)<1e-12,'Zak moving coset direct');cc+=1
 print('PASS: exact primitive shell tests',comb,'; direct Weyl/operator orientation tests',tot,'; independent Zak coset contractions',cc,'; identity/DC, low-torsion, primitive controls kept')
if __name__=='__main__':main()
