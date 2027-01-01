#!/usr/bin/env python3
"""Finite diagnostics: exact colligation/cascade, physical survival, concentration, and reference comparison."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
from math import comb
import hashlib,sys,json
import numpy as np
import scipy.linalg as sla
D=Path(__file__).resolve().parent; P=D/'hardy_space_uncertainty_all_aperture_survival_and_late_clock_escape.md';ct=Counter()
def ck(k,y):
 if not bool(y):raise RuntimeError(k)
 ct[k]+=1
ck('frozen_source',hashlib.sha256(P.read_bytes()).hexdigest()=='583fb4e7964fa2c4eb7a95a6e13532a3c269d020219ff41b9e1fed37257b3099')
R=np.random.default_rng(202701016112); tw=2*np.pi
sq=lambda v: np.vdot(v,v).real

def hu(n):
 G=R.normal(size=(n,n))+1j*R.normal(size=(n,n));q,r=np.linalg.qr(G);return q*(np.diag(r)/abs(np.diag(r)))
def ellipse(a,x):return 0 if x>=a else (np.sqrt(a*(1-x))-np.sqrt(x*(1-a)))**2
# Actual matrix colligation, with a nontrivial exact dark subspace and rank>1.
for N,r,dark in ((3,1,0),(6,2,0),(8,2,2),(11,3,2),(9,4,0),(8,1,3)):
 U=sla.block_diag(hu(N-dark),np.diag(np.exp(1j*R.random(dark)*tw))) if dark else hu(N)
 J=np.eye(N,dtype=complex)[:,:r];Qp=np.eye(N)-J@J.conj().T;A=Qp@U;C=J.conj().T@U;D0=U[r:,r:]
 col=np.block([[A,J],[C,np.zeros((r,r))]]);ck('genuine_block_colligation',sq(col.conj().T@col-np.eye(N+r))<1e-21)
 def Os(z):return C@np.linalg.inv(np.eye(N)-z*A)
 def Ss(z):return z*Os(z)@J
 for z in (.11+.08j,-.54j,.45-.1j):
  for w in (.21-.61j,-.43j):ck('matrix_model_kernel',sq((np.eye(r)-Ss(z)@Ss(w).conj().T)/(1-z*np.conj(w))-Os(z)@Os(w).conj().T)<9e-23)
  ck('true_matrix_determinant',abs(np.linalg.det(np.eye(N)-z*U)-np.linalg.det(np.eye(N)-z*A)*np.linalg.det(np.eye(r)-Ss(z)))<2e-12)
 for theta in (.243,.719,2.733,4.14):
  z=np.exp(1j*theta);bb=Ss(z); ck('boundary_unitary',sq(bb@bb.conj().T-np.eye(r))<9e-22)
  eps=3e-7;diff=(Ss(z*np.exp(1j*eps))-Ss(z*np.exp(-1j*eps)))/(2j*eps)@bb.conj().T
  ck('positive_winding_density_from_kernel',sq(diff-Os(z)@Os(z).conj().T)<2e-10)
 M=32;bc=np.zeros((M+1,r,r),complex); power=np.eye(N,dtype=complex)
 for m in range(1,M+1):
  bc[m]=C@power@J;power=power@A
 old=bc.copy()
 for k in range(1,5):
  if k>1:
   new=np.zeros_like(bc)
   for m in range(k,M+1):
    for i in range(1,m):new[m]+=old[i]@bc[m-i]
   old=new
  # Genuine coherent cascade of k physical colligations; connects the SAME full transfer, no iid power approximation.
  Ac=np.kron(np.eye(k),A)+np.kron(np.diag(np.ones(k-1),-1),J@C); jc=np.vstack((J,np.zeros(((k-1)*N,r))));cc=np.hstack((np.zeros((r,(k-1)*N)),C)); Vc=np.block([[Ac,jc],[cc,np.zeros((r,r))]])
  ck('complete_k_cascade_unitary',sq(Vc@Vc.conj().T-np.eye(k*N+r))<6e-20)
  powr=np.eye(k*N,dtype=complex)
  for m in range(1,M+1):
   ck('chronological_matrix_power_coefficient',sq(cc@powr@jc-old[m])<3e-22);powr=Ac@powr
   dreturn=k*(N-dark)-r*m+sum((m-j)*sq(old[j]) for j in range(1,m));expected=(k*dark+dreturn)/(k*N);ck('genuine_survival_EQUALS_dark_completed_tail',abs(sq(powr)/(k*N)-expected)<9e-12)
   if k==1:ck('physical_M_minus_one_index',abs(sq(powr)-sq(np.linalg.matrix_power(D0,m-1)))<1e-10)
  if k==2 and r>1: ck('independent_return_energy_is_wrong',abs(sq(old[2])-sq(bc[1])**2)>1e-9)
# Two-projection ellipse, noncommuting, including saturation by repeated principal-angle blocks.
for x in np.linspace(.025,.94,24):
 for a in np.linspace(x+.0005,.999,18):
  e=np.array([1.,0.]);f=np.array([np.sqrt(x),np.sqrt(1-x)]);v=np.array([np.sqrt(a),np.sqrt(1-a)]);loss=1-(v@f)**2;ck('sharp_principal_angle_ellipse',abs(loss-ellipse(a,x))<9e-15)
  mv=np.array([-v[1],v[0]]);lam=-(e@v)*(e@mv)/((f@v)*(f@mv));ev=np.linalg.eigvalsh(np.outer(e,e)+lam*np.outer(f,f))[-1];ck('top_support_witness',lam>0 and abs(ev-a-lam*(1-loss))<2e-11)
for n in (9,17,29):
 for rep in range(20):
  u=hu(n);v=hu(n);q=R.integers(1,n-1);e=R.integers(1,n-1);E=u[:,:e]@u[:,:e].conj().T;F=v[:,:q]@v[:,:q].conj().T;lam=np.exp(R.uniform(-1,1));ww,V=np.linalg.eigh(E+lam*F);nr=int(R.integers(1,n));PP=V[:,-nr:]@V[:,-nr:].conj().T;x=np.trace(E@F).real/nr;a=np.trace(E@PP).real/nr;loss=1-np.trace(F@PP).real/nr
  ck('arbitrary_spatial_frequency_code_ellipse',loss>=ellipse(min(1,a),x)-3e-13)
# Digital concentration leakage for unions of disjoint arcs: exact interval Fourier coefficients.
for T in (1,2,4,9):
 for M in (2,7,23,61,97):
  for width in (.015,.18,.4,.79):
   lens=width/T*(.7+.3*R.random(T));left=(np.arange(T)+.03)/T; w=sum(lens);h=np.arange(1,M);co=(np.exp(-2j*np.pi*h[:,None]*left)*(1-np.exp(-2j*np.pi*h[:,None]*lens))/(2j*np.pi*h[:,None])).sum(axis=1);delta=M*w-M*w*w-2*sum((M-h)*abs(co)**2);bound=T*(.75+.5*max(0,np.log(2*M*w/T)));ck('true_multiinterval_prolate_defect',delta>=-7e-12 and delta<=bound+7e-12)
# Operational survival in genuinely perturbed native-tooth geometries with arbitrary rank and dark choice.
for N,T in ((16,2),(41,5),(26,3)):
 labs=np.arange(N)%T;teeth=np.arange(T)*tw/T;xi=R.normal(size=N);xi*=.001/np.mean(abs(xi));ang=teeth[labs]+tw*xi/N;U=np.diag(np.exp(-1j*ang));w=sum(abs(xi))/N
 for r in (1,2,4):
  for J in (hu(N)[:,:r],np.eye(N)[:,:r]):
   A=(np.eye(N)-J@J.conj().T)@U
   for L in (1,2,5,30,100,500):
    M=L*N;lo=ellipse(max(0,1-r*T/N),r*M*w/N);act=sq(np.linalg.matrix_power(A,M))/N;ck('actual_multichannel_repeated_observations',act+5e-10>=lo)
# Use a true two-leg circle construction with many labels per tooth. Check union measure and component bound directly.
for T in (2,5,9,17):
 for rp in (3,7,11):
  N=rp*T;ls=np.arange(N)%T;y=np.arange(T)*N/T;aa=R.uniform(-.45,.45,N);bb=R.uniform(-.027,.027,N); seg=[]
  for i in range(N):
   for p,z in ((y[ls[i]],y[ls[i]]+aa[i]),(y[ls[i]]+aa[i],y[ls[i]]+aa[i]+bb[i])):
    lo,hi=sorted((p,z))
    for s in (-N,0,N):
     LL=max(0,lo+s);HH=min(N,hi+s)
     if HH>LL:seg.append((LL,HH))
  seg.sort();out=[]
  for lo,hi in seg:
   if out and lo<=out[-1][1]+1e-12:out[-1][1]=max(out[-1][1],hi)
   else:out.append([lo,hi])
  cc=len(out)-int(out and out[0][0]==0 and out[-1][1]==N);ww=sum(b-a for a,b in out)/N
  ck('actual_two_leg_geometry',cc<=T and ww<=np.sqrt(2*T/N)*np.sqrt(np.mean(aa*aa))+np.mean(abs(bb))+2e-15)
# Exact CUE stop-loss bound via the exact compactified mixing/finite-product inequality in the proof.
def Bet(N,l,k):return Q(comb(l,k),comb(l+N-1,k)) if l>=k else Q(0)
for N in range(2,17):
 for k in range(1,7):
  for L in (1,2,4):
   M=k*N*L
   for t in (Q(4*M+1,4),Q(8*M+3,4),Q(20*M+1,4)):
    t0=t.numerator//t.denominator; terms=[1-Bet(N,l,k) for l in range(t0-N+1,t0+1)];ck('finite_haar_tail_product',max(terms)<=k*N/t and min(terms)>=0)
   ck('haar_Riesz_vs_first_moment_cut',k*N/(2*M)==1/(2*L))
# Full exact rational physical constants (square roots certified by explicit 1e-6 rational endpoint cuts).
a0=Q(36,41);Qw=Q(131211,10**6); ck('physical_n33_two_leg_width', (Qw-Q(1614,100000))**2>Q(233,1000)**2*Q(10,41))
for w,r,L,target in ((Q(82,100000),1,100,Q(636,1000)),(Q(82,100000),1,500,Q(245,1000)),(Q(82,100000),1,1000,Q(65,10000)),(Qw,1,1,Q(557,1000)),(Qw,1,2,Q(391,1000)),(Qw,1,3,Q(26,100)),(Qw,1,4,Q(154,1000)),(Q(82,100000),2,100,Q(35,100)),(Qw,2,2,Q(57,1000))):
 a=1-Q(5,41)*r;x=L*w*r;s1=Q(int(np.sqrt(float(a*(1-x)))*1e6),10**6);s2=Q(int(np.sqrt(float(x*(1-a)))*1e6)+1,10**6);ck('rational_Hardy_aperture_cut',s1*s1<=a*(1-x) and s2*s2>=x*(1-a) and s1>s2 and (s1-s2)**2>target)
D0=Q(41,5);a0=Q(3,4);rho=Q(4724,10000);L0=Q(607,525);c=2*Q(22,7)/D0/a0;m=1-2*(a0*L0/(2+a0*L0)+D0/32*(c*c*Q(233,1000)**2+c*Q(1614,100000)));b=(m-rho*rho)/(rho*(1-m));ck('improved_n33_true_line',b>Q(442,1000) and b*b>Q(195,1000) and b*b/(Q(22,7)**2/6)>Q(118,1000))
for x in np.linspace(0,12,39):
 for s in np.linspace(-7,7,81):
  d=abs(2*x*s/(1+x+s*s)**2);fd=(1+s*s)/(1+x+s*s)-1/(1+x);ck('two_leg_radial_cost',d<=.25+3e-15 and fd<=s*s/4+3e-15)
if '--bad-index' in sys.argv:ck('deliberately_false_raw_power_index',abs(sq(np.linalg.matrix_power(A,0))-sq(A))<1e-8)
if '--bad-rank' in sys.argv:ck('deliberately_false_clipped_two_rank',1-5/41==1-10/41)
print(json.dumps({'status':'PASS','checks':sum(ct.values()),'categories':ct,'scope':'finite true nonnormal block/cascade, physical geometry and reference coefficients'},sort_keys=True))
