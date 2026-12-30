#!/usr/bin/env python3
"""Independent literal N=41/current and nonnormal block controls. Run with numpy and scipy."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize: raise SystemExit('self-checks require assertions')
import math, json
from collections import Counter
from fractions import Fraction as F
import numpy as np
import scipy.linalg as la
C=Counter()
n=41; turn=np.exp(2j*np.pi*np.arange(n)/n); X=np.arange(n); x=X[:,None]; y=X[None,:]
M=turn[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/np.sqrt(n)
# Independent phase-space Fourier synthesis, not the three literal band entries.
grid=2*np.pi*np.arange(64)/64; Q=grid[:,None]; P=grid[None,:]; env=(1-np.cos(7*Q))*(1+np.cos(Q))
g=np.cos(7*Q)+env*(.1+np.sin(Q)/100+(-3*np.cos(P)+4*np.sin(P))/500)-.1
G=np.fft.fft2(g)/g.size; A=np.zeros_like(M)
for k in range(-9,10):
 for l in (-1,0,1):
  A[X,(X+l)%n]+=G[k%64,l%64]*turn[(k*(X+pow(2,-1,n)*l))%n]
assert la.norm(A-A.conj().T)<2e-14 and abs(np.trace(A))<3e-14
assert la.norm(M.conj().T@M-np.eye(n))<2e-14 and la.norm(A@M-M@A)>2
I=np.eye(n); a,Y=la.eigh(A); anorm=max(abs(a));tr=lambda Z:np.trace(Z)/n
kick=lambda s:(Y*np.exp(1j*s*a/n))@Y.conj().T
ms=np.arange((5*n+3)//4,7*n//4+1); xx=ms/n; w=16*np.maximum(0,1-4*np.abs(xx-1.5))**2

def powers(U):
 P=[I];
 for _ in range(max(ms)):P.append(P[-1]@U)
 return P

def directjets(U):
 P=powers(U);B=1j*A/n; BP=np.array([B@p for p in P]); q=[]; d=[];d2=[]
 for m in ms:
  q.append(tr(P[m]));d.append(m*tr(BP[m]));d2.append(m*sum(np.einsum('ij,ji->',BP[h],BP[m-h])/n for h in range(m)))
 return np.array(q),np.array(d),np.array(d2)

def energy(U):
 P=powers(U);return float(sum(wi*abs(tr(P[m]))**2 for m,wi in zip(ms,w)))

def emitted(z):return format(float(z),'.10g')
# Bare-limit Taylor calibration at the actual nonzero strength s_tau independently from a centered difference.
q0,d0,g0=directjets(M); b0=float(w@abs(q0)**2); b1=float(2*w@np.real(np.conj(q0)*d0)); b2=float(2*w@(abs(d0)**2+np.real(np.conj(q0)*g0)))
assert abs(b0-float(F(60072000,2825761)))<1e-11
third=sum(w*(2*xx*anorm)**3); c4=sum(w*(2*xx*anorm)**4)
# q derivatives of every factor are bounded by (||A||/n)^d, with Leibniz summed exactly.
for h in (.015,.006,.003):
 vp,vm=energy(kick(h)@M),energy(kick(-h)@M)
 assert abs((vp-vm)/(2*h)-b1)<h**2*third/6+1e-10
 assert abs((vp+vm-2*b0)/h**2-b2)<h*h*c4/12+7e-7
 C['literal_n41_cyclic_taylor_cross_controls']+=2
# Exact physical first- and second-derivative blocks for a whole collection of nearby real strengths.
for s in (-.77,-.2,0.,.16,.52,.9):
 S=kick(s)@M if s else M; Z,D=la.schur(S,output='complex'); ev=np.diag(Z); al=np.diag(D.conj().T@A@D).real
 q,d,dd=directjets(S); phase=ev[None,:]**ms[:,None]; phi=phase/np.sqrt(n)
 assert max(abs(phase.mean(axis=1)-q))<8e-13 and max(abs(1j*xx*(phase@al)/n-d))<8e-13
 v=al@al/n; PP=powers(S)
 for T in (2,3,7,10):
  H=sum(PP[j].conj().T@A@PP[j] for j in range(T))/T
  assert v<=np.linalg.norm(H,'fro')**2/n+1e-12;C['literal_n41_epoch_variance']+=1
 for u in (w,w*(ms%3==0),w*(ms%5==1),w*np.abs(np.sin(ms)),(ms%5==0).astype(float)):
  for power in (0,1,2):
   t=u*xx**power; G=phi.conj().T@(t[:,None]*phi); K=la.eigvalsh(G)[-1];E=float(t@abs(q)**2)
   current=2*abs(np.imag(np.vdot(np.ones(n),G@al)/n));assert current**2<=4*v*E*(K-E)+2e-10
   if power==1:assert abs(current-abs(2*u@np.real(q.conj()*d)))<8e-11
   assert 0<=E<K+1e-9
   C['literal_n41_masked_two_ended_currents']+=1
 for t in range(len(ms)):
  assert abs(d[t])**2<=xx[t]**2*v*max(0,1-abs(q[t])**2)+1e-11
  C['literal_n41_per_clock_arcsine_paths']+=1
# Non-normal tilted one-step matrix angularized clock block and its radial-freezing residual.
for s in (-.99,.23):
 S=kick(s)@M
 for lam in (-1.9,-.47,.73,1.8):
  W=kick(-1j*lam)@S; z=la.eigvals(W); r=abs(z); ev=z/r; cap=abs(lam)*anorm/n
  assert la.norm(W.conj().T@W-W@W.conj().T)>.01 and max(abs(np.log(r)))<cap+2e-14
  for mb in (23,54,67,81):
   for L in (3,6,9):
    p=np.arange(mb,mb+L); mask=ev[None,:]**p[:,None]; row=mask/np.sqrt(n); G=row@row.conj().T
    f0=mask@(r**mb)/n; ftrue=(z[None,:]**p[:,None]).mean(axis=1); K=la.eigvalsh(G)[-1]
    assert np.max(abs(ftrue-f0))<cap*(L-1)*np.exp((mb+L)*cap)+1e-12
    assert np.vdot(f0,f0).real<=K*np.mean(r**(2*mb))+5e-12
    gramcap=1+2*sum(abs(np.mean(ev**h)) for h in range(1,L))
    assert K<gramcap+1e-12
    assert np.linalg.norm(ftrue)<=np.sqrt(K*np.mean(r**(2*mb)))+np.sqrt(L)*cap*(L-1)*np.exp((mb+L)*cap)+1e-10
    C['nonnormal_radial_angular_block_tests']+=4
   # Convex Schur/Frobenius inequality for one shore, for the same W at each date.
   assert sum(r**(2*mb))/n<=la.norm(np.linalg.matrix_power(W,mb),'fro')**2/n+1e-10
   C['one_shore_no_normality_radial_moments']+=1
q=lambda k:16*2*sum(F(math.comb(k,j),1)*F(3,2)**(k-j)*F(1,4)**(j+1)*F(2,((j+1)*(j+2)*(j+3))) for j in range(0,k+1,2))
assert [q(k) for k in (0,1,2)]==[F(8,3),F(4),F(361,60)]
print(json.dumps(dict(counts=dict(C),bare41=dict(V=emitted(b0),first=emitted(b1),second=emitted(b2),third_bound=emitted(third),first_change_at_literal_1e80_scaled=emitted(n*n*b2)),scope='N=41 literal native Fourier chart, curvature, complex nonnormal angularized frames at finite scale. No limiting energy or actual unfiltered pin.'),sort_keys=True,indent=2))
