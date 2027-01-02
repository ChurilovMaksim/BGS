"""Finite true time‐tap controls. Fixed finite tests of the general asymptotic mechanism only."""
if not __debug__:raise RuntimeError('Assertions must be enabled.')
from itertools import product
from fractions import Fraction as R
import math,json,numpy as np,mpmath as mp
from scipy.linalg import expm
from scipy.optimize import linear_sum_assignment
rng=np.random.default_rng(2027010246);pi=np.pi
# Exact cyclic coefficient group algebra of independent whole lags. For each distinct initial spectral ratio of order q, all off-diagonal tap terms have constant coefficient vector and therefore vanish at every nontrivial qth root.
filt=counts=0;bad=0;ms=[[R(1,2)]*2,[R(1),R(0)],[R(4,3),-R(1,3)],[R(2,3),R(2,3),-R(1,3)],[R(1),R(-1)],[R(1,4)]*4]
for q in range(2,13):
 for co in ms:
  m=len(co);d=[R(0)]*q;sets=q**(m-1)
  for ks in product(range(q),repeat=m-1):
   K=(0,*ks)
   for i,j in product(range(m),repeat=2):d[(K[i]-K[j])%q]+=co[i]*co[j]
  d=[v/sets for v in d];v=sum(c*c for c in co);assert all(x==d[1] for x in d[1:]);assert d[0]-d[1]==v and sum(d)==sum(co)**2;filt+=1;counts+=sets
# Aliased common multiple of a single lag at the three-tap beta-two prescription fails at a real opposite phase.
c=ms[3];wrong=sum((c[0]+c[1]*(-1)**j+c[2]*(-1)**(2*j))**2 for j in (0,1))/2;assert wrong==R(5,9) and sum(x*x for x in c)==1
# Exact 2nd-order drift and center on the actual literal U at 113 digits, with nonzero tau and noncommuting deterministic Hermitian kicks. First- and second-order coefficients tested by direct diagonalization of the physical matrix exponential.
mp.mp.dps=112;ii=mp.j
def native(n):
 e=lambda s:mp.exp(2*mp.pi*ii*(s%n)/n);A=mp.zeros(n);M=mp.zeros(n);r=lambda x:(1-mp.cos(2*mp.pi*7*x/n))*(1+mp.cos(2*mp.pi*x/n))
 for x in range(n):
  A[x,x]=mp.cos(2*mp.pi*7*x/n)+r(x)/10+r(x)*mp.sin(2*mp.pi*x/n)/100-mp.mpf('.1');v=mp.mpc(-3,-4)/5*r((x+pow(2,-1,n))%n)/200;A[x,(x+1)%n]=v;A[(x+1)%n,x]=mp.conj(v)
  for y in range(n):M[x,y]=e(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n)
 U=mp.expm(ii*mp.mpf('1e-80')*n*A)*M;assert mp.norm(U-M)>mp.mpf('1e-82') and mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-102');return U,M
native_results=[];native_steps=0;mx0=mp.mpf(0);mx1=mp.mpf(0)
for n in (3,5):
 U,M=native(n);Z,V=mp.eig(U);V=mp.matrix([[V[i,j]/mp.norm(V[:,j]) for j in range(n)] for i in range(n)]);assert mp.norm(V.H*V-mp.eye(n))<mp.mpf('1e-100');gap=min(abs(a-b) for i,a in enumerate(Z) for b in Z[i+1:]);assert gap>mp.mpf('.1')
 G=mp.matrix([[mp.mpc((i+1)*(j+1)+int(i==j),i-j)/(n*n) for j in range(n)] for i in range(n)]);g=V.H*G*V;h=mp.mpf('1e-16');per=0
 for rr in (0,3,5,7):
  for co in (ms[0],ms[3],ms[4]):
   A=mp.zeros(n);Ks=[0,rr,2*rr+1][:len(co)]
   for cf,K in zip(co,Ks):A+=mp.mpf(cf.numerator)/cf.denominator*(U**K)*G*((U.H)**K)
   a=V.H*A*V;z1=mp.eig(mp.expm(ii*h*A)*U,left=False,right=False);z0=mp.eig(mp.expm(-ii*h*A)*U,left=False,right=False)
   for i,z in enumerate(Z):
    p=mp.arg(min(z1,key=lambda y:abs(z-y))/z);m=mp.arg(min(z0,key=lambda y:abs(z-y))/z);v0=mp.re(sum(co)*g[i,i]);v2=sum(abs(a[i,j])**2*mp.cot(mp.arg(z/Z[j])/2) for j in range(n) if i!=j);e0=abs((p-m)/(2*h)-v0);e1=abs((p+m)/(h*h)-v2);assert max(e0,e1)<mp.mpf('1e-27');mx0=max(mx0,e0);mx1=max(mx1,e1);native_steps+=1;per+=1
 native_results.append((n,mp.nstr(gap,7),mp.nstr(mp.norm(U-M),8),per))
# Full SDE local experiment. At each date physical matrices share G, all spectral entries share K. Same GUE diagonals drive the Euler-Dyson comparator. This is a fixed finite convergence control, not a proof.
def GU(n):
 a=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/np.sqrt(2*n);return (a+a.conj().T)/np.sqrt(2)
def cot(t):
 d=(t[:,None]-t[None,:])/2;np.fill_diagonal(d,np.pi/2);v=1/np.tan(d);np.fill_diagonal(v,0);return v
def match(z,old):
 d=np.angle(z[None,:]/np.exp(1j*old[:,None]));idx=linear_sum_assignment(abs(d))[1];return old+d[np.arange(len(z)),idx]
rms=[];paths=0;pulse=0
for ss in (3,12,48):
 val=[];T=.11;h=np.sqrt(T/ss)
 for coR in (ms[0],ms[2],ms[3],ms[4]):
  co=np.array(list(map(float,coR)));n=3;b=2*sum(co**2);sig=sum(co);L=301+ss
  for rep in range(20):
   t=np.array([.22,1.75,4.52]);f=t.copy()
   for it in range(ss):
    G=GU(n);K=[0,*rng.integers(1,L+1,len(co)-1)];ang=t[:,None]-t[None,:];A=G*sum(a*np.exp(1j*l*ang) for a,l in zip(co,K));assert np.linalg.norm(A-A.conj().T)<1e-12
    t=match(np.linalg.eigvals(expm(1j*h*A)@np.diag(np.exp(1j*t))),t);f=f+h*sig*np.diag(G).real+(h*h*b/(4*n))*cot(f).sum(axis=1);pulse+=1
   val.append(np.mean((t-f)**2));paths+=1
 rms.append(float(np.sqrt(np.mean(val))))
assert rms[-1]<.55*rms[0]
# Direct max-principle target, using no eigenvalue regularity beyond strict order. Ito triple identity checked against all cot terms, and full endpoint polynomial checked with exact polynomial powers at generic simple spectra.
mpanel=0;vpanel=0;epanel=0;maxid=0.
for n in (2,3,4,7,13,35):
 for j in range(18):
  t=(np.arange(n)+rng.uniform(.01,.95,n))*2*pi/n;u=(np.arange(n)+rng.uniform(.01,.95,n))*2*pi/n;d=t-u;C=cot(t);H=cot(u);rates=(C-H).sum(axis=1)/(4*n)
  assert rates[d.argmax()]<=-(max(d)-np.mean(d))/8+1e-12 and rates[d.argmin()]>=-(min(d)-np.mean(d))/8-1e-12;mpanel+=2
  cs=C.sum(axis=1);lhs=np.sum(1+C*C)-n;rhs=cs@cs+n*(n*n-1)/3;err=abs(lhs-rhs)/(1+abs(lhs));maxid=max(err,maxid);assert err<2e-12;vpanel+=1
  if n>7:continue
  zz=np.exp(1j*t);pp=np.poly(zz);p1=np.polyder(pp);p2=np.polyder(p1);vel=1j*zz*cs/n;back=-(zz**2*np.polyval(p2,zz)/np.polyval(p1,zz)-(n-1)*zz)/n;assert max(abs(back-vel))<2e-12;epanel+=n
print(json.dumps(dict(genuine_global_lag_masks=filt,enumerated_shared_lag_arrays=counts,wrong_sharing_across_taps_energy=str(wrong),physical_high_precision_eigenangle_derivative_tests=native_steps,actual_N_min_gap_nonzero_literal_kick_and_checks=native_results,max_native_first_derivative_error=mp.nstr(mx0,6),max_native_second_derivative_error=mp.nstr(mx1,6),actual_matrix_Dyson_coupled_paths=paths,actual_time_tap_matrix_updates=pulse,finite_coupled_RMS_by_refinement=rms,projective_max_principle_extremes=mpanel,log_Vandermonde_Ito_controls=vpanel,relative_max_triple_identity_error=maxid,zero_temperature_mean_polynomial_controls=epanel,seed=2027010246),sort_keys=True,indent=2))
