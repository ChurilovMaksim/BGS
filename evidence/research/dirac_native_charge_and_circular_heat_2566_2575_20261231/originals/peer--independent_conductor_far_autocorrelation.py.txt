"""Independent exact toral-character tests, plus coefficient-space boundary forcing on signed chirps."""
from fractions import Fraction as Q
from collections import Counter
from math import factorial,log,exp,pi,sqrt,gcd
import json, numpy as np
C=Counter(); M={};rng=np.random.default_rng(4133901)
def ck(k,b):
 if not b: raise ArithmeticError(k)
 C[k]+=1
# Reconstruct the genuine split powers from lifted roots, separately certify every mod-41 real average via a two-sided pi bracket and a Taylor remainder.
P=41; root=[r for r in range(P) if r*r%P==2 and (3+2*r)%P==37][0]; cen=Q(3141592653589793,10**15); radius=Q(1,10**15); cs=[]
for j in range(P):
 d=min(j,P-j); y=2*cen*d/P; f=sum((-1)**k*y**(2*k)/factorial(2*k) for k in range(10)); cs.append(f+y**20/factorial(20)+2*radius*d/P)
H=sorted(set(pow(3+2*root,i,P) for i in range(5))); peak=Q(0)
for a in range(P):
 for b in range(P):
  if not (a or b):continue
  val=sum(cs[(a*h+b*pow(h,-1,P))%P] for h in H)/5;ck('certified-directed-five-point-real-part',val<Q(838,1000));peak=max(peak,val)
M['certified_mod41_real_upper']=float(peak)
for power in (2,3):
 q=P**power;rh=root;mod=P
 while mod<q:
  rh=next(rh+j*mod for j in range(P) if (rh+j*mod)**2%(mod*P)==2);mod*=P
 ell=(3+2*rh)%q;S=[pow(ell,j,q) for j in range(5*q//P)];ck('period-checked-from-true-lift',len(set(S))==5*q//P)
 for a,b in [(1,0),(0,1),(3,7),(9,9),(10,22),(41,2),(4,82),(9,4),(1,1),(1,37),(37,1)]:
  v=np.array([(a*h+b*pow(h,-1,q))%q for h in S]); surv=[]
  for residue in H:
   idx=np.flatnonzero(np.asarray(S)%P==residue); counts=np.bincount(v[idx],minlength=q).reshape(P,q//P); canc=bool(np.all(counts==counts[0]));
   if not canc:surv.append(residue)
   ck('integer-cyclotomic-last-layer-exact-cancellation',canc or (a*residue**2-b)%P==0)
  ck('true-lifts-at-most-one-surviving-mod41-class',len(surv)<=1)
  ck('direct-full-orbit-modulus',abs(np.exp(2j*np.pi*v/q).mean())<=.2+1e-13)
# Integer Gaussian correlations and Walsh components on K, no FFT and no quadrature in this test.
for A,B in ((8,12),(12,16),(20,8)):
 X=np.array([(i,j) for i in range(A) for j in range(B)]); z=rng.integers(-7,8,(A,B))+1j*rng.integers(-7,8,(A,B));k=[(a*A//2,b*B//2) for a in range(2) for b in range(2)];chs=[np.array([(-1)**(a*i+b*j) for i in range(2) for j in range(2)]) for a in range(2) for b in range(2)];co=np.array([[np.sum(z*np.roll(z,(-i,-j),axis=(0,1)).conj()) for j in range(B)] for i in range(A)]);d0=np.array([p@np.array([co[i,j] for i,j in k]) for p in chs]); ck('integer-positive-base-sigmas',max(abs(d0.imag))==0 and min(d0.real)>=0)
 for i,j in X:
  h=np.array([co[(i+di)%A,(j+dj)%B] for di,dj in k]); dd=np.array([s@h for s in chs]);ck('exact-character-shift-domination-squared',np.all(abs(dd.real)**2+abs(dd.imag)**2<=d0.real**2))
  ck('exact-unnormalized-coset-Parseval',4*sum(h.real**2+h.imag**2)==sum(dd.real**2+dd.imag**2))
# Distinct far forced-shift controls. Genuine pair convention, composite cyclic examples with nontrivial kernel, complex nonlinear spectrum, both polarities.
for D in (21,27,35,45,63,75):
 x=np.arange(D); e=lambda a:np.exp(2j*np.pi*(np.asarray(a)%D)/D)
 for k in (3,5,7):
  chi=e(k*x*x); poles=(0,1,3,D-1,D-3);c=np.zeros(D,complex);c[list(poles)]=rng.normal(size=5)+1j*rng.normal(size=5)
  beta=chi*(e(x[:,None]*x)@c)/sqrt(D);corr=np.array([np.vdot(np.roll(beta,-v),beta) for v in x]); amb=np.array([np.conj(chi[v])*np.sum(c[(x+2*k*v)%D]*c.conj()*e(-x*v)) for v in x]);ck('actual-chirp-forced-original-correlation',np.max(abs(corr-amb))<2e-12)
  F=[v for v in x if (2*k*v)%D not in {(i-j)%D for i in poles for j in poles}];ck('hard-support-all-forbidden-cosets-simultaneously',max([abs(corr[v]) for v in F]+[0])<2e-12)
  for j in x:ck('number-of-shifts- equals-kernel-not-group',sum((2*k*v)%D==j for v in x) in (0,gcd(2*k,D)))
  ck('adverse-unshifted-rephasing-fails',np.max(abs(corr-np.array([np.conj(chi[v])*np.sum(abs(c)**2*e(-x*v)) for v in x])))>1)
# Exact rational finite scalar ranges and non-logarithmic tail certificates by directed elementary inequalities.
nu=Q(6603300-112,4000**2); K=Q(1151,1000); E=Q(27183,10000)
for n in range(33,50):
 N=41**n;s=Q(N,10**80)
 ck('last-literal-weak-step-level-48-vs-49',(s<Q(3,1000))==(n<=48))
 if 34<=n<=45:
  gamma=Q(16,100)*nu-1280000*s;ex=Q(5,4)*gamma*N*s*s;ck('joint-directed-erasure-exponent',ex>2600 and N*N<2**483 and Q(335,1)>483*Q(6932,10000))
ck('far-integer-factorial-first-term-rate',E*2*K*Q(3,1000)*20<Q(38,100));ck('far-ratio-geometric-budget',2*K*Q(3,1000)*20<Q(14,100));ck('entropy-rank-library-endpoint',.05*(1+log(32.05/.05))<.374 and .5*log(3+2*sqrt(2))-.374-2*.003*1.151>.499)
print(json.dumps({'counts':C,'total':sum(C.values()),'numerics':M,'source_separation':'separate deterministic exact finite and genuine split-orbit checks; not large-N native matrices'},sort_keys=True,indent=2))
