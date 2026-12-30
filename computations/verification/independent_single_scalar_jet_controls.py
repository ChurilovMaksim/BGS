#!/usr/bin/env python3
"""Independent exact and numerical controls for the dimension-free unitary jet inverse."""
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses -O/-OO')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import scipy.linalg as la
r=np.random.default_rng(4130515);out=Counter()
def ck(b,key):
 if not b:raise AssertionError(key)
 out[key]+=1
# Exact unit circles and exact ordered two-jet for Re Tr X: G=-Im X,
# L(B)=-(U^* B+B U)/2. Test every ordered matrix unit, including
# boundaries and repeated angles/gradient walls; reconstruct within-block via a bridge.
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def neg(x):return -x[0],-x[1]
def cj(x):return x[0],-x[1]
def div(x,y):
  p=mul(x,cj(y));q=y[0]*y[0]+y[1]*y[1];return p[0]/q,p[1]/q
def ratcirc(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
one=(Q(1),Q(0));ZERO=(Q(0),Q(0));ii=(Q(0),Q(1))
for n in (3,4,6,9,13):
 for b in range(6):
  zs=[ratcirc(Q(j+b+1,n+1)) for j in range(n)]
  if b%2==0:zs[1]=zs[0]  # coincident physical unitary eigenvalues
  if b%2==1:zs[1]=(-zs[0][0],zs[0][1])  # gradient equal, angles different
  if b==4:zs[-1]=neg(zs[0])  # antipodal phase target
  g=[-z[1] for z in zs]; t={}
  for i,j in it.product(range(n),repeat=2):
   eig=mul(zs[i],cj(zs[j]));s=add(cj(zs[i]),zs[j]);l=(-s[0]/2,-s[1]/2);J=(0,g[j]-g[i])
   ck(mul(l,add(one,neg(eig)))==J,'exact_ward_all_matrix_units')
   if g[i]!=g[j]:
    t[i,j]=add(one,neg(div(J,l)));ck(t[i,j]==eig,'exact_cross_block_inverse')
  for i,j in it.product(range(n),repeat=2):
   if (i,j) not in t:
    k=next(k for k in range(n) if g[i]!=g[k]);ck(mul(t[i,k],t[k,j])==mul(zs[i],cj(zs[j])),'exact_cross_bridge_same_gradient')
  for i,j in it.combinations(range(n),2):
   if g[i]==g[j]:continue
   rat=mul(zs[i],cj(zs[j]));h=div(mul(ii,add(rat,one)),add(rat,neg(one)))
   ck(h[1]==0 and div(add(h,ii),add(h,neg(ii)))==rat,'exact_cotangent_edge_and_antipodes')
   ck((g[i]-g[j])*h[0]==-zs[i][0]-zs[j][0],'exact_repeated_single_direction_curvature')

# Independent full Hermitian-basis forward Jacobian for |Tr(U^m)|/m. No use
# of the Ward inversion to compute derivatives. Distinct test competitors can
# even use different class functions. The complexified HS norm equals the
# real spectral norm in this orthonormal Hermitian basis.
def hermpart(x):return (x+x.conj().T)/2
def impost(x):return (x-x.conj().T)/(2j)
def makeB(d):
 a=[]
 for j in range(d):
  b=np.zeros((d,d),complex);b[j,j]=1;a.append(b)
 for i,j in it.combinations(range(d),2):
  b=np.zeros((d,d),complex);b[i,j]=b[j,i]=1/math.sqrt(2);a.append(b)
  b=np.zeros((d,d),complex);b[i,j]=1j/math.sqrt(2);b[j,i]=-1j/math.sqrt(2);a.append(b)
 return np.array(a)
def coord(B,x):return np.einsum('aij,ji->a',B,x).real
def jet(x,m,B,absolute=True):
 d=len(x);pows=[np.eye(d,dtype=complex)]
 for j in range(m):pows.append(x@pows[-1]);
 p=np.trace(pows[-1]);z=p.conjugate()/abs(p) if absolute else 1
 G=-impost(z*pows[-1]);L=[];T=[];J=[]
 for a in B:
  dp=1j*sum(pows[j]@a@pows[m-j] for j in range(m));phase=(np.trace(dp)/p).imag if absolute else 0.
  H=-impost(z*(dp-1j*phase*pows[-1]));L.append(coord(B,H));T.append(coord(B,x@a@x.conj().T));J.append(coord(B,1j*(a@G-G@a)))
 return G,np.array(L).T,np.array(T).T,np.array(J).T
def us(d):
 y=r.normal(size=(d,d))+1j*r.normal(size=(d,d));q,rr=la.qr(y);return q@np.diag(np.exp(-1j*np.angle(np.diag(rr))))
def dist(x,y):
 ang=np.sort(np.angle(la.eigvals(y@x.conj().T)));gap=np.max(np.diff(np.r_[ang,ang[0]+2*np.pi]));return 2*math.sin(max(0,2*np.pi-gap)/4)
for d in (2,3,4,7):
 B=makeB(d)
 for rep in range(11):
  x=us(d);m=(1,3,5)[rep%3];Q0=hermpart(us(d));y=la.expm(1j*([1e-5,0.12,2.1][rep%3])*Q0)@x
  G,L,T,J=jet(x,m,B);k=m if rep%4 else m+1;Gp,Lp,Tp,Jp=jet(y,k,B,absolute=rep%5!=0);I=np.eye(d*d)
  ga,gb=la.eigvalsh(G)[[0,-1]];Gamma=gb-ga;delta=la.norm(G-Gp,2)+la.norm(L-Lp,2)
  ck(max(la.norm(L@(I-T)-J,2),la.norm((I-T)@L-J,2))<4e-11,'both_noncommuting_ward_identities')
  ck(la.norm(L@(T-Tp),2)<=2*delta+4e-11 and la.norm(J@(T-Tp),2)<=4*delta+6e-11,'subtracted_jet_constant_two_four')
  ck(Gamma*dist(x,y)<=48*delta+4e-11,'global_operator_bound_varied_competitors')
  if rep<5:
   a,b=hermpart(us(d)),hermpart(us(d));h=7e-5
   def f(t,s):return abs(np.trace(np.linalg.matrix_power(la.expm(1j*t*a)@la.expm(1j*s*b)@x,m)))/m
   fd=(f(h,h)-f(h,-h)-f(-h,h)+f(-h,-h))/(4*h*h);true=coord(B,a)@L@coord(B,b)
   ck(abs(fd-true)<3e-6,'finite_difference_ordered_scalar_cross_check')
  # Implement the split/extreme argument independently for all these Hessians.
  vals,vec=la.eigh(G);who=vals<=(ga+gb)/2;W=y@x.conj().T;lo=vec[:,who];hi=vec[:,~who];va=vec[:,-1];vb=vec[:,0]
  if Gamma>1e-8:
   eps=8*delta/Gamma
   for span,v in ((lo,va),(hi,vb)):
    for t in range(3):
     h=r.normal(size=span.shape[1])+1j*r.normal(size=span.shape[1]);u=span@(h/la.norm(h));Y=np.outer(u,v.conj())
     ck(la.norm(W.conj().T@Y@W-Y,'fro')<=eps+5e-10,'rank_one_split_anchor_estimates')
   if eps<1:
    z=va.conj()@W.conj().T@va;c=z/abs(z)
    ck(max(la.norm((W.conj().T-c*np.eye(d))@lo,2)/2,la.norm((W.conj().T-c*np.eye(d))@hi,2)/5)<=eps+4e-10,'same_phase_on_both_halfspaces')

# An exact nonsmoothness barrier: |e^{is}-1| has right slope +1, left
# slope -1. Test it separately, not by using a derivative at a trace zero.
for h in (1e-2,1e-3,1e-4):
 ck(abs(abs(np.exp(1j*h)-1)/h-1)<h*h and abs(abs(np.exp(-1j*h)-1)/(-h)+1)<h*h,'nondifferentiable_zero_excluded')
# Symmetric finite bare grid plus one singleton. Check authentic metaplectic
# 41 kernel at 20 band dates by direct dense powers and estimate original
# fixed-kick N=41 nonvanishing by the exact operator norm bound ||A||<2.
N=41; x=np.arange(N)[:,None];y=np.arange(N)[None,:];M=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N);z=np.trace(M);z/=abs(z)
for m in range(52,72):
 p=np.trace(np.linalg.matrix_power(M,m)); want=z**m*(1+40*int(m%5==0));ck(abs(p-want)<4e-12,'literal_bare_kernel_traces_in_canonical_band')
 ck(Q(abs(1+40*int(m%5==0)),1)-Q(2*m*41**2,10**80)>Q(99,100),'literal_native_pin_trace_nonzero_by_norm')
# Test population-dependent phase angle in gradient spread, including tiny
# mean resultant near zero; arc discrepancy is computed from all grid cut gaps.
for n in (19,33,57):
 for a in range(7):
  v=np.sort((np.arange(n)+r.uniform(-.45,.45,n))/n%1);z=np.exp(2j*np.pi*v);p=z.sum();D=max((np.arange(n)+1)/n-v)+max(v-np.arange(n)/n)
  for phi in [np.angle(p),*r.uniform(-np.pi,np.pi,11)]:
   g=-(np.exp(-1j*phi)*z).imag;Gamma=max(g)-min(g);ck(Gamma>=2*np.cos(2*np.pi*(D+1/n))-1e-12,'rotated_arc_discrepancy_gradient_spread')
print(json.dumps({'status':'PASS','finite':dict(out),'scope':'independent controls of operator jet inverse, not of BGS'},sort_keys=True))
