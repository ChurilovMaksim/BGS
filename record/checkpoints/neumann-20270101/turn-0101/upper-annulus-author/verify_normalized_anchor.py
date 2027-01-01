"""Finite exact exponent and spectral-mark checks + independently constructed physical axes for a genuinely nonlinear Anosov stress. Not an actual-tau trace evaluation."""
from pathlib import Path
from collections import Counter
import hashlib,math,random,json
from fractions import Fraction as Q
import mpmath as mp
import numpy as np
rng=random.Random(741765);mp.mp.dps=145
ROOT=Path(__file__).resolve().parents[2];C=Counter()
def ck(k,b,n=1):
 if not b:raise ArithmeticError(k)
 C[k]+=n
for nm,hs in [('frontier_falsifier/annular_trace/native_normalized_anchor_chronological_trace_and_large_log_annulus.md','bb7a85f5a7790002d5397b52573ddb92509e967085369ad85b3fcd57e4fe7ad4'),('frontier_falsifier/macrogates/native_hard_half_jacobian_exchange_and_short_return_gram.md','bd53b09d2805398bef1569fc168cb171dfadb7fa10a6947630a4d780081061d4'),('relay-audit/source727/mathematics/fixed-map/native_conjugacy_digit_near_sharp_pressure_dephasing.md','68730052e6ecc2ff430fd8f6b57eb6f36cf6e1dadb32aca97633ddac7901bcff'),('relay-audit/source727/mathematics/fixed-map/native_exact_corrected_short_clock_supertrace.md','2ace261aec213606d92fd80eeefb7e06ce8b33246de7b752ac1189b608301f3d')]:
 ck('actual_source_pin',hashlib.sha256((ROOT/nm).read_bytes()).hexdigest()==hs)
I=(1,0,0,1);L=(3,-4,-2,3);T=(3,4,2,3)
def mm(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def mv(A,p):return A[0]*p[0]+A[1]*p[1],A[2]*p[0]+A[3]*p[1]
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
powers={0:I}
for i in range(1,111):powers[i]=mm(L,powers[i-1]);powers[-i]=mm(T,powers[1-i])
sq=mp.sqrt(2);la=3+2*sq;lf=float(la);rr=math.sqrt(2);EU=(sq,-mp.mpf(1));ES=(mp.mpf('.5'),1/(2*sq))
def orbit(P,B):
 A=[None]*(2*B+1);A[B]=tuple(t%1 for t in P)
 for s in range(1,B+1):
  A[B+s]=tuple(t%1 for t in mv(L,A[B+s-1]));A[B-s]=tuple(t%1 for t in mv(T,A[B-s+1]))
 return [(float(q),float(p)) for q,p in A]
def shadow(Ps,B,eps):
 x=np.array([orbit(P,B) for P in Ps]);a=np.zeros_like(x[:,:,0]);b=a.copy()
 for it in range(32):
  kick=eps*np.sin(2*np.pi*(3*(x[:,:-1,0]+rr*(a[:,:-1]+b[:,:-1]))-4*(x[:,:-1,1]+b[:,:-1]-a[:,:-1])))/(2*np.pi)
  un=np.zeros_like(a);st=un.copy()
  for i in range(2*B):
   st[:,i+1]=st[:,i]/lf+kick[:,i]/2;j=2*B-i-1;un[:,j]=(un[:,j+1]+kick[:,j]/2)/lf
  err=np.max(abs(un-a))+np.max(abs(st-b));a,b=un,st
  if err<2e-16:break
 ck('true_two_sided_hyperbolic_conjugacy_fixed_point',err<3e-15)
 x[:,:,0]+=rr*(a+b);x[:,:,1]+=b-a
 return x
def frame(X,eps):
 J=[];n=len(X)
 for q,p in X:
  k=eps*math.cos(2*math.pi*(3*q-4*p));J.append(np.array([[3.,-4.],[-2.+3*k,3.-4*k]]))
 U=np.zeros((n,2));V=np.zeros((n,2));R=[]
 U[0]=[rr/math.sqrt(3),-1/math.sqrt(3)];V[-1]=[rr/math.sqrt(3),1/math.sqrt(3)]
 for t in range(n-1):
  w=J[t]@U[t];R.append(np.linalg.norm(w));U[t+1]=w/R[-1];j=n-2-t;w=np.linalg.solve(J[j],V[j+1]);V[j]=w/np.linalg.norm(w)
 for i in range(n):V[i]/=sig(U[i],V[i])
 return U,V,np.array(R)
fixed_scale_neg=0;worst=0.;chronology=0
for d in (7,8,9,10,12,16,19):
 for jcase in range(4):
  t=min(d-1,4+jcase);j=t//2;a=1;A=powers[d];g=(rng.randrange(-1000001,1000002),rng.randrange(-1000001,1000002));den=(A[0]-1)*(A[3]-1)-A[1]*A[2]
  P=(mp.mpf((A[3]-1)*g[0]-A[1]*g[1])/den,mp.mpf((A[0]-1)*g[1]-A[2]*g[0])/den)
  center=lambda h:tuple(x%1 for x in mv(powers[h],P))
  c=1/(1-la**(-d));U0=1/(2*sq);S0=1
  B=48;cut=8;Ps=[center(0)];jobs=[]
  for when,axis,scale in [(j,'u',-c*la**(j-t)),(j,'s',c*la**(-j)),(t-a,'u',-c*la**(-a)),(a,'s',c*la**(-a))]:
   base=center(when);start=len(Ps);Ps.append(base)
   direction=EU if axis=='u' else ES;up=U0 if axis=='u' else S0
   for v in (-up,-up/la,up/la,up):
    Ps.append(tuple(base[k]+scale*v*direction[k] for k in range(2)))
   jobs.append((start,axis))
  X=shadow(Ps,B,.17);u0,v0,r0=frame(X[0],.17);rv=lambda j,l:float(np.prod(r0[B+j:B+j+l]))
  lens=[]
  for first,axis in jobs:
   u,v,rt=frame(X[first],.17);ts=B-cut if axis=='u' else B+cut;A= []
   for z in range(first+1,first+5):
    dif=(X[z,ts]-X[first,ts]+.5)%1.-.5
    if axis=='u':l=sig(dif,v[ts])*np.prod(rt[ts:B])
    else:l=sig(u[ts],dif)*np.prod(rt[B:ts])
    A.append(l)
   ll=abs(A[1]-A[0])+abs(A[3]-A[2]);ck('physical_normalized_axis_positive_two_sign_aperture',ll>0);lens.append(ll)
  lhs=lens[0]*lens[1];rhs=lens[2]*lens[3]*rv(t-a,a)*rv(0,a)/rv(0,t);err=abs(lhs/rhs-1);worst=max(worst,err)
  ck('independent_moving_axis_actual_r_t_and_fixed_endmarks',err<.00012)
  if abs(rv(0,t)/lf**t-1)>.0005 and err<.0001:
   fixed_scale_neg+=1;ck('replacing_partial_r_t_by_bare_clock_weight_fails',abs(lhs/(rhs*rv(0,t)/lf**t)-1)>.0002)
  if abs(rv(0,t)/(np.prod(r0[B+d-t:B+d]))-1)>.001:chronology+=1
ck('different_trajectories_and_chronological_half_weights_present',fixed_scale_neg>=22 and chronology>=16)
# Numeric cone only after exact rational upper bracket on lambda; rational integer power comparison avoids near-one numerical recurrence.
qmin=Q(58284270,10**7);qmax=Q(58284273,10**7);z=Q(1,100000)
ck('true_norm_bunching_three_decimal_gamma', (qmax+z)**399 < Q(992,1000)**200*(qmin-z)**400)
ck('symplectic_frame_correctly_normalized',abs(sig(EU,ES)-1)<mp.mpf('1e-120'))
for x in range(102):
 for E in range(310-x,840):
  xx=Q(x,100);dd=Q(E,100);b=min(Q(490,1000)*dd-1,Q(165,1000)*dd,Q(549,1000))
  ck('explicit_two_chronological_relative_exponent_budget',xx+2*b>=Q(1023,1000))
for d in range(1,54):
 for t in range(d+1):
  factors=[Q(rng.randrange(570,600),100) for _ in range(d)]
  kap=[Q(rng.randrange(995,1003),1000) for _ in range(d)];kap.append(kap[0])
  r=math.prod(factors[:t]);ap=math.prod(factors[i]*kap[i+1]/kap[i] for i in range(t))
  ck('correct_horizontal_line_endpoint_coboundary',ap==r*kap[t]/kap[0])
  ck('full_open_chronology_not_swapped',math.prod(factors)==math.prod(factors[t:])*r)
for d in range(13,111):
 for j in range(d):
  w=math.ceil(d/6)+2
  hits=[0]*d
  for h in (0,j):
   for s in range(-w,w+1):hits[(h+s)%d]+=1
  ck('two_actual_wrapped_digit_windows_uniform_multiplicity',max(hits)<=4)
for m in (21,51,111,164):
 for j in range(12):
  # factors in a common norm must be chronological; generate exact nonnormal 2x2 contractions; trace vs dimension bound.
  A=np.identity(2);t=rng.randrange(m);N=2
  for i in range(m):
   ang=rng.random()*6.2;uu=np.array([[math.cos(ang),-math.sin(ang)],[math.sin(ang),math.cos(ang)]])
   v=np.diag([1,.3])@uu;A=(v*(1/lf if i<t else 1))@A
  ck('same_space_unitary_dimension_prefactor_not_square_root',abs(np.trace(A))<=N*lf**(-t)*(1+1e-9))
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'max_actual_shear_normalized_axis_relative_error':worst,'scope':'finite nonlinear sine-shear stress, exact dimension/rate/multiplier obligations; continuum native proof in frozen source'},sort_keys=True,indent=2))
