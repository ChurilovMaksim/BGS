if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter,defaultdict
import hashlib,json,math,cmath,itertools
import numpy as np
from mpmath import mp
mp.dps=145
cnt=Counter();bad=Counter();eps={};rng=np.random.default_rng(625930)
def ck(k,t):
 if not t:raise AssertionError(k)
 cnt[k]+=1
def err(k,x,tol=4e-10):
 x=float(abs(x));eps[k]=max(eps.get(k,0),x);ck(k,x<tol)
def adv(k,t):
 if t:bad[k]+=1
# Thermal: direct ordinary real midpoint Hamiltonian and both Hamiltonian vector components BEFORE a Fourier expansion, on a physical q,p grid.
pi=mp.pi;rt2=mp.sqrt(2);la=3+2*rt2;kappa=mp.mpf('1e-80')/(2*pi);gg={}; gridnorm=[]
for Q,H in [(39,5),(67,7),(89,5)]:
 wq=[mp.exp(2j*pi*i/Q) for i in range(Q)];wp=[mp.exp(2j*pi*j/H) for j in range(H)];vals=[]
 for i in range(Q):
  th=2*pi*i/Q;sn=mp.sin(th);co=mp.cos(th);b=mp.cos(7*th);bs=mp.sin(7*th)
  r=(1-b)*(1+co);dr=2*pi*(7*bs*(1+co)-(1-b)*sn); rs=(1+b)*(1-co);drs=2*pi*(-7*bs*(1-co)+(1+b)*sn)
  for j in range(H):
   z=wp[j];v=(-3*z.real+4*z.imag)/5;dv=2*pi*(3*z.imag+4*z.real)/5
   g=b+r/10+r*sn/100+rs*v/100-mp.mpf('.1');gq=-14*pi*bs+dr/10+(dr*sn+r*2*pi*co)/100+drs*v/100;gp=rs*dv/100
   vals.append((i,j,g,gp,-gq))
 support={}
 for a,b in itertools.product(range(-9,10),(-1,0,1)):
  v=[mp.mpc(0) for i in range(3)]
  for i,j,g,xx,yy in vals:
   w=wq[(-a*i)%Q]*wp[(-b*j)%H]/(Q*H)
   v[0]+=w*g;v[1]+=w*xx;v[2]+=w*yy
  err('145_digit_grid_Xg_both_Hamiltonian_component_signs',max(abs(v[1]-2j*pi*b*v[0]),abs(v[2]+2j*pi*a*v[0])),1e-137)
  if abs(v[0])>mp.mpf('1e-72'):support[a,b]=v
 ck('full_actual_ordinary_native_support',len(support)==32)
 err('independent_full_midpoint_seventh_DFT',support[7,0][0]-mp.mpf(9)/20,1e-138)
 if gg:
  for p0 in support:err('distinct_physical_quadrature_recovery',max(abs(z-z2) for z,z2 in zip(gg[p0],support[p0])),1e-136)
 gg=support
# True finite periodic-grid Green coefficient by folding actual physical Xg before summing the stable/unstable Green series.
# No subtraction at double precision at 10^-80; geometric tail is summed as an infinite periodic series.
L=-441*pi**2*kappa/(5*rt2); thermal={}
for q in (59,73,83,103,127,167,211,307,331,383,503,911):
 orbit=[(7,0)];a,b=7,0
 for j in range(1,4*q+4):
  a,b=((3*a+2*b)%q,(4*a+3*b)%q)
  if (a,b)==(7,0):break
  orbit.append((a,b))
 period=len(orbit);left=mp.mpc(0);right=mp.mpc(0);first=period
 for j in range(period):
  for where in (1,-1):
   idx=orbit[(-where*j)%period];p0=tuple(t-q if 2*t>q else t for t in idx)
   if p0 not in gg:continue
   if j:first=min(first,j)
   g,xx,yy=gg[p0];up=(xx+rt2*yy)/2;down=(xx-rt2*yy)/2
   if where==1:left-=la**(-j)*up/(1-la**(-period))
   else:right+=la**(-j if j else -period)*down/(1-la**(-period))
 value=2j*pi*kappa*7*(left+right);rel=abs((value-L)/L)
 ck('entire_infinite_sampled_Green_at_actual_strength',rel<20*la**(-first)+mp.mpf('1e-132'))
 ck('inverse_not_forward_conjugacy',value.real<0)
 adv('opposite_root_transport_sign_detected',abs(value+L)>abs(L))
 thermal[str(q)]=(period,first,mp.nstr(rel,5))
RA=mp.mpf('1e55');M=mp.mpf('6e12');d1=mp.mpf('6.2e-98');d2=mp.mpf('1.3e-97')
for ap in ['1e-110','1e-70','.01','.49','.5','.51','.99','1']:
 a=mp.mpf(ap);qv=a/RA
 # Deliberately adversarial analytic complex second and cubic coefficients as large as their individual Cauchy budgets.
 for ang in np.linspace(0,6,9):
  c=L+d1*mp.exp(1j*ang);r2=M/RA**2*mp.exp(-1j*ang);r3=M/RA**3*mp.exp(.3j+1j*ang)
  g=a*c+a*a*r2+a**3*r3;gp=c+2*a*r2+3*a*a*r3
  slope=2*(mp.conj(g/a)*gp).real
  ck('true_temperature_derivative_margin_at_tiny_a',mp.mpf('1.8e-156')<slope<mp.mpf('2.1e-156'))
ck('physical_huge_temperature_disk_Holder_cost',100*(mp.mpf('1e55')*mp.mpf('1e12')*mp.mpf('1e-80')+mp.mpf('1e-14')*mp.mpf('1e4'))<mp.mpf('1e-5'))
ck('single_statistic_physical_magnitude_vs_energy_threshold',(abs(L)/2+mp.mpf('1e-129'))**2<mp.mpf('1e5')*kappa**2<(abs(L)-mp.mpf('1e-129'))**2)
# Actual cyclic charge arithmetic, comparator fixed degree (not priority over historically stronger signed blank bounds).
T=((3,2),(4,3))
def mv(A,x):return tuple(A[i][0]*x[0]+A[i][1]*x[1] for i in (0,1))
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in (0,1)) for j in (0,1)) for i in (0,1))
def tp(k):
 a=((1,0),(0,1));b=T
 while k:
  if k%2:a=mm(a,b)
  b=mm(b,b);k//=2
 return a
for m in (163,173,191,213,225,249):
 S=tp(m);M=((S[0][0]-1,S[0][1]),(S[1][0],S[1][1]-1));adj=((M[1][1],-M[0][1]),(-M[1][0],M[0][0]));det=abs(M[0][0]*M[1][1]-M[0][1]*M[1][0])
 key=lambda v:tuple(c%det for c in mv(adj,v))
 a=[];v=(7,0)
 for j in range(m):a.append(key(v));v=mv(T,v)
 b=Counter(tuple((x-y)%det for x,y in zip(a[i],a[j])) for i in range(m) for j in range(m))
 bound=0;n=0
 for i in range(m):
  for j in range(m):
   if min((i-j)%m,(j-i)%m)<=80:continue
   d=tuple((x-y)%det for x,y in zip(a[i],a[j]))
   ck('complete_signed_two_force_comparator_multiplicity',b[d]==1 and d!=(0,0));n+=1;bound+=b[d]
 ck('native_full_cyclic_comparator_exact_mass',n==m*(m-161) and bound==m*(m-161))
 if m==225:
  v1=mv(tp(0),(7,0));v2=mv(tp(85),(-7,0));net=tuple(x+y for x,y in zip(v1,v2));ck('nonattainable_individuals_genuine_attainable_net',any(x%41 for x in v1) and any(x%41 for x in v2) and all(x%41==0 for x in net) and key(net)!=(0,0))
# Independent Fourier-Weyl physical Gabor code and exact Wick H^2 kernel on five prime/composite odd tori.
for N in (5,7,9,11,15):
 G=list(itertools.product(range(N),repeat=2));idx={e:i for i,e in enumerate(G)};j=np.arange(N);X=[];W=[];w=np.exp(2j*np.pi/N)
 psi=sum(np.exp(-np.pi*(j+t*N)**2/N) for t in range(-4,5));psi/=np.linalg.norm(psi)
 for a,b in G:
  V=np.zeros((N,N),complex);V[j,(j+b)%N]=w**(a*((j+b*((N+1)//2))%N));W.append(V);v=V@psi;X.append(np.outer(v,v.conj()))
 W=np.array(W);X=np.array(X);s=np.array([abs(np.vdot(psi,V@psi))**2 for V in W]);k=s/N;qq=s*s;qq[0]=0
 for r in (1,2,N//2,N):
  V,_=np.linalg.qr(rng.normal(size=(N,r))+1j*rng.normal(size=(N,r)));frames=[V@V.T.conj()]
  if r==1:frames.append(X[0])
  for P in frames:
   h=np.array([np.linalg.norm(P@U@P,'fro')**2/r for U in W]);px=np.array([np.trace(P@v).real for v in X]);B=np.dot(px,px)/(N*r);DD=px.max();rB=np.sum(px[:,None,None]*X,axis=0)/N
   chan=np.sum(k[:,None,None]*(W@P@W.conj().transpose(0,2,1)),axis=0);nL=np.sum((qq/N)[:,None,None]*(W@P@W.conj().transpose(0,2,1)),axis=0)
   err('genuine_K_measure_prepare_vs_random_Weyl_conjugation',np.linalg.norm(chan-rB))
   err('exact_compressed_linear_Gaussian_HS_second_moment',np.trace(P@nL).real/r-(qq@h/N))
   err('geometric_b_descriptor_from_HS_dual_channel',B-np.dot(k,h))
   ck('Holder_typical_criterion_with_scalar_1_over_N',(qq@h/N+1/N)**(1/3)*np.real((np.sqrt(s)@h/N)**(2/3))+1e-12>=B)
   ck('worst_input_true_mean_operator_is_bounded_by_d',np.linalg.eigvalsh(nL).max()<=DD+1e-12)
   for e in G:
    i=idx[e];ae=0.;kk=0
    for A,(p,qv) in enumerate(G):
     t=((e[0]-p)%N,(e[1]-qv)%N);b=idx[t];phase=w**(p*t[1]-qv*t[0]);ae+=qq[A]*qq[b]*(1+phase.real)/N**2;kk+=k[A]*k[b]
    ck('true_centered_quadratic_cross_Wick_coefficient',0<=ae+1e-13 and ae<=2*kk+1e-12)
    if i==0:adv('dropping_random_scalar_after_nonlinearity_is_wrong',ae>1e-3)
  # Exact posterior mixture after arbitrary predetermined priors and adaptive threshold sets: all uniforms bounded by max over endpoints, not adaptive priors.
 for j0 in range(15):
  pi0=rng.random(N)**7;pi0/=sum(pi0);ee=.4+.2*(rng.random(N)-.5);z=pi0@ee;poster=pi0*ee/z
  ck('full_rare_prior_infinitesimal_event_normalization',np.linalg.norm(pi0-poster,1)/2<=sum(pi0*abs(ee-.4))/z+1e-12)
if len(bad)!=2 or min(bad.values())<4:raise AssertionError(bad)
print(json.dumps(dict(status='PASS',checks=cnt,negative=bad,total=sum(cnt.values()),max_errors=eps,thermal_physical_grid=thermal),sort_keys=True,indent=2))
