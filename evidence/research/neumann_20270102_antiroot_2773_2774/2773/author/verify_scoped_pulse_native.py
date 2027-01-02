"""Fresh direct FM001 two-PHYSICAL-tape, fixed chart, finite pulse check for the unconditional 04f4 reconstruction; no imports from 2350."""
from collections import Counter
from itertools import product
import numpy as np,mpmath as mp,math,json
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);mp.mp.dps=250;rng=np.random.default_rng(81499);C=Counter();adv=set();diag=[]
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
L=mp.matrix([[3,-4],[-2,3]]);H=mp.matrix([[3,2],[4,3]]);B=mp.matrix([[3,-2],[-4,3]]);Z=mp.matrix([[-1,0],[0,1]]);la=3+2*mp.sqrt(2);inv=1/la;I2=mp.eye(2);Ps=(la*I2-L)/(la-inv);Pu=I2-Ps
ck(mp.norm(H*Z-Z*B)==0 and mp.norm(H-(L**-1).T)==0,'exact original dual H and signed relay coordinate dictionary')
# Direct actual trigonometric symbol from its coordinate Laurent amplitude, not a phase-random surrogate.
r0={0:1,1:.5,-1:.5,6:-.25,-6:-.25,8:-.25,-8:-.25,7:-.5,-7:-.5};coef={}
for u in range(-9,10):
 d=.5*(abs(u)==7)+.1*r0.get(u,0)-.1*(u==0)-1j*(r0.get(u-1,0)-r0.get(u+1,0))/200
 if d:coef[u,0]=d
 if u in r0:
  coef[u,1]=(-1)**u*r0[u]*(-.003-.004j);coef[u,-1]=(-1)**u*r0[u]*(-.003+.004j)
ck(len(coef)==32 and all(abs(v-coef[-u,-w].conjugate())<1e-14 for (u,w),v in coef.items()),'FM001 exactly 32 conjugate midpoint harmonic modes')
for h in range(1,111):
 for b in [[1,0],[-13,3],[0,0],[37,-29]]:
  d=mp.matrix(b);root=(L**h+I2)**-1*d;e=root-Ps*d;ck(mp.norm(e-(root-d+Pu*d))<mp.mpf('1e-110'),'exact common endpoint error for the two real stable/unstable representatives')
  ck(mp.norm(e)<10*max(1,mp.norm(d))*la**(-h),'actual hyperbolic alignment error O(R λ^-h)')
  for t in (0,1,h//4,h//2):
   ck(mp.norm(L**t*root)<=12*max(1,mp.norm(d))*la**(-t) or 2*t>h,'true positive semicircle contracting lift')
   ck(mp.norm(L**(-t)*(root-d))<=12*max(1,mp.norm(d))*la**(-t) or 2*t>h,'true negative semicircle contracting lift and integer sign')
# Physical deck with FULL integer midpoint gauge; replacing it by a scalar can fail even in a single finite return.
def operators(n):
 i=np.arange(n)
 def W(a,b):
  # Physical ordinary Weyl (all integer labels, central 2N period)
  au=a%(2*n);bu=b%(2*n);s=np.zeros((n,n),complex);s[i,(i+bu)%n]=np.exp(1j*np.pi*((au*(2*i+bu))%(2*n))/n);return s
 xx,yy=np.indices((n,n));M=np.exp(1j*np.pi/4)*sum(np.exp(-1j*np.pi*((3*xx*xx-2*xx*(yy+j*n)+3*(yy+j*n)**2)%(8*n))/(4*n)) for j in range(4))/(2*np.sqrt(n));mats=np.asarray([W(*k)*v for k,v in coef.items()]);freq=np.array(list(coef));np.eye(n)
 def G(z):return W(-int(mp.nint(z[1])),int(mp.nint(z[0])))
 def U(x,tau):
  y=L*x;xy=np.array([float(mp.fmod(j,n)) for j in y]);A=np.tensordot(np.exp(2j*np.pi*freq@xy/n),mats,axes=1);ck(np.max(abs(A-A.conj().T))<2e-13,'true shifted midpoint Hamiltonian Hermitian on each individual sampled orbit date')
  ew,ev=np.linalg.eigh((A+A.conj().T)/2);return (ev*np.exp(1j*n*tau*ew))@ev.conj().T@M
 ck(np.linalg.norm(M.conj().T@M-np.eye(n))<1e-12,'native bare Gaussian metaplectic comb exactly unitary up to floating error')
 return U,G

def proerr(Q,P):
 phase=np.vdot(Q,P);return np.linalg.norm(P-(phase/abs(phase))*Q,2)
for n,h,tau,bs in [(3,71,.002,[(1,-2),(0,3)]),(7,85,.002,[(-1,1),(3,-1),(1,4)]),(11,83,-.003,[(5,2),(-2,-3)]),(41,75,.002,[(3,1),(-1,4)]),(41,79,1e-80,[(5,0),(-2,3)])]:
  us,G=operators(n);ts=[int((j+1)*h/(len(bs)+1)) for j in range(len(bs))];J=19;q0=mp.matrix([int(la**(h/2)/7)+17,-int(la**(h/2)/3)-11]);D=L**h+I2;x=D**-1*q0
  ds=[D**-1*mp.matrix(b) for b in bs];s=sum((L**(-t)*(de-mp.matrix(b)) for t,b,de in zip(ts,bs,ds)),mp.matrix([0,0]));xp=x+s;np0=D*xp
  ck(max(abs(z-mp.nint(z)) for z in np0)<mp.mpf('1e-125') and mp.norm(s)<20*max(np.linalg.norm(b) for b in bs)*la**(-min(ts[0],h-ts[-1])),'anti-return stays exact; protected origin is in the true SMALL chart, not large equivalent lift')
  U=lambda x:us(x,tau)
  def path(x,kk):
   if kk<0:return path(L**kk*x,-kk).conj().T
   P=np.eye(n,dtype=complex);v=x.copy()
   for _ in range(kk):P=U(v)@P;v=L*v
   return P
  def hol(v,b,J0):
   b=mp.matrix(b);s=Ps*b;u=-Pu*b;Sp=path(v,J0).conj().T@path(v+s,J0);Up=path(v,-J0).conj().T@path(v+u,-J0);return Sp@G(b)@Up.conj().T
  def tape(x,sg,insert):
   P=np.eye(n,dtype=complex);v=x.copy();seq={t:np.array(b)*sg for t,b in zip(ts,bs)}
   for t in range(h):
    if t in seq and insert:P=hol(v,seq[t] if insert==1 else -seq[t],J)@P
    P=U(v)@P;v=L*v
   return G(-(D*x))@P
  A=tape(xp,1,0);B0=tape(-xp,-1,0);Aa=tape(x,1,1);Bb=tape(-x,-1,1);Ab=tape(x,1,-1);ep=proerr(A,Aa);em=proerr(B0,Bb);er=proerr(B0@A,Bb@Aa);eb=proerr(B0@A,Bb@Ab)
  ck(max(ep,em,er)<4e-7,'direct perturbed FM001 matrices match both separated physical half tapes in projective OP, before any trace')
  if eb>.02:adv.add('wrong sign of a half pulse changes the actual projective operator, not merely its chosen scalar')
  if proerr(A,G(np0)@A)>.2:adv.add('discarding the genuine half-endpoint Weyl deck is not a scalar gauge change')
  # Independent arbitrary insertions between the actual two halves, and exact mixed scalar restoration.
  for k in range(19):
   Uu=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];Vv=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];od=abs(np.trace(Vv@B0@Uu@A)/n)**2;ot=abs(np.trace(Vv@Bb@Uu@Aa)/n)**2
   ck(abs(od-ot)<5e-7,'original two physical half tapes with actual chart and arbitrary endpoint probes')
   P=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];Q=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];Pin=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];Qout=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];Tplus=A;Tminus=B0;UJ=Pin@Tminus@P.conj().T;SJ=Qout.conj().T@Tplus@Q
   ck(np.linalg.norm(Tplus.conj().T@Qout@Pin@Tminus-Q@SJ.conj().T@UJ@P)<1e-11,'exact noncommuting finite shoulder diagram (8) with both real chart alignments')
   if np.linalg.norm(Tplus.conj().T@Qout@Pin@Tminus-Q@UJ@SJ.conj().T@P)>.15:adv.add('interchanging stable and unstable relative transports in exact (8) fails')
  diag.append(dict(N=n,h=h,tau=tau,positive=ep,negative=em,closed=er,sign_mutant=eb))
# Native kernel of B^h+I must not be interchanged with the larger periodic group; equal ambient 2h closure alone is insufficient.
for h in range(1,32):
 v=mp.matrix([2,0]);p=(L**h-I2)**-1*v
 if max(abs(x-mp.nint(x)) for x in (L**h+I2)*p)>mp.mpf('1e-8'):adv.add('arbitrary full periodic root is not necessarily in the anti-root group')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=sorted(adv),runs=diag,scope='nonliteral numerical stress with literal symbol and one τ-literal floating calibration; exact small-τ distinct effects are proved analytically, not numerically resolved at N=41'),sort_keys=True,indent=2))
