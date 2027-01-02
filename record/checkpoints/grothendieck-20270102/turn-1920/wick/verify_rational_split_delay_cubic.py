import json,numpy as np
rng=np.random.default_rng(20270102);cnt={};err={}
def chk(k,e,tol=1e-9):
 cnt[k]=cnt.get(k,0)+1;err[k]=max(err.get(k,0),float(e));assert e<=tol,(k,e,tol)
for q in (1,2,3,7,17,101,503):
 for delta in [-2*np.pi,-2*np.pi+1e-7,-3.1,-.01,0,.01,3.1415926535,2*np.pi-1e-7,2*np.pi]:
  c=np.exp(1j*delta*np.arange(q)/q);b=np.fft.fft(c)/q
  chk('DFT_reconstruction',np.max(abs(q*np.fft.ifft(b)-c)))
  chk('DFT_l1_log_bound',max(0,np.sum(abs(b))-5*np.log(2*q)))
  p=q//2
  for M in (1,q+3,2*q+7):
   th1=-delta/2;th2=delta/2;zeta=(p*th2+(q-p)*th1)/q;d=p*M//q
   lhs=np.exp(-1j*(d*th2+(M-d)*th1));rhs=np.exp(-1j*M*zeta)*c[(p*M)%q]
   chk('rational_phase',abs(lhs-rhs))
for N in [7,15]:
 th=rng.uniform(-np.pi,np.pi,N);G=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));S=(G+G.conj().T)/2
 T=5;nd=th[None,:]-th[:,None];CT=(np.exp(-1j*(T-1)*nd)-np.exp(1j*nd))*S/T
 rad=np.exp(-2/N);p_m=lambda m:np.sum(np.exp(1j*m*th));I=range(3,8);J=range(4,9)
 for p,q in [(1,2),(2,5),(3,7),(7,19)]:
  lhs=0j;rhs=0j
  for i in range(N):
   for j in range(N):
    delta=th[j]-th[i];zeta=(p*th[j]+(q-p)*th[i])/q
    b=np.fft.fft(np.exp(1j*delta*np.arange(q)/q))/q
    for m in I:
     for n in J:
      M=m+n;d=p*M//q
      lhs+=abs(CT[i,j])**2*rad**M*p_m(m)*p_m(n)*np.exp(-1j*(d*th[j]+(M-d)*th[i]))
    for k,bk in enumerate(b):
     z=zeta-2*np.pi*k*p/q
     MI=sum(rad**m*p_m(m)*np.exp(-1j*m*z) for m in I)
     MJ=sum(rad**n*p_m(n)*np.exp(-1j*n*z) for n in J)
     rhs+=abs(CT[i,j])**2*bk*MI*MJ
  chk('full_rational_balanced',abs(lhs-rhs)/N**3)
print(json.dumps({'counts':cnt,'max_error':err},sort_keys=True))
