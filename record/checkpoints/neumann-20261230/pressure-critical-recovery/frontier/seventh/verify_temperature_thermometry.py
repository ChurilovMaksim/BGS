"""Finite author checks on the NEW temperature statements, in addition to the prior physical Fourier verifier."""
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit("finite verifier requires unoptimized Python")
import json,math
from collections import Counter
import mpmath as mp
import numpy as np
mp.mp.dps=520
C=Counter();worst={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def err(k,x,b):
 v=abs(x);worst[k]=max(worst.get(k,mp.mpf(0)),mp.mpf(v));ck(k,v<b)
p=mp.mpf;T=p('1e-80');ka=T/(2*mp.pi);L=-441*mp.pi**2/(5*mp.sqrt(2))*ka
R=p('1e55');F=p('6e12');err1=p('5.5e30')*T*T
ck('actual-homoclinic-disk-first-order',err1<p('1e-129'))
ck('actual-complex-temperature-bidisk',100*(p('1e12')*T*R+p('1e4')*p('1e-14'))<p('1e-5'))
ck('character-derivative-Cauchy',p('.06')/p('1e-14')==F)
u=1/R
ck('quadratic-remainder-uniform',F/R**2/(1-u)<p('6.1e-98'))
ck('derivative-remainder-uniform',F/R**2*(2-u)/(1-u)**2<p('1.3e-97'))
ck('thermal-slope-Cauchy-error',F/R**2/(1-u)+err1<p('6.2e-98'))
lo=p('1.8e-156');hi=p('2.1e-156');E=p('2e-97')
ck('full-complex-slope-worstcase',lo<2*(L**2-2*abs(L)*E-E**2)<2*(L**2+2*abs(L)*E+E**2)<hi)
ck('numerical-half-energy-separation',(p('315.1')**2<10**5<600**2 and p('299')**2>5*10**4))
# Adversarial entire-in-disk complex residuals at the actual physical scales: g(1)=L exactly.
# These are analytic-test functions in the certified envelopes, NOT claimed to be a recomputation of the full Gibbs measure.
ts=[p(0),p('1e-195'),p('1e-100'),p('1e-15'),p('.007'),p('.27'),p('.5'),p('.912'),p(1)]
for phase in range(17):
 A=F/(6*R**2)*mp.exp(2j*mp.pi*phase/17);q=mp.exp(2j*mp.pi*phase/19)/(2*R)
 c=L-A/(1-q); g=lambda a:c*a+A*a*a/(1-q*a)
 gp=lambda a:c+A*a*(2-q*a)/(1-q*a)**2
 m=lambda a:abs(g(a))**2
 for a in ts:
  if a:
   slope=2*mp.re(mp.conj(g(a)/a)*gp(a))
   ck('positive-derivative-all-the-way-to-zero',lo<slope<hi)
  for b in [a+p('1e-120'),(1+a)/2,1]:
   if b>1 or b<=a:continue
   sec=(m(b)-m(a))/(b*b-a*a)
   ck('arbitrarily-close-real-temperature-secant',lo/2<sec<hi/2)
  err('literal-endpoint-first-jet-on-extreme-analytic-family',g(1)-L,p('1e-550'))
 ck('full-half-versus-energy-test',m(p('.5'))<10**5*ka**2<m(p(1)) and m(p('.5'))>5*10**4*ka**2)
# Uniform real-value error alone has no derivative control: actual scaled amplitude but an oscillatory tiny error.
amp=p('1e-130');omega=p('1e62')
x=2*mp.pi*mp.floor(omega/(4*mp.pi))/omega
ck('negative-control-real-value-bound-does-not-control-derivative',abs(amp*mp.sin(omega*x))<p('1e-129') and amp*omega>abs(L)*100)
# Exact same finite structural period group (not independent clocks). Nontrivial Gibbs comparator forcing
# exercises power likelihood/translation on the true roots; not mistaken for literal finite-h amplitudes.
S=np.array([[3,4],[2,3]],dtype=np.int64)
def torus(m):
 A=np.linalg.matrix_power(S,m)-np.eye(2,dtype=np.int64);D=abs(int(A[0,0]*A[1,1]-A[0,1]*A[1,0]));adj=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]])
 v=[(0,0)];seen=set(v)
 for x in v:
  for c in adj.T:
   y=tuple((np.array(x)+c)%D)
   if y not in seen:seen.add(y);v.append(y)
 assert len(v)==D
 return D,np.array(v),{x:i for i,x in enumerate(v)}
for m in [2,3,4]:
 D,G,idx=torus(m);V=G.copy();A=np.zeros(D)
 for i in range(m):
  y=2*np.pi*V/D;A+=.53*np.cos(7*y[:,0])+.37*np.sin(y[:,0]-2*y[:,1])+.11*np.cos(y[:,1]);V=V@S.T%D
 for j in [1,3,D//2,D-1]:
  sh=G[j];minus=np.array([idx[tuple(t)] for t in (G-sh)%D]);delta=A[minus]-A
  for a in [0,.013,.25,.5,.75,.9,1]:
   w=np.exp(a*A);w/=sum(w)
   err('exact-powered-homoclinic-density-ratio',np.max(abs(w[minus]-w*np.exp(a*delta))),1e-13)
   for k in [(7,0),(1,-1),(0,1),(-2,3)]:
    ch=np.exp(-2j*np.pi*(G@np.array(k))/D);rot=np.exp(-2j*np.pi*np.dot(sh,k)/D)
    err('translated-RN-identity-nonreal-Fourier',(w*np.exp(a*delta))@ch-rot*(w@ch),1e-13)
    # actual finite difference-pushforward moment evaluated by an independent shifted Fourier basis
    z=w@ch
    err('independent-difference-pair-moment',sum(w*ch)*sum(w/ch)-abs(z)**2,9e-14)
  if np.ptp(delta)>.3:
   # Raising the finite *normalized measure* pointwise without renormalizing is not the RN proof.
   w=np.exp(A);w/=sum(w)
   ck('wrong-powered-probability-without-normalization',abs(sum(np.sqrt(w))-1)>.3)
# Distinct thermodynamic means yield actual finite TV/Hellinger implications, using exact Bernoulli comparators.
for n in [12,47,105,209]:
 for a,b in [(.2,.65),(.39,.55),(.1,.83)]:
  from math import comb
  i=np.arange(n+1);p1=np.array([comb(n,j)*a**j*(1-a)**(n-j) for j in i]);p2=np.array([comb(n,j)*b**j*(1-b)**(n-j) for j in i])
  event=i/n>(a+b)/2;ea=sum(p1[event]);eb=sum(p2[~event]);aff=sum(np.sqrt(p1*p2));tv=sum(abs(p1-p2))/2
  ck('midpoint-classifier-TV-loss',tv+5e-14>=max(0,1-ea-eb))
  ck('midpoint-classifier-Hellinger-loss',aff<=np.sqrt(ea*(1-eb))+np.sqrt(eb*(1-ea))+1e-13)
print(json.dumps({'total':sum(C.values()),'cases':dict(sorted(C.items())),'worst_errors':{k:mp.nstr(v,5) for k,v in sorted(worst.items())},'actual_2L2':mp.nstr(2*L**2,27),'scope':'new 520-digit actual thermal constants and analytic envelopes, finite exact-root Gibbs/RN and classifier algebra; complements separate original physical Hamiltonian verifier; does not numerically extrapolate microscopic BGS'},indent=2,sort_keys=True))
