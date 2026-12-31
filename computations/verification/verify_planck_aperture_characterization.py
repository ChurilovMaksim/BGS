if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite algebra support for exact source 28a12f7a; no asymptotic assertion inferred."""
import json, os, sys
import numpy as np
def need(test,label):
 if not bool(test): raise RuntimeError(label)
if "--negative" in sys.argv: need(False,"intentional failed control")
rng=np.random.default_rng(12812553)
def adj(x): return x.conj().T
def tr(x): return np.trace(x)/len(x)
def unit(n): return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
count={"covariance_multiplier":0,"first_probe":0,"independent_replica":0,"wick_second_fourth":0,"single_aperture_mixed":0,"left_convolution":0,"column_dc":0,"translation_window":0,"wrong_dc_or_first_only":0}
mx=0.
for n in (3,5,7,9,13):
 z=np.exp(2j*np.pi/n);X=np.roll(np.eye(n,dtype=complex),1,axis=0);Z=np.diag(z**np.arange(n))
 ds=[(a,b) for a in range(n) for b in range(n)]; dindex={d:i for i,d in enumerate(ds)}
 def W(v):
  a,b=map(int,v);return np.exp(1j*np.pi*a*b/n)*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
 ws=np.array([W(d) for d in ds]);flat=ws.reshape(n*n,-1)/np.sqrt(n)
 def gauss(d,c):return sum(np.exp(-c*((d[0]+n*i)**2+(d[1]+n*j)**2)/n) for i in range(-4,5) for j in range(-4,5))
 phi=np.array([gauss(d,np.pi/2) for d in ds]);q=np.array([gauss(d,2*np.pi) for d in ds]);q[0]=0
 chi=np.array([[z**(p*v-q0*u) for p,q0 in ds] for u,v in ds]);be=(chi@q/n).real
 def T(V):return sum(c*W0@V@adj(W0) for c,W0 in zip(q,ws))/n
 def mat(A,B):return flat.conj()@(A@ws@adj(B)).reshape(n*n,-1).T/np.sqrt(n)
 def S(A,B):return float(np.sum(phi[:,None]*phi[None,:]*abs(mat(A,B))**2)/n)
 for i,d in enumerate(ds):
  need(np.linalg.norm(T(ws[i])-be[i]*ws[i])<4e-11,"covariance multiplier")
  count["covariance_multiplier"]+=1
 for z0 in range(35):
  V=unit(n); coeff=flat.conj()@V.ravel()/np.sqrt(n)
  A=tr(T(V)@adj(V)); need(abs(A-np.sum(be*abs(coeff)**2))<2e-11,"first probe")
  count["first_probe"]+=1
  L=mat(V,V);D=np.sum(be[:,None]*q[None,:]*abs(L)**2)/n
  E=np.sum(phi[:,None]*q[None,:]*abs(L)**2)/n
  exact_dc=(gauss((0,0),2*np.pi))/n # q0 removed entirely
  # The exact multiplier of ideal periodic Gaussian is 1/2 phi, less q0/n.
  need(abs(D-(E/2-exact_dc*q.sum()/n))<2e-11,"independent replica signed DC")
  count["column_dc"]+=1
  need(abs(np.sum(abs(L[:,0])**2)-1)<1e-12 and np.max(np.abs(L[1:,0]))<1e-12,"identity column")
  c=np.array([sum(phi[j]*phi[dindex[((d[0]+k[0])%n,(d[1]+k[1])%n)]] for j,d in enumerate(ds))/n for k in ds])
  lhs=S(V,np.eye(n)); rhs=float(np.sum(c*abs(coeff)**2))
  mx=max(mx,abs(lhs-rhs));need(abs(lhs-rhs)<2e-11,"left convolution identity")
  count["left_convolution"]+=1
  need(lhs<=np.sqrt(S(V,V)*S(np.eye(n),np.eye(n)))+1e-10,"mixed CS");count["single_aperture_mixed"]+=1
  if z0<4 and n<=7:
   # Exact finite real Hermitian covariance: ± axes paired with adjoints, not independent complex axes.
   hs=[]; seen={0}
   for i,d in enumerate(ds):
    if i in seen:continue
    j=dindex[(-d[0]%n,-d[1]%n)];seen|={i,j}
    W0=ws[i];hs.extend([np.sqrt(q[i]/(2*n))*(W0+adj(W0)),np.sqrt(q[i]/(2*n))*(W0-adj(W0))/1j])
   gs=[V@h@adj(V) for h in hs]
   DA=0j;BA=0j;AA=0j
   for h,g in zip(hs,gs):
    AA+=tr(h@g)
    for k,l in zip(hs,gs):
     dd=tr(h@l@h@l);DA+=dd
     BA+=dd+tr(h@g@k@l)+tr(h@l@k@g)
   need(abs(AA-A)<5e-11,"real Gaussian covariance first");need(abs(DA-D)<5e-11,"independent exact real Wick")
   need(abs(BA-(D+2*np.real(tr((T(V)@adj(V))@(T(V)@adj(V))))))<1e-10,"same Gaussian third pairing")
   count["independent_replica"]+=1;count["wick_second_fourth"]+=1
# Exact interval occupancy of deterministic Weyl translations.
for n in (41,101,1009,1681,68921):
 a=int(np.sqrt(n)); widths=(1,2,4,8)
 for D0 in widths:
  R=D0*np.sqrt(n)
  for _ in range(45):
   A=int(rng.integers(-20*n,20*n)); T0=int(rng.integers(1,min(3*n,50000)))
   m=np.arange(A+1,A+T0+1,dtype=np.int64); rem=(m*a)%n
   hit=int(np.sum(np.minimum(rem,n-rem)<=R))
   bound=(T0*a/n+2+2*R/n)*(2*R/a+2)
   need(hit<=bound+1e-8,"translation interval strips");count["translation_window"]+=1
 # Diagonal Ad Weyl has S invariant; nonzero full Planck return despite single first probe.
 phi=np.array([sum(np.exp(-np.pi*(d+n*j)**2/(2*n)) for j in range(-2,3)) for d in range(n)])
 s0=(np.sum(phi**2)**2)/n
 need(s0>=1-1e-10,"exact Weyl S0 obstruction")
 count["wrong_dc_or_first_only"]+=1
need(count["wick_second_fourth"]>0 and count["translation_window"]==900,"coverage")
print(json.dumps({"result":"PASS","source_sha256":"28a12f7aa4aff0b9ae47a1b6041efd217a0fb3ea023933f4f8cf9170a0cd5b55","controls":count,"max_left_convolution_error":mx},indent=2,sort_keys=True))
