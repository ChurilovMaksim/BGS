"""Finite verifiers, with genuine noncommutative rotor 2nd moment and separate ODE/orbit controls."""
if not __debug__: raise RuntimeError('Assertions must be enabled.')
from fractions import Fraction as R
from itertools import product
import math,json,numpy as np,mpmath as mp
from scipy.integrate import solve_ivp
rng=np.random.default_rng(2027010241)
# Exact rational-circle identity and lags for each k, with origin, opposite points, huge/small gaps.
def mul(z,y):return(z[0]*y[0]-z[1]*y[1],z[0]*y[1]+z[1]*y[0])
trig=lags=0
for k in range(1,21):
 tags=[j-i for i in range(k) for j in range(1,k+1)];ww=[tags.count(l)-tags.count(-l) for l in range(1,k+1)];assert ww==[2]*(k-1)+[1];assert sum(l*w for l,w in enumerate(ww,1))==k*k;lags+=k
 for d in (1,3,7,23,1003):
  for n in (-17,-2,-1,0,1,3,19):
   t=R(n,d);z=((1-t*t)/(1+t*t),2*t/(1+t*t));p=R(1),R(0);s=R(0)
   for w in ww:p=mul(p,z);s+=w*p[1]
   assert s==(0 if not n else (1-p[0])*z[1]/(1-z[0]));trig+=1
# Every sign-change itinerary with roots of orders 1..4 and total multiplicity <=14: zeros of even order, stationary inflections and both orientations included.
countSigns=multiple=0
for j in range(1,10):
 for pat in product(range(1,5),repeat=j):
  e=sum(pat)
  if e>14 or e%2:continue
  for sg in (-1,1):
   sign=sg;up=dn=flat=0
   for o in pat:
    if o%2:sign=-sign
    if o>1:flat+=1
    elif sign>0:up+=1
    else:dn+=1
   assert sign==sg and 2*up<=e and 2*(dn+flat)<=e;countSigns+=1;multiple+=any(o>=3 for o in pat)
# All 4-grid multiplicities with actual stationary/nonstationary laws, exact rational fields and second derivatives.
quadstat=unstable=design=cell=0;sin4=[0,1,0,-1];cos4=[1,0,-1,0]
for n in (5,8,11,12,17,29):
 for a in range(n+1):
  for b in range(n+1-a):
   for c in range(n+1-a-b):
    z=[a,b,c,n-a-b-c];S=[i for i in range(4) if z[i]]
    for ws in ((1,),(2,1),(3,2,1),(1,3,4,2)):
     k=len(ws);lf=range(1,k+1);m=[(sum(z[i]*cos4[(l*i)%4] for i in S),sum(z[i]*sin4[(l*i)%4] for i in S)) for l in lf];F=[sum(w*(x*sin4[l*j%4]-y*cos4[l*j%4]) for l,(x,y),w in zip(lf,m,ws)) for j in range(4)];ff=[sum(l*w*(x*cos4[l*j%4]+y*sin4[l*j%4]) for l,(x,y),w in zip(lf,m,ws)) for j in range(4)];Ad=sum(l*w*(x*x+y*y) for l,(x,y),w in zip(lf,m,ws));assert sum(z[i]*ff[i] for i in S)==Ad;cell+=1
     if any(F[i] for i in S):continue
     quadstat+=1
     if not Ad:design+=1;continue
     assert len(S)<=2*k
     if any(ff[i]>0 and z[i]>1 for i in S):unstable+=1
     else:
      B=sum(l*w for l,w in zip(lf,ws));assert Ad<=k*k*B;H=sum(1/(l*w) for l,w in zip(lf,ws));assert n<=k*(k+1)+2*k*math.sqrt(B*H)+1e-10
# Eigenphase grid includes degenerate stationary countercontrols even beyond the phase-count threshold.
assert unstable>50 and quadstat>200 and design>0
# True literal small-U matrix at >100 digits, averaged over complete projective 2-design rays. This precisely reproduces the nontrivial nonsymmetric Hermitian orbit Q=P−I/n at second order, not its higher moments.
mp.mp.dps=106;actual=[];gammaErr=0;mpj=mp.j
def native(n):
 e=lambda s:mp.exp(2*mp.pi*mpj*(s%n)/n);A=mp.zeros(n);M=mp.zeros(n);r=lambda x:(1-mp.cos(2*mp.pi*7*x/n))*(1+mp.cos(2*mp.pi*x/n))
 for x in range(n):
  A[x,x]=mp.cos(2*mp.pi*7*x/n)+r(x)/10+r(x)*mp.sin(2*mp.pi*x/n)/100-mp.mpf('.1');v=mp.mpc(-3,-4)/5*r((x+pow(2,-1,n))%n)/200;A[x,(x+1)%n]=v;A[(x+1)%n,x]=mp.conj(v)
  for y in range(n):M[x,y]=e(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n)
 U=mp.expm(mpj*mp.mpf('1e-80')*n*A)*M;assert mp.norm(U-M)>mp.mpf('1e-82') and mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-97');return U,M,e
for n in (3,5):
 U,M,e=native(n);Gs=[mp.diag([int(j==i)-R(1,n) for j in range(n)]) for i in range(n)]
 for a,b in product(range(n),repeat=2):
  v=mp.matrix([e(a*j*j+b*j)/mp.sqrt(n) for j in range(n)]);Gs.append(v*v.H-mp.eye(n)/n)
 for k in (1,2,4):
  p=[mp.eye(n)]
  for j in range(k):p.append(p[-1]*U)
  expected=mp.zeros(n);gamma=mp.mpf(1)/(n+1)
  for j in range(1,k+1):
   m=sum(p[j][z,z] for z in range(n))/n;expected+=gamma*(1 if j==k else 2)*(mp.conj(m)*p[j]-m*p[j].H)/2
  avg=mp.zeros(n)
  for G in Gs:
   F=mp.zeros(n)
   for H in p[:-1]:F+=H*G*H.H
   B=U*F*U.H;avg-= (F*B-B*F)/(2*len(Gs))
  err=mp.norm(avg-expected);assert err<mp.mpf('1e-96');gammaErr=max(gammaErr,float(err));actual.append((n,k,len(Gs),mp.nstr(mp.norm(U-M),7)))
# In the full two chains, track an adapted conjugating frame through several independent dates. Replacing the next orientation by a fixed raw orientation in the conjugated chain need not preserve this pathwise equality.
from scipy.linalg import expm
adj=lambda z:z.conj().T
pathchecks=0;badg=0;maxpath=0.
for n in (3,5):
 for k in (1,2,4):
  for h in (.06,.19):
   X=np.diag(np.exp(1j*np.r_[0.,0.,rng.uniform(.1,2.4,n-2)]));Y=X.copy();S=np.eye(n,dtype=complex);Bwrong=Y.copy()
   for tick in range(7):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));V=np.linalg.qr(z)[0];G=V@np.diag(np.linspace(-1,1,n))@adj(V);P=np.linalg.matrix_power(X,k);D=G-P@G@adj(P);X=expm(1j*h*D)@X
    def step(Q,G):
     F=sum(np.linalg.matrix_power(Q,j)@G@adj(np.linalg.matrix_power(Q,j)) for j in range(k));B=Q@F@adj(Q);L=expm(-1j*h*F);return L@expm(1j*h*(F-B))@expm(1j*h*B)@Q,L
    Y,A=step(Y,S@G@adj(S));S=A@S;Bwrong,_=step(Bwrong,G);err=np.linalg.norm(S@X@adj(S)-Y);assert err<2e-12;maxpath=max(maxpath,err);pathchecks+=1
   badg+=abs(np.trace(Y)-np.trace(Bwrong))>1.e-10
assert badg>=9
# Repeatable full nonlinear dynamical replay, nonuniform unequal atom masses, condition (3) and highly clustered initial phases, analytic spacing-entropy derivative on arbitrary initial supports; singular collision and q-clock adverse controls.
def get(th,v,w):
 l=np.arange(1,len(w)+1.);z=np.exp(1j*th[:,None]*l[None,:]);m=v@z;s=z*m.conj();return np.imag(s)@w,np.real(s)@(l*w),np.sum(w/l*abs(m)**2),np.sum(l*w*abs(m)**2)
smooth=0;terminal=0.;ent=0;eerrors=[]
for k in (1,2,3,4):
 w=np.array([2.]*(k-1)+[1.]);l=np.arange(1,k+1);B=l@w;H=np.sum(1/(l*w));C3=(l**3)@w
 for n in (math.ceil(2*(k*(k+1)+2*k*np.sqrt(B*H)))+3,math.ceil(3*(k*(k+1)+2*k*np.sqrt(B*H)))+7):
  v=rng.uniform(.8,1.2,n);v/=v.sum();assert max(v)*(k*(k+1)+2*k*np.sqrt(B*H))<1
  a=np.sort(np.r_[rng.uniform(-1.5,.4,n//2),rng.uniform(.1,5.3,n-n//2)]%(2*np.pi));RHS=lambda t,y:get(y,v,w)[0];sol=solve_ivp(RHS,(0.,70.),a,method='DOP853',rtol=2e-10,atol=2e-12,t_eval=np.arange(0,71,2));assert sol.success
  ee=[]
  for th in sol.y.T:
   F,dF,E,A=get(th,v,w);gap=np.diff(np.r_[th,th[0]+2*np.pi]);assert gap.min()>0
   e1=-sum(v*(np.roll(F,-1)-F)/gap);assert e1<=-A+np.pi*max(v)*np.sqrt(C3*A)+2e-12
   assert e1<=(-A+np.pi**2*max(v)**2*C3)/2+2e-12;assert abs(sum(v*dF)-A)<2e-12;ee.append(E);ent+=1
  assert max(np.diff(ee))<2e-12 and ee[-1]<3e-15;terminal=max(terminal,ee[-1]);smooth+=1
for k in (1,2,3,4):
 w=np.array([2.]*(k-1)+[1.]);f,_,E,_=get(np.zeros(9),np.ones(9)/9,w);assert max(abs(f))==0 and E>.9
 a=2*np.pi*np.repeat(np.arange(k+1),6)/(k+1);f,_,E,_=get(a,np.ones(len(a))/len(a),w);assert E<1e-27 and np.min(np.diff(a))==0
print(json.dumps(dict(exact_rational_cot_filters=trig,exact_lag_coefficients=lags,cyclic_signed_zero_itineraries=countSigns,including_multiple_orders_ge_three=multiple,true_integer_quarter_phase_laws=cell,exact_critical_cases=quadstat,negative_collision_splitting_directions=unstable,quarter_grid_design_laws=design,literal_native_n_k_orientations_and_nonzero_kick=actual,maximum_actual_matrix_covariance_residual=gammaErr,unequal_mass_global_ode_trajectories=smooth,spacing_entropy_gradient_checks=ent,maximum_terminal_fourier_energy=terminal,degenerate_adverse_pairs=4,sequential_true_class_gauge_checks=pathchecks,max_sequential_conjugation_error=maxpath,wrong_untransported_path_controls=int(badg),seed=2027010241),sort_keys=True,indent=2))
