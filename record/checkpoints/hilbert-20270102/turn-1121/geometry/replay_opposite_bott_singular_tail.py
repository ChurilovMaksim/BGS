"""Finite constituent and adverse checks only; synthetic controls are not literal semiclassical estimates."""
import numpy as np, json, itertools, math
from random import Random
from scipy.linalg import schur
from numpy.linalg import norm,svd
r=Random(620102); q=np.random.default_rng(20270102); tau=2*math.pi
adj=lambda x:x.conj().T
comm=lambda a,b:a@b@adj(a)@adj(b)
ind=lambda a,b:int(np.rint(np.angle(np.linalg.eigvals(comm(a,b))).sum()/(2*np.pi)))
def unit(n):
 c,d=np.linalg.qr(q.normal(size=(n,n))+1j*q.normal(size=(n,n)));return c@np.diag(np.diag(d)/abs(np.diag(d)))
def clip(B,A,t):
 s,W=schur(B@adj(A),output='complex');U=np.diag(s);M=(abs(U-1)>t);return (W*np.where(M,U,1))@adj(W)@A,int(M.sum())
spectral=nonzero=rankchecks=0;worstr=0;wg=0
# Exact cyclic piecewise angular winds, signed coefficients and tunable defect ranks; branch and singular thresholds checked analytically.
for N in [83,127,263,509,997,2053,4099]:
 for length in (58,69,101,149,343,719):
  for winding in (1,2,-1,-2,3):
   if length>=N or abs(winding)*tau/length>.125:continue
   phase=np.array([tau*winding*min(j,length)/length for j in range(N)]);A=np.exp(1j*phase);born=np.exp(1j*(phase-np.roll(phase,1)));M=np.max(abs(born-1)); B=int(round(np.angle(born).sum()/tau));assert B==winding
   for t in (1e-5,.002,.006,.02,.05,.075):
    for z in np.exp(1j*np.array([0.,.5*t,2*t,.9,-1.7])):
     Z=A/z; select=abs(Z-1)>t; Zc=np.where(select,Z,1.); Cc=Zc/np.roll(Zc,1);B1=round(np.angle(Cc).sum()/tau);assert B1==B
     nr=int(select.sum());upper=(4*M+8*t)*nr/math.pi
     assert abs(B)<=upper+1e-7 and np.count_nonzero(abs(Cc-1)>1e-7)<=2*nr
     spectral+=1;worstr=max(worstr,abs(B)/upper)
# Noncommuting full matrices: independent small noisy generators on two sides, with rank one perturbations.
for N in [4,7,9,13]:
 for _ in range(10):
  W=unit(N);V=unit(N);ph=q.normal(size=N)*.003;ph2=q.normal(size=N)*.003;A=(W*np.exp(1j*ph))@adj(W);C=(V*np.exp(1j*ph2))@adj(V)
  H=unit(N);K=unit(N); zz=np.zeros(N);zz[0]=r.uniform(.1,.45);zz[1]=.004;zz2=np.zeros(N);zz2[0]=r.uniform(-.45,-.08);
  # two far perturbations may not commute; use same spectral chart to keep both commutators in the strict ball
  B=A@(H*np.exp(1j*zz))@adj(H);D=C@(H*np.exp(1j*zz2))@adj(H);M=max(norm(comm(A,C)-np.eye(N),2),norm(comm(B,D)-np.eye(N),2));assert M<.125
  for t in (.001,.01,.03,.075):
   X,rx=clip(B,A,t);Y,ry=clip(D,C,t);E=comm(X,Y);F=comm(A,C)
   assert norm(X-B,2)<=t+5e-12 and sum(svd(X-A,compute_uv=False)>1e-8)==rx
   assert sum(svd(E-F,compute_uv=False)>1e-8)<=2*(rx+ry) and ind(B,D)==ind(X,Y)
   rankchecks+=1
# Vectorized moving-target left moduli; genuinely singular and full nonnormal F,H; Weyl first moment is EXACT, but v, phases unconstrained.
def modulus(X):
 A,s,B=svd(X);return (A*s)@adj(A)
def Fmat(n,rr):
 return unit(n)@np.diag([*q.uniform(.05,1,rr),*np.zeros(n-rr)])@unit(n)
polar=0;absmax=0.
for n in [2,3,4,5]:
 Z=np.diag(np.exp(1j*tau*np.arange(n)/n));X=np.roll(np.eye(n,dtype=complex),1,axis=0);wx=[np.linalg.matrix_power(X,j)@np.linalg.matrix_power(Z,i) for i in range(n) for j in range(n)]
 for i,j in itertools.product(range(1,n+1),repeat=2):
  F=Fmat(n,i);H=Fmat(n,j);F*=math.sqrt(n)/norm(F);H*=math.sqrt(n)/norm(H);P=modulus(F);Q=modulus(H); p=np.trace(P).real/n;h=np.trace(Q).real/n;total=left=0.
  for u in wx:
   v=unit(n);V=u@F@v.T;w=np.vdot(H,V)/n;z= w/abs(w) if abs(w)>1e-14 else 1
   en=norm(u@P@adj(u)-Q)**2/n;err=norm(V-z*H)**2/n
   assert en<=2*err+1e-11;total+=2-2*abs(w);left+=en
  left/=len(wx);total/=len(wx);assert abs(left-((p-h)**2+2-p*p-h*h))<2e-12
  assert 4-2*(p+h)<=2*left+2e-12 and left<=2*total+2e-12;polar+=1;absmax=max(absmax,abs(left-((p-h)**2+2-p*p-h*h)))
# Corner-map recentering can multiply the optimizing phases; rank loss inequality needs only complex linear subspaces.
tri=0
for n in (3,7,11,17):
 for _ in range(19):
  A=unit(n);V=unit(n);W=unit(n);E=V@np.diag([*(q.uniform(.001,.08,n-1)),r.uniform(.1,2)])@adj(W);F=unit(n)@np.diag([*q.uniform(.001,.08,n-2),r.uniform(.1,2),r.uniform(.1,2)])@unit(n)
  for t in (.003,.01,.025,.05,.08,.2,.4):
   S=svd((E+F)@A,compute_uv=False);es=svd(E,compute_uv=False);fs=svd(F,compute_uv=False);assert sum(S>2*t+1e-12)<=sum(es>t-1e-12)+sum(fs>t-1e-12);tri+=1
print(json.dumps(dict(localized_nonzero_signed_flux_thresholds=spectral,max_ratio_to_explicit_rank_flux_bound=worstr,noncommuting_clip_and_rank_tuples=rankchecks,moving_ray_polar_profiles=polar,polar_identity_residual=absmax,offdiagonal_count_triangle=tri),sort_keys=True,indent=2))
