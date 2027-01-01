#!/usr/bin/env python3
if not __debug__: raise RuntimeError('No optimized mode')
import math,collections,json
import numpy as np
from scipy.linalg import expm,logm
R=np.random.default_rng(625572)
def req(t,s):
 if not t: raise ValueError(s)
telem=nframe=ncomb=nanchor=namp=ncomm=0;worst=0
ks=[(3,-4),(-2,3),(1,-1)] # columns of L^T, and their sum
for n in (11,13,17,23):
 half=(n+1)//2;eye=np.eye(n);j=np.arange(n);wn=np.exp(2j*math.pi/n)
 def W(a,b):
  x=np.zeros((n,n),complex);x[j,(j+a)%n]=wn**((b*(j+half*a))%n);return x
 def G(a,b):return W(-b,a)
 for rep in range(3):
  coeff=R.uniform(.012,.036,3)*np.exp(2j*math.pi*R.uniform(0,1,3)); A=sum(c*W(*h)+np.conj(c)*W(-h[0],-h[1]) for h,c in zip(ks,coeff));tau=.0063;V=expm(1j*n*tau*A)
  for ax in ((1,0),(0,1),(-1,1)):
   GG=G(*ax);H=V@GG@V.conj().T; B=GG.conj().T@H; K=logm(B)/1j;Vd=expm(1j*n*tau*GG.conj().T@A@GG)
   req(np.linalg.norm(B-Vd@V.conj().T)<9e-13,'true relative deck kick');telem+=1
   leading=n*tau*(GG.conj().T@A@GG-A);req(np.linalg.norm(K-leading,2)<1.9e2*tau*tau,'finite logarithmic directional phase');nanchor+=1
   for rr in (2,4,7,9):
    gk=np.linalg.matrix_power(GG,rr); bk=gk.conj().T@V@gk@V.conj().T
    req(np.linalg.norm(np.linalg.matrix_power(H,rr)-V@gk@V.conj().T)<1e-12,'true collinear power');namp+=1
    one=np.linalg.norm(GG.conj().T@B@GG-B,2);req(np.linalg.norm(bk-np.linalg.matrix_power(B,rr),2)<=rr*(rr-1)/2*one+2e-12,'summed relative shift');namp+=1
   for c in ((1,0),(0,-1),(2,1),(-3,4)):
    w=W(*c);gap=np.linalg.norm(w.conj().T@B@w-B,2);req(gap<1200*tau*max(map(abs,c))/n,'primitive commutator scale');ncomm+=1
  # one anchor must detect each physical k_i, allowing finite-N chord oscillation
  for k,c0 in zip(ks,coeff):
   x=[];y=[]
   for e in ((1,0),(0,1)):
    g=G(*e); b=g.conj().T@V@g@V.conj().T; a=logm(b)/1j;l=n*tau*(g.conj().T@A@g-A);w=W(*k)
    x.append(abs(np.trace(w.conj().T@a)/n));y.append(abs(np.trace(w.conj().T@l)/n))
   req(max(x)>.8*max(y)>1e-6,'physical three baseline directions');nanchor+=1
  # A true finite ensemble, not merely the Weyl basis: nontrivial projected overlap and the exact fourth-power collision.
  for rad in (1,3,7):
   box=[(a,b) for a in range(-rad,rad+1) for b in range(-rad,rad+1)]; ct=collections.Counter((a%n,b%n) for a,b in box);raw=n**4*sum(m*m for m in ct.values())/len(box)**2;req(raw>=n*n-1e-12,'coherent rank lower bound');nframe+=1
   for _ in range(8):
    e=box[int(R.integers(len(box)))];f=box[int(R.integers(len(box)))];u=V@G(*e)@V.conj().T;v=V@G(*f)@V.conj().T
    x=abs(np.trace(u.conj().T@v))**4;target=n**4 if all((e[i]-f[i])%n==0 for i in (0,1)) else 0
    req(abs(x-target)<8e-9,'true conjugated fourth character');ncomb+=1
print(json.dumps(dict(status='PASS finite comparator checks only',true_deck_coboundary=telem,physical_Fourier_anchors_and_log=nanchor,amplified_rotation_telescope=namp,finite_commutator=ncomm,exact_binary_holonomy_fourth=ncomb,whole_box_lower=nframe),sort_keys=True,indent=2))
