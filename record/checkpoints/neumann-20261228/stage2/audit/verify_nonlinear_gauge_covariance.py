#!/usr/bin/env python3
"""Finite nonlinear gauge/second-singular-value guards; no large-N proof."""
import itertools as it
import numpy as np
import scipy.linalg as la

def need(ok,msg):
 if not ok:raise ArithmeticError(msg)
def close(a,b,t,m):need(np.max(np.abs(np.asarray(a)-np.asarray(b)))<=t,m)
def unit(n,rng):
 A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(A);return Q @ np.diag(np.diag(R)/np.abs(np.diag(R)))
def hs(A):return la.norm(A,'fro')/len(A)**.5
def phase(v):return np.array([z/abs(z) if abs(z)>1e-14 else 1 for z in v])
def main():
 rng=np.random.default_rng(71127);spec=eigs=rough=near=direct=sharp=0
 for n in (2,3,5,8,13):
  U=unit(n,rng);V0=unit(n,rng);C=abs(U)**2;theta=la.svdvals(C-np.ones((n,n))/n)[0];q=1-(1-theta)/36;D=(V0+V0.conj().T)/2;D-=np.trace(D)*np.eye(n)/n
  E=np.diag(np.exp(1j*rng.uniform(0,2*np.pi,n)));j=(-np.arange(n))%n
  for V in [U,E@U@E.conj().T*np.exp(.3j),V0,U.conj()[np.ix_(j,j)],np.eye(n),U@np.diag([-1]+[1]*(n-1)),U@la.expm(1j*.00001*D)]:
   T=U*V.conj();sg=la.svdvals(T);need(sg[1]<q+1e-12,'second singular');l,vec=np.linalg.eig(T);inds=np.argsort(-abs(l));need(abs(l[inds[1]])<np.sqrt(q)+1e-11,'secondary eigen mod');spec+=1
   for k in inds:
    if abs(l[k])<1e-12:continue
    x=vec[:,k]*n**.5/la.norm(vec[:,k]);s=abs(l[k]);h=np.abs(x);a=h.mean();X=np.diag(x);v=l[k]/s;Er=np.diag(phase(x));lhs=hs(U@Er-v*Er@V);rhs=(4/np.sqrt(1-theta)+2**.5)*np.sqrt(max(0.,1-s));need(lhs<rhs+1e-6,'eigenvector phase extraction');need(2*(1-theta)*(1-a*a)<=4*(1-s)+1e-10,'variance');eigs+=1
   # Actual direct marked trace, incl diagonal conjugate/reflection and arbitrary V.
   if n<=5:
    zz=np.exp(2j*np.pi*np.arange(n)/n);z=zz[:,None];M=0j;A=0j
    for a,b in it.product(range(n),repeat=2):
     tu=np.trace((z**a*U)@(z**b*U));tv=np.trace((z**a*V)@(z**b*V));M+=tu*tv.conjugate()/n**2;A+=tu*tv/n**2
    close(M,np.trace(T@T),2e-13,'mark scalar chronology');W=V.conj()[np.ix_(j,j)];close(A,np.trace((U*W.conj())@(U*W.conj())),3e-13,'chiral involution');direct+=1
   for b in range(5):
    x=rng.normal(size=n)+1j*rng.normal(size=n);x*=np.sqrt(n)/np.linalg.norm(x);s=la.norm(T@x)/np.sqrt(n)
    if s<1e-12:continue
    y=T@x/s;h=np.abs(x);k=np.abs(y);a=h.mean();b0=k.mean();lo=(1-theta)*(2-a*a-b0*b0)+(a-b0)**2;full=hs(U@np.diag(h)@U.conj().T-np.diag(k))**2;need(lo<=full+1e-12 and full<=4*(1-s)+1e-12,'two-time absolute-value rigidity');rough+=1
  # Deliberately only bound chosen HS perturbation, never infer a numerical global gauge minimum.
  for ep in (.001,.0001,.00001):
   W=U@la.expm(1j*ep*D);T=U*W.conj();tr=np.sum(T)/n;T=T*np.exp(-1j*np.angle(tr));delta2=2-2*abs(tr);K=8/(1-q);l=la.eigvals(T);need(min(abs(l-1))<=(K+1)*delta2+1e-12,'quadratic lower spectral branch');near+=1
 # Explicit finite sharpness: even Fourier U, V=U diag(exp(±it)); phase midpoint attains the Hilbert-space product upper bound.
 for n in [2,4,8,16]:
  F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n);d=np.array([-1,1]*(n//2))
  for ep in [.001,.23,.7,1.3]:
   V=F@np.diag(np.exp(1j*ep*d));T=F*V.conj();close(la.svdvals(T)[1:],0,1e-13,'Fourier s2');close(np.trace(T),np.cos(ep),3e-14,'Fourier top');E=np.diag(np.exp(1j*ep*d/2));ds=hs(F-E@V@E.conj().T)**2
   # The minimizing conjugation is E, corrected below if a sign convention was inverted.
   close(ds,1-np.cos(ep),2e-13,'exact Fourier gauge metric');sharp+=1
 print(f'PASS {spec} general unitary pair spectra (35 baselines/cases), {eigs} eigenvector phase witnesses, {rough} two-time modulus inequalities, {near} HS-small Schur tests, {direct} direct common-mark/antiunitary checks, {sharp} exact-form Fourier sharpness calibrations. Finite samples only.')
if __name__=='__main__':main()
