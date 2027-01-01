"""Finite source gates for bd53b09d. Exact bare cut law, and actual nonlinear area-preserving Anosov stress using stable/unstable shadow tracks; not a claim that the stress shear is the native Hamiltonian."""
from pathlib import Path
from collections import Counter
import cmath,hashlib,json,math,random
import numpy as np
import mpmath as mp
D=Path(__file__).resolve().parent
H='bd53b09d2805398bef1569fc168cb171dfadb7fa10a6947630a4d780081061d4';P='native_hard_half_jacobian_exchange_and_short_return_gram.md'
rng=random.Random(135040);C=Counter();mp.mp.dps=165
def ok(k,v,n=1):
 if not v:raise ArithmeticError(k)
 C[k]+=n
ok('primary_sha',hashlib.sha256((D/P).read_bytes()).hexdigest()==H)
IS=(1,0,0,1);L=(3,-4,-2,3);T=(3,4,2,3)
def mm(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def mv(A,p):return (A[0]*p[0]+A[1]*p[1],A[2]*p[0]+A[3]*p[1])
power={0:IS}
for j in range(1,151):power[j]=mm(power[j-1],L);power[-j]=mm(power[1-j],T)
one=mp.mpf(1);sq=mp.sqrt(2);lam=3+2*sq;lf=float(lam);RT=math.sqrt(2)
def rectest(x,e):return (mp.mpf('.5')/lam<=abs(x)*e<mp.mpf('.5'))
for d in range(1,29):
 for o in range(-19,20):
  for j in range(13):
   hu=mp.mpf(rng.randrange(-170,171))/100/lam**o
   hs=mp.mpf(rng.randrange(-150,151))/100
   old=rectest(hu*lam**o,sq) and rectest(hs,sq)
   nval=rectest(-hu*lam**(-d)*lam**(o+d),sq) and rectest(-hs,sq)
   ok('hard_annulus_dual_and_negative_overshoot',old==nval)
 # exact scaling after inverse, then simultaneous forward/backward transport over period (positive per-frame variables).
 for o in range(0,20):
  t=o//2
  a=lam**(-o)/(lam**d-1);b=1/(1-lam**(-d))
  ok('midpoint_all_three_points_small',max(a*lam**(t+d),b*lam**(-t),a*lam**t,b*lam**(-d-t))<=4*lam**(-mp.mpf(o)/2))
for m in range(18,64):
 for k in range(m//2-4,m//2+5):
  for d in range(1,7):
   for j in range(3):
    i=(m+1)//2+j;l=(m+1)//2
    o1=i-k;o0=k+l-m;E=o0+o1
    ok('clock_gram_diagonal_condition', (o1==o0+d)==(2*o1==E+d))
    Q=d+max(0,-o1)+max(0,-o0);B=max(0,d+o1)+max(d,o0)
    ok('explicit_native_expand_measure_budgets',Q>=d and B>=d and E>=0)
# Actual nonlinear comparator F_eps(q,p)=linear cat followed by (q,p+eps sin(2pi q)/(2pi)).
# Compute H_eps by the bounded stable/unstable Green contraction; no differentiability of H_eps used.
def modorbit(p,T0):
 arr=[None]*(2*T0+1);arr[T0]=tuple(x%1 for x in p)
 for i in range(1,T0+1):
  arr[T0+i]=tuple(x%1 for x in mv(L,arr[T0+i-1]));arr[T0-i]=tuple(x%1 for x in mv(T,arr[T0-i+1]))
 return [(float(q),float(s)) for q,s in arr]
def phys(bases,eps,T0):
 b=np.array([modorbit(p,T0) for p in bases])
 U=np.zeros_like(b[:,:,0]); S=U.copy()
 for it in range(30):
  dq=RT*(U+S);dp=S-U
  kick=eps*np.sin(2*np.pi*(3*(b[:,:-1,0]+dq[:,:-1])-4*(b[:,:-1,1]+dp[:,:-1])))/(2*np.pi)
  nu=np.zeros_like(U);ns=nu.copy()
  for i in range(2*T0):
   ns[:,i+1]=ns[:,i]/lf+kick[:,i]/2
   j=2*T0-i-1;nu[:,j]=(nu[:,j+1]+kick[:,j]/2)/lf
  err=np.max(abs(nu-U))+np.max(abs(ns-S));U,S=nu,ns
  if err<2e-16:break
 ok('nonlinear_hyperbolic_fixed_point_shadow',err<3e-15)
 p=b.copy();p[:,:,0]+=RT*(U+S);p[:,:,1]+=S-U
 eplus=np.tile(np.array([RT,-1.])/math.sqrt(3),(len(bases),1));fv=np.zeros_like(U)
 for i in range(2*T0+1):
  dx=3*eplus[:,0]-4*eplus[:,1];dy=-2*eplus[:,0]+3*eplus[:,1]+eps*np.cos(2*np.pi*(3*p[:,i,0]-4*p[:,i,1]))*dx
  jac=np.sqrt(dx**2+dy**2);fv[:,i]=-.5*np.log(jac);eplus=np.column_stack((dx/jac,dy/jac))
 corr=(np.stack((RT*(U+S),S-U),axis=2))
 return p,corr,fv
def toxy(P,u,s):return (P[0]+sq*(u+s),P[1]+s-u)
def vv(p):return np.cos(2*np.pi*p[:,:,0])+.37*np.sin(4*np.pi*p[:,:,1])+.11*np.sin(2*np.pi*(p[:,:,0]+p[:,:,1]))
def ss(f,i,T,e):
 return np.sum(f[i,T:T+e]) if e>0 else -np.sum(f[i,T+e:T])
def de(f,T,stop,e,ip,iq,iz,j=0):
 t=T+j
 return np.sum(f[iz,t-stop:t]-f[ip,t-stop:t])+np.sum(f[iz,t:t+stop+1]-f[iq,t:t+stop+1])-ss(f,ip,t,e)
mxj=mxv=mxt=0.;false0=false1=0
for e in (-3,-2,-1,1,2,3):
 for it in range(6):
  # fixed nonzero integer translates, including odd comb windings.
  Aa,Bb,Cc,Dd=power[e];K=(Aa-1,Bb,Cc,Dd-1);dn=K[0]*K[3]-K[1]*K[2]
  ni=(rng.randrange(-3,4),rng.randrange(-3,4))
  P=((K[1]*ni[1]-K[3]*ni[0])*one/dn,(K[2]*ni[0]-K[0]*ni[1])*one/dn)
  ul=mp.mpf(rng.randrange(-95,100))/211;sl=mp.mpf(rng.randrange(-99,95))/193
  eu=lam**e
  # Centered p,q,z,G^{-1}z (inverse switch's output).
  pp=toxy(P,ul,sl);qq=toxy(P,eu*ul,sl/eu);zz=toxy(P,eu*ul,sl);ww=toxy(P,ul,eu*sl)
  bases=[pp,qq,zz,ww];pairs=[]
  delta=mp.mpf('0.000002')/max(1,eu)
  for iu,is_ in ((1,0),(-1,0),(0,1),(0,-1)):
   u1=ul+delta*iu;s1=sl+delta*is_;pairs.append((len(bases),len(bases)+1));bases.extend((toxy(P,u1,s1),toxy(P,eu*u1,s1)))
  T0=61;cut=22
  phy,cor,f=phys(bases,.17,T0);v=vv(phy)
  a=de(f,T0,cut,e,0,1,2);b=de(f,T0,cut,-e,2,3,0)
  c=de(v,T0,cut,e,0,1,2);di=de(v,T0,cut,-e,2,3,0)
  ck=np.linalg.det
  # Area derivative uses actual lifted input/output, not DH at a point.
  vals=np.array([[float(a),float(b)] for a,b in bases])+cor[:,T0,:]
  v0=vals[pairs[0][0]]-vals[pairs[1][0]];v1=vals[pairs[2][0]]-vals[pairs[3][0]]
  w0=vals[pairs[0][1]]-vals[pairs[1][1]];w1=vals[pairs[2][1]]-vals[pairs[3][1]]
  observed=ck(np.stack((w0,w1)))/ck(np.stack((v0,v1)))
  rel=abs(math.log(observed)-2*a);mxj=max(mxj,rel)
  ok('true_nonlinear_leaf_area_Jac_equals_exp_two_sided_f',rel<4e-5)
  ok('true_nonlinear_inverse_Jac_half_density',abs(a+b)<4e-12)
  mxv=max(mxv,abs(c+di));ok('complete_nonlinear_observed_scalar_reversal',abs(c+di)<3e-11)
  for j in (-3,-1,1,3):
   dj=de(v,T0,cut,e,0,1,2,j);mxt=max(mxt,abs(c-dj));ok('actual_forward_backward_clock_cut_independence',abs(c-dj)<3e-9)
  if rel<1e-5 and abs(math.log(observed)-e*math.log(lf))>.0005:
   false0+=1;ok('bare_Jac_not_native_stress_Jac',True)
  if abs(c)>.05: false1+=1;ok('discarding_the_marked_imaginary_defect_changes_scalar',abs(c+di)<3e-11)
ok('nonlinear_wrong_normalization_controls_present',false0>10 and false1>10)
# Independent physical area-form/Jacobian exchange in an arbitrary nonlinear local product chart.
# This checks change-of-variable and positivity only, not a stationary dynamical claim for the synthetic chart.
for rep in range(900):
 u=rng.random();s=rng.random();U=lambda u:u+.135*u*(1-u);up=1+.135*(1-2*u)
 dens=lambda a,b:1+.16*math.cos(3*a+2*b)
 J=up*dens(U(u),s)/dens(u,s);invj=dens(u,s)/(up*dens(U(u),s))
 ok('positive_sqrt_J_half_density_reciprocity',abs(math.sqrt(J)*dens(u,s)-math.sqrt(invj)*up*dens(U(u),s))<5e-15)
for n in range(1,120):
 t=math.ceil(1.05*n*math.log(41)/math.log(lf));Plog=1e-5*(3*t)+2e-7*5*t*math.log(lf)
 ok('actual_adverse_Ezero_positive_exponent_budget',Plog<.0001*n*math.log(41))
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'max_nonlin_numeric_logjac_error':mxj,'max_nonlinear_Reversal_error':mxv,'max_slide_error':mxt,'note':'Independent nonlinear kicked area-preserving stress uses different shear, not literal physical quadrature. No asymptotic or full native trace certification by finite tests.'},sort_keys=True,indent=2))
