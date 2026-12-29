#!/usr/bin/env python3
"""Finite authentic metaplectics, resolved tiny kick, sparse coherent readouts and nonperiodic Grams.
Proof of quantitative nonlinear Egorov/rates is analytic, not inferred from these experiments.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, json, itertools as it
import numpy as np
import mpmath as mp
from scipy.linalg import qr
rng=np.random.default_rng(2026122904)
physical=arithmetic=aligned=affine=fields=0;worst=0.
for N in (9,15,21,31,41):
 ii=np.arange(N);xx=ii[:,None]; yy=ii[None,:];omega=np.exp(2j*np.pi/N)
 M=omega**((-pow(8,-1,N)*(3*xx*xx-2*xx*yy+3*yy*yy))%N)/np.sqrt(N);F=omega**((xx*yy)%N)/np.sqrt(N)
 L=np.array([[3,-4],[-2,3]],dtype=int)
 def O(k):
  a,b=k; A=np.zeros((N,N),complex);A[ii,(ii+b)%N]=omega**((a*(ii+b*pow(2,-1,N)))%N);return A
 def basis(row):
  vals,v=np.linalg.eig(O(row));v=v[:,np.argsort(np.angle(vals))]; assert np.linalg.norm(v.conj().T@v-np.eye(N),2)<5e-12;return v
 ins=[(1,0),(0,1),(1,1),(1,2),(2,1),(3,2)];outs=[(1,0),(0,1),(1,-1),(2,-1),(2,-3),(1,-4)];B={q:basis(q) for q in set(ins+outs)};Q=np.eye(N);Lpow=np.eye(2,dtype=int)
 for j in range(1,5):
  shift=O((int(rng.integers(N)),int(rng.integers(N))));Q=M@shift@Q;Lpow=L@Lpow
  for a,b in it.product(ins,outs):
   to=np.array(b)@Lpow;det=int(a[0]*to[1]-a[1]*to[0]);assert det
   expected=math.gcd(det,N)/N;A=B[b].conj().T@Q@B[a];actual=np.max(abs(A))**2;assert abs(actual-expected)<7e-12
   arithmetic+=1
   if a in ins[:2] and b in outs[:2]:physical+=1
 for row in ((1,0),(0,1),(1,-1)):
  target=tuple(np.array(row)@L);V=basis(target); W=basis(row); assert abs(np.max(abs(W.conj().T@M@V))-1)<1e-11;aligned+=1
 # Wordwise affine ordinary parity defect must be linear on integer labels, not just determinant one.
 for _ in range(40):
  n=int(rng.integers(-10,11)); A=np.array([[1,n],[2,1+2*n]],dtype=int); k=rng.integers(-6,7,2);h=rng.integers(-6,7,2)
  def parity(x):y=A@x;return int(y[0]*y[1]-x[0]*x[1])%2
  assert (parity(k+h)-parity(k)-parity(h))%2==0;affine+=1
 for r in (1,2,3):
  # Adaptive mixed coordinate dictionary and actual entangled cq operator-norm tests.
  J=np.column_stack(([np.eye(N)[:,2]] if r>=1 else [])+([F[:,4]] if r>=2 else [])+([F[:,6]] if r>=3 else [])); ev=np.linalg.eigvalsh(J.conj().T@J);assert ev[0]>=1-r/np.sqrt(N)-1e-13;E=qr(J,mode='economic')[0]
  P=B[ins[3]][:,:max(1,N//5)];R=E.conj().T@P@P.conj().T@E-(P.shape[1]/N)*np.eye(r);op=np.linalg.norm(R,2)
  psi=rng.normal(size=(r,r+1))+1j*rng.normal(size=(r,r+1));psi/=np.linalg.norm(psi); delta=psi.conj().T@R@psi;assert sum(abs(np.linalg.eigvalsh(delta)))<=op+1e-12;fields+=1
# True nonlinear native literal action, not an ordinary-precision zero-kick substitution.
mp.mp.dps=145; resolved=literal_channels=0
for N in (5,9):
 def matrix(fn):return mp.matrix([[fn(i,j) for j in range(N)] for i in range(N)])
 i2=pow(2,-1,N);i8=pow(8,-1,N);A=mp.matrix(N);om=lambda v:mp.exp(2j*mp.pi*(v%N)/N)
 def R(j):q=mp.mpf(j%N)/N;return (1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
 for j in range(N):
  q=mp.mpf(j)/N;A[j,j]=mp.cos(14*mp.pi*q)+R(j)*(mp.mpf(1)/10+mp.sin(2*mp.pi*q)/100)-mp.mpf(1)/10
  A[j,(j+1)%N]=(-3-4j)*R(j+i2)/1000; A[j,(j-1)%N]=(-3+4j)*R(j-i2)/1000
 assert mp.norm(A-A.H)<mp.mpf('1e-138');M=matrix(lambda x,y:om(-i8*(3*x*x-2*x*y+3*y*y))/mp.sqrt(N));tau=mp.mpf('1e-80');U=mp.expm(1j*N*tau*A)*M; E=M.H;F=matrix(lambda x,y:om(x*y)/mp.sqrt(N));I=mp.eye(N)
 dis=mp.norm(U-M); assert dis>mp.mpf('1e-81') and abs(dis/(tau*N)-mp.norm(A))<mp.mpf('1e-62');resolved+=1
 Q=I
 for j in (1,2,3):
  mark=matrix(lambda x,y:om(j*x) if (x+j)%N==y else 0);Q=U*mark*Q
  for inn,out in it.product((I,F),repeat=2):
   H=out.H*Q*inn;ma=max(abs(v) for v in H);assert ma>=1/mp.sqrt(N)-mp.mpf('1e-137') and ma<=mp.sqrt(min(N,6**j)/N)+mp.mpf('1e-14');literal_channels+=1
# Tail prefixes from nonstationary dense unitary words. Wrong backwards cancellation is actually detected.
true_segments=mistakes=rankmajor=0
for N in (9,13,17):
 def unit():return qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 pre=[unit()];steps=[unit() for _ in range(6)]
 for S in steps:pre.append(S@pre[-1]);
 ts=(1,3,6);ranks=(2,1,2); Es=[np.eye(N)[:,[j for j in range(r)]] for r in ranks];D=np.column_stack([pre[t].conj().T@E for t,E in zip(ts,Es)]);G=D.conj().T@D;pos=np.cumsum([0,*ranks]);maxentry=0
 for j,i in it.combinations(range(len(ts)),2):
  V=np.eye(N,dtype=complex)
  for w in steps[ts[j]:ts[i]]:V=w@V
  block=Es[i].conj().T@V@Es[j];assert np.linalg.norm(block-G[pos[i]:pos[i+1],pos[j]:pos[j+1]])<4e-12;true_segments+=1
  maxentry=max(maxentry,np.max(abs(V)));mistakes+=int(np.linalg.norm(block-Es[i].conj().T@pre[ts[j]].conj().T@pre[ts[i]]@Es[j])>1e-3)
 assert np.linalg.norm(G-np.eye(G.shape[0]),2)<=maxentry*sum(ranks)+1e-12 and abs(np.linalg.norm(G,2)-np.linalg.norm(D@D.conj().T,2))<1e-12;rankmajor+=1
assert mistakes==true_segments
# Independent endpoint lattice-weight convolution: including far cells and centers off the native grid.
conv=0
for n in (25,81,225):
 xs=np.arange(n)/n;D=n**.5;circ=lambda x: abs((x+.5)%1-.5)
 for a in (.06,.19,.57,.97):
  for b in (.031,.25,.491,.599,.883):
   lhs=sum((1+D*circ(xs-a))**(-4)*(1+D*circ(xs-b))**(-2)); norm=lhs*(1+D*circ(a-b))**2*D/n;assert norm<10;worst=max(worst,norm);conv+=1
print(json.dumps({'status':'PASS','bare_transverse_direction_pairs_and_times':arithmetic,'bare_axis_channels':physical,'actual_aligned_wrong_direction_countermodels':aligned,'ordinary_chart_character_checks':affine,'entangled_sparse_effects':fields,'resolved_true_literal_kicks_145digits':resolved,'true_literal_marked_axis_channels':literal_channels,'nonstationary_segments':true_segments,'wrong_time_order_detected':mistakes,'rank_one_time_majorants':rankmajor,'off_grid_double_frame_convolutions':conv,'upper_observed_normalized_convolution':round(worst,6)},sort_keys=True,indent=2))
