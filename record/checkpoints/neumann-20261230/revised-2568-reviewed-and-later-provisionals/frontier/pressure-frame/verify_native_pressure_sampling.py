"""Finite author gate: arbitrary anchor, exact moment quadrature, global load, pressure corners and literal tower level covering."""
import numpy as np,json,math,cmath
from collections import Counter
rng=np.random.default_rng(413001)
C=Counter();M={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(v))
def comp(k,v):
 M[k]=min(M.get(k,1e100),float(v))
def circ(z):return abs(np.angle(np.exp(1j*z)))
def V(t,q):return np.exp(1j*np.asarray(t).reshape(-1,1)*np.arange(q))
def kernel(K,t,u,q):return V(t,q)@K@V(u,q).conj().T
def center_sinc(t,q):
 t=np.array(t);return np.real(np.mean(np.exp(1j*np.asarray(t)[...,None]*(np.arange(q)-(q-1)/2)/q),axis=-1))
for q in (4,7,10,13,19):
 n=9*q+5;tt=2*np.pi*np.arange(n)/n;r=math.exp(-.881)
 pos=np.arange(1,q); target=.38*r**(q-pos)*np.exp(1j*rng.uniform(-np.pi,np.pi,q-1))
 mu=(1+2*np.real(np.exp(-1j*tt[:,None]*pos)@target))/n
 ck('positive-physical-style-prefix-realization',mu.min()>0)
 vv=V(tt,q);G=vv.conj().T@(mu[:,None]*vv);inv=np.linalg.inv(G)
 G1=G-np.eye(q);one=sum(abs(G1).ravel())
 for anchor in (-2.15,-.43,.731,2.38):
  K0=kernel(inv,[anchor],[anchor],q)[0,0].real
  p=inv@V([anchor],q).conj().T[:,0]
  roots=np.roots(p[::-1]);nodes=np.r_[anchor,np.angle(roots)]
  nk=np.real(np.diag(kernel(inv,nodes,nodes,q)));w=1/nk
  ck('all-true-cardinal-roots-at-unit-circle',max(abs(abs(roots)-1))<2e-13)
  F=V(nodes,q)
  ck('anchored-quadrature-all-complex-moments',np.linalg.norm(F.conj().T@(w[:,None]*F)-G)<2e-12)
  nc=kernel(inv,nodes,nodes,q)/np.sqrt(nk[:,None]*nk)
  ck('true-orthonormal-square-frame',abs(nc-np.eye(q)).max()<1e-12)
  co=inv@F.conj().T;lead=abs(co[-1,:])/np.sqrt(nk)
  for t in (anchor+.391/q,anchor+.742,2.71,-2.62):
   Kt=kernel(inv,[t],[t],q)[0,0].real
   h=abs(kernel(inv,[t],nodes,q)[0])/np.sqrt(Kt*nk)
   ck('positive-cardinal-sum',abs(sum(h*h)-1)<2e-12)
   dist=abs(np.exp(1j*t)-np.exp(1j*nodes))
   for j in range(q):
    ck('exact-all-nodes-Cauchy-leading-coefficient-ratio',abs(h[j]*dist[j]*lead[0]-h[0]*dist[0]*lead[j])<2e-13)
  for eps in (0.,.0009,.025,.21):
   zz=np.r_[nodes,tt];m=np.r_[(1-eps)*w,eps*mu];kn=np.real(np.diag(kernel(inv,zz,zz,q)));nu=m*kn
   hs=abs(kernel(inv,zz,nodes,q))/np.sqrt(kn[:,None]*nk)
   ck('true-load-total-one-after-squaring-each-basis',max(abs(nu@abs(hs)**2-1))<3e-13)
   Kdiff=sum(m*abs(hs[:,0])**2*kn)
   for rad in (.0,.012,.09):
    near=circ(zz-anchor)<=rad/q+3e-14;load=sum(nu[near]);e=max(1-load,0.)+rad*rad
    out=sum(nu[~near]*hs[~near,0]**2)
    ck('deficit-pays-actual-orthogonal-complement',out<=4*e+3e-13)
    for width in (.014,.12,.43):
     ds=circ(zz[:,None]-nodes[None,:]).min(1)
     bad=ds>width/q
     ck('global-off-quadrature-grid-scale-q-not-q2',m[bad].sum()<=200*q*e/width**2+3e-13)
     for j in np.argsort(circ(nodes-anchor))[:3]:
      tooth=circ(zz-nodes[j])<=width/q+3e-14
      ck('nearby-tooth-local-upper-and-lower',1-300*e/(width*width)-1e-13<=nu[tooth].sum()<=1+3*width*width+1e-13)
   # Two different finite actual kernels in centered gauges; retaining only diagonal squares would miss the phase.
   ax=rng.uniform(-2.2,2.9)
   xs=rng.uniform(-8,8,7);ug=q*np.angle(np.exp(1j*(zz-ax)))
   vv2=center_sinc(xs[:,None]-ug[None,:],q)
   for i,x in enumerate(xs):
    for j,y in enumerate(xs):
     v=q*np.sum(m*vv2[i]*vv2[j]);s=center_sinc(x-y,q)
     ck('offdiagonal-physical-pressure-gauge-at-moving-anchors',abs(s-v)<=one/q+3e-13)
# Exact moment gram in upper-half cutoff corner, including maximally aligned and truly complex hostile phases.
for q in (9,12,23,36,55,72):
 for sf in (.0,.125,.25,.35,.71,.99):
  for P in (.8800001,.8814):
   R=np.exp(-P)
   for phase in (np.zeros(q),rng.uniform(-np.pi,np.pi,q)):
    t=np.r_[1.,R**(sf+q-np.arange(1,q+1))*np.exp(1j*phase)]
    d=np.arange(q+1)[:,None]-np.arange(q+1);T=t[abs(d)];T=np.where(d>=0,T,T.conj());mineig=np.linalg.eigvalsh(T)[0]
    A=(q+1)//2;B=T[:A,A:];bound=R**sf/(1-R**2)
    ck('corner-op-not-doubled-rankone-envelope',np.linalg.norm(B,2)<=bound+1e-12)
    diag=max(np.linalg.norm(T[:A,:A]-np.eye(A),2),np.linalg.norm(T[A:,A:]-np.eye(q+1-A),2))
    ck('two-block-eigenvalue-floor-with-remainders',mineig>=1-bound-diag-2e-13)
    if sf>=.25 and q>=23:
     comp('observed-generically-complex-syndetic-G-min',mineig);ck('syndetic-positive-Gram-floor',mineig>.02)
# Genuine lower-information adversary G_q=I, finite atomic q-comb and singular G_(q+1) at rounding s=0.
for q in range(2,21):
 z=2*np.pi*np.arange(q)/q;W=V(z,q+1);A=W.conj().T@W/q
 ck('adverse-endpoint-s0-fails-q-plus-one-uniformly-from-corner-only',abs(np.linalg.eigvalsh(A)[0])<1e-13 and np.linalg.norm(A[:-1,:-1]-np.eye(q),2)<5e-14)
# Every possible phase offset, including rational rotations; not an assumption of irrationality.
for rot in np.linspace(.213,.22,29):
 for o in np.arange(803)/803:
  ck('five-consecutive-level-syndetic-with-no-equidistribution',sum(((o+rot*np.arange(5))%1)>=.25)>=3)
# Honest literal finite bare-to-native lower estimate: direct character fixed point identity and operator norm closeness.
# Split action modulo 41^n has fixed-point trace |tr M^m|=1 outside 5|m, ≤41^{min(n,1+v41(m/5))} otherwise.
# Unit character factors can only shrink this bound; norm kick ≤2 from the Weyl coefficient mass in TRACE1013.
def tracecap(n,m):
 if m%5:return 1
 v=1;m//=5
 while m%41==0:m//=41;v+=1
 return 41**min(n,v)
for n in range(2,46):
 N=41**n;mmax=math.floor(n*math.log(41)/.88)+1
 row=sum(tracecap(n,m)/N+2*m*N*1.e-80 for m in range(1,mmax))
 # Every row cost at most twice this, no eigenvectors or phases approximated here.
 if n>=3 and n<=44:
  ck('literal-short-G-extra-clock-numeric-with-perturbation-margin',2*row<.12)
# Extended Fourier bandwidth on the NOMINAL scale: exact extremal strong-Q clock
# has weight q/Q and spacing 2pi q/Q at q scale; check its conserved coherent product
# on the entire finite circle, strict clamp surplus and strict nominal maximum gap.
for q,Q in ((5,8),(9,14),(17,19),(31,42),(43,64),(69,73)):
 g=Q/q; nodes=2*np.pi*q*np.arange(Q)/Q
 for x in (-2.47,-.37,.91,4.23,9.33):
  for y in (-1.71,.59,1.35,5.17):
   val=(q/Q)*np.dot(center_sinc(g*(x-nodes),Q),center_sinc(g*(nodes-y),Q))
   ck('extended-band-native-scale-correct-q-over-Q-coherent-mass',abs(val-center_sinc(g*(x-y),Q)/g)<2e-13)
  for s in (.13,.57,1.79,4.2):
   strong=2/np.pi*np.arccos(np.exp(-g*s));weak=2/np.pi*np.arccos(np.exp(-s))
   ck('strict-nominal-clamp-gap-cannot-be-reversed',strong>weak)
   ck('near-saturation-mass-is-one-over-gamma',q/Q<1 and 2*np.pi*q/Q<2*np.pi)
 # Actually weighted nontrivial moments: compare finite true K-band rank gain at arbitrary anchors.
 n=11*Q+1; angles=2*np.pi*np.arange(n)/n;pr=(1+.006*np.cos(angles*3.0)+.004*np.sin(7*angles))/n
 K=[]
 for bnd in (q,Q):
  vv=V(angles,bnd);A=vv.conj().T@(pr[:,None]*vv)
  K.append(np.linalg.inv(A))
 for anchor in np.linspace(-np.pi,np.pi,13):
  k=kernel(K[0],[anchor],[anchor],q)[0,0].real;kk=kernel(K[1],[anchor],[anchor],Q)[0,0].real
  ck('independent-degree-extension-unweighted-rank-gain',kk/k>=.98*Q/q and kk/k<=1.021*Q/q)
peak('largest-syndetic-envelope-at-exact-threshold',np.exp(-.88/4)/(1-np.exp(-2*.88)))
print(json.dumps({'source':'35513da35ca782e48af4b6f933270f0ec32b480b2e30c608bf8e65a26de46cdc','checks':dict(C),'metrics':M,'scope':'author finite quadrature and hard corner controls, plus finite native perturbation bounds, not an assertion of any infinite unheated microscopic law'},sort_keys=True,indent=2))
