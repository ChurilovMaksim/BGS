"""Finite full/nonstationary positive gap identities, Fejer shifted-block and physical compression controls."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json

def main():
 rng=np.random.default_rng(411883);fejer=compress=poisson=trunc=rank=haar=0;worst=0.;wr=0.
 for n in (3,5,7,9,12,16):
  for typ in range(5):
   th=(2*np.pi*np.arange(n)/n if typ==0 else rng.random(n)*2*np.pi if typ==1 else rng.integers(0,max(1,n//3),size=n)*2*np.pi/max(1,n//3) if typ==2 else rng.normal(0,.01,n) if typ==3 else np.zeros(n))
   l=np.exp(1j*th);V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];U=(V*l)@V.conj().T;W=np.kron(U,U.conj());Q=np.array([i for i in range(n*n) if i%(n+1)]);S=np.eye(n*n)-(W+W.conj().T)/2;SQ=S[np.ix_(Q,Q)];evale=np.maximum(0,np.linalg.eigvalsh(SQ));gap=th[:,None]-th[None,:];unit=np.exp(1j*gap);A=1-np.cos(gap);M=800
   ms=np.arange(-M,M+1);t=np.abs(np.mean(np.exp(1j*th[:,None]*ms[None,:]),axis=0))**2
   for H in (2,3,7,21,80,170):
    z=np.arange(-(H-1),H);wt=1-abs(z)/H;den=np.dot(wt,t[z+M])
    for j in (-310,-14,0,50,203,430):
     assert np.dot(wt,t[z+j+M])<=den+1e-10;f=len(z)
     k=H//2;assert t[M+j:M+j+k].sum()<=2*den+1e-10;fejer+=2
   for a in (.013,.08,.2,.9,2.,4.):
    b=a*n;s=np.sqrt(1+b*b);r=(s-1)/(s+1);AR=np.mean((r*unit/(1-r*unit)).real);lhs=a/n*np.sum(1/(1+0.5*b*b*A));rhs=b/s*(1+2*AR);worst=max(worst,abs(lhs-rhs));assert abs(lhs-rhs)<1e-9;poisson+=1
    pQ=a/n*np.sum(1/(1+b*b*evale/2));assert -1e-10<=lhs-pQ<=a+1e-10;compress+=1
    # Rank-linear PSD surgery on physical offdiagonal metric without invertibility.
    v=rng.normal(size=(len(Q),min(n,len(Q))))+1j*rng.normal(size=(len(Q),min(n,len(Q))));SU=SQ+v@v.conj().T/n;e=np.maximum(0,np.linalg.eigvalsh(SU));pS=a/n*np.sum(1/(1+b*b*e/2));assert -1e-10<=pQ-pS<=a+1e-10;rank+=1
    # Same frozen physical spectral seed direct complete renewal up to 100 dates. Analytic upper total raw bound estimated exactly via pair formula.
    w=rng.dirichlet(np.ones(n));zq=np.outer(w,w);AA=np.sum(zq*(r*unit/(1-r*unit)).real);v=[1+0j];bs=[0j]
    for m in range(1,101):v.append(np.dot(w,l**m));bs.append(v[m]-sum(bs[j]*v[m-j] for j in range(1,m)))
    val=sum(r**m*abs(bs[m])**2 for m in range(1,101));assert val<=4*AA+1e-9;haar+=1;wr=max(wr,float(val/max(1e-12,4*AA)))
   for width in (.05,.2,.45):
    H=max(2,int(width*n));eta=np.sum(t[M+1:M+H+1]);# direct Fejer based per-block tail majorant
    for a in (.02,.1,.3):
     s=np.sqrt(1+(a*n)**2);r=(s-1)/(s+1);j0=H+1;exact=np.sum(t[M+j0:]*r**np.arange(j0,M+1));h=max(1,H//2);cap=2*(1+2*eta)*r**H/(1-r**h);assert exact<=cap+1e-9;trunc+=1
 print(json.dumps(dict(full_positive_poisson_trace=poisson,physical_rankN_compressions=compress,positive_rankN_perturbations=rank,shifted_positive_Fejer_block_tests=fejer,all_clock_tail_block_diagnostics=trunc,frozen_port_complete_renewal_bounds=haar,maximum_Poisson_trace_error=worst,maximum_normalized_return_bound=wr),sort_keys=True))
if __name__=='__main__':main()
