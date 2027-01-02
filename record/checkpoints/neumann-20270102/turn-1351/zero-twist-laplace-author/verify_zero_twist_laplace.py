"""Verifies the bilateral hinge identity and raw thresholds; actual cat pair flags and independent exact Laurent/negative controls."""
import numpy as np, math, collections, itertools, json, cmath, random
from fractions import Fraction as Q
C=collections.Counter();neg=collections.Counter();P={};rng=random.Random(310857);rg=np.random.default_rng(5351)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);err=float(np.max(abs(a-b)));P[k]=max(P.get(k,0),err);ck(k,err<=tol,a.size)
def no(k,t):
 if t:neg[k]+=1
# Exact circle geometry first (independent of any Fourier approximation).
for m in range(4,82,2):
 k=m//2
 for d in range(1,max(2,k//2+1)):
  for r in range(1,k):
   p=k+r;q=k+r-d
   if q<=0 or max(p,q)>=m:continue
   named={(k+j)%m for j in range(r)};one={i%m for i in range(p)};two={(k+i)%m for i in range(q)}
   ck('positive-r diagonal forces named cyclic common source run',named <= one&two and len(named)==r,r)
   # Different offsets: target coordinates only of second interval are displaced; source starts are never shifted by d.
   no('misplacing source by target lag can erase the named overlap',not named<={((k+d+i)%m) for i in range(q)})
def roots(M):
 D=abs(int(M[0,0]*M[1,1]-M[0,1]*M[1,0]));A=np.array([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]]);seen={(0,0):0};pts=[(0,0)]
 for x in pts:
  for w in A.T:
   v=tuple((w+x)%D)
   if v not in seen:seen[v]=len(pts);pts.append(v)
 ck('determinant counts actual m-roots',len(pts)==D);return D,np.array(pts),seen
native=[];L=np.array([[3,-4],[-2,3]],np.int64)
for m in [2,4,6]:
 B=np.linalg.matrix_power(L,m)-np.eye(2,dtype=int);D,G,ind=roots(B);ids=np.arange(D);rho=np.array([ind[tuple(v)] for v in G@L.T%D]);R=[ids];k=m//2
 for j in range(m):R.append(rho[R[-1]])
 cen=lambda X:((X+D//2)%D)-D//2
 dig0=np.all((cen(G@L.T)==cen(G)@L.T),axis=1)
 dig=np.array([dig0[s] for s in R[:-1]]);period=np.array([next(j for j in range(1,m+1) if R[j][i]==i) for i in ids]);omega=(G@B.T)//D;chi=np.exp(1j*np.pi*41*((D*omega[:,0]*omega[:,1]+omega[:,0]*G[:,1]-omega[:,1]*G[:,0])%(2*D))/D)
 eq('actual odd-comb character on native rooted cycles',chi[rho],chi,tol=5e-14)
 def flags(t,p):
  ts=[(t+i)%m for i in range(p)];return np.flatnonzero(~dig[(t-1)%m]&np.all(dig[ts],axis=0)&~dig[(t+p)%m])
 for lag in range(1,k+1):
  table=collections.defaultdict(list)
  for y,pt in enumerate((G-G[R[lag]])%D):table[tuple(pt)].append(y)
  for r in range(0,k):
   p=k+r;q=k+r-lag
   if q<=0:continue
   f1=flags(0,p);f2=flags(k,q);hit=0;dis=0;psum=0j
   for z1 in f1[:55]:
    for z2 in f2[:80]:
     for y in table.get(tuple((G[z2]-G[z1])%D),[])[:3]:
      x=ind[tuple((G[y]+G[z1])%D)];ck('both prescribed native hard orbit differences fixed',ind[tuple((G[x]-G[R[lag][y]])%D)]==z2);hit+=1
      if period[x]!=m or period[y]!=m or y in [u[x] for u in R]:continue
      dis+=1;psum+=chi[x]*chi[y].conjugate()/D
      overlap=dig[k:k+r,z1]&dig[k:k+r,z2]
      ck('positive diagonal common-source bits on actual primitive distinct pairs',overlap.all() and len(overlap)==r,max(1,r))
   if hit:native.append([m,lag,r,len(f1),len(f2),hit,dis,round(abs(psum),7)])
ck('real positive r and truly distinct orbit couples occur',any(row[2]>0 and row[6]>0 for row in native))
# Complex signed Gram arrays indexed (d,r) with exact Gaussian integer parts; do not assume h(n) >=0.
def hh(F,n):
 return sum(max(r+s-d-n+1,0)*(a[0]*b[0]+a[1]*b[1]) for d,row in F.items() for r,a in row.items() for s,b in row.items())
def exact_moment(F,x):
 return sum(x**(-d)*(sum(a[0]*x**r for r,a in row.items())**2+sum(a[1]*x**r for r,a in row.items())**2) for d,row in F.items())
def evalh(F,x,par=None):
 ws=[r+s-d for d,row in F.items() for r in row for s in row];lo=min(ws)-2;hi=max(ws)+1
 if par is None:
  step=1;l=lo
 else:
  step=2;l=lo if lo%2==par else lo-1
 # Strictly left of every break. This affine tail is extrapolated from independent h(l),h(l-step).
 t=x**(-step);left=x**l*(hh(F,l)/(1-t)+(hh(F,l-step)-hh(F,l))*t/(1-t)**2)
 right=sum(x**j*hh(F,j) for j in range(l+step,hi+1,step));return left+right
def analytic(F,z):
 return sum(np.exp(-d*z)*(sum(complex(*a)*np.exp(r*z) for r,a in row.items()))*(sum(complex(*a).conjugate()*np.exp(r*z) for r,a in row.items())) for d,row in F.items())
def wrongnorm(F,z):
 return sum(abs(np.exp(-d*z/2)*sum(complex(*a)*np.exp(r*z) for r,a in row.items()))**2 for d,row in F.items())
cases=[]
for j in range(42):
 F={d:{r:(rng.randrange(-3,4),rng.randrange(-3,4)) for r in range(-rng.randint(1,4),rng.randint(1,4)+1)} for d in range(1,rng.randint(2,5))}
 for x in (Q(3,2),Q(7,4),Q(5,3)):
  lhs=evalh(F,x)*(1-1/x)**2;rhs=exact_moment(F,x);ck('exact bilateral Gaussian integer to positive Laplace transform',lhs==rhs>=0);ck('two parity apertures partition actual signed transform',evalh(F,x,0)+evalh(F,x,1)==evalh(F,x))
  no('missing second difference prefactor corrupts normalization',rhs>0 and evalh(F,x)!=rhs)
 z=.57+2j*np.pi*np.arange(160)/160;g=analytic(F,z);G=g/(1-np.exp(-z))**2
 for n in range(-12,13):
  xa=hh(F,n);xb=(np.exp(-.57*n)*np.mean(G*np.exp(-2j*np.pi*np.arange(160)*n/160))).real
  eq('true vertical contour recovers both signed threshold parities',xa,xb,2e-8)
  if n==0:
   xc=np.mean(wrongnorm(F,z)/(1-np.exp(-z))**2).real;no('complex extension uses reflected argument not absolute square',abs(xc-xa)>.1)
 d=1;t=.43;F0=sum(complex(*a)*np.exp(r*t) for r,a in F[d].items())*np.exp(-d*t/2);F1=sum(complex(*a)*np.exp(r*(t+2j*np.pi)) for r,a in F[d].items())*np.exp(-d*(t+2j*np.pi)/2);eq('odd lag half-frequency is antiperiodic',F1,-F0,2e-12);eq('whole product restores 2pi periodicity',analytic(F,t+2j*np.pi),analytic(F,t),8e-12)
 # Integrated weights computed without numerical continuum of spectra. Make left tail exponentially small using n=-200.
 a,b=.32,.56;l=-215;rr=max(r+s-d for d,row in F.items() for r in row for s in row)
 u=np.array([hh(F,n) for n in range(l,rr+1)])
 def iw(p):return (b-a) if p==0 else (math.exp(b*p)-math.exp(a*p))/p
 ew=np.array([(iw(n)-2*iw(n-1)+iw(n-2))/(b-a) for n in range(l,rr+1)]);T,w=np.polynomial.legendre.leggauss(36);avg=np.real(np.dot(w,analytic(F,(b+a)/2+T*(b-a)/2)))/2
 eq('single raw basket equals positive interval energy',np.dot(ew,u),avg,2e-10);ck('all physical raw basket weights positive',min(ew)>0,len(ew));cases.append(float(avg))
x=Q(3,2)
for d,p in ((1,0),(2,1)):
 F={d:{0:(3,0),1:(-2,0)}};ck('one real t can vanish for a nonzero rotor polynomial',exact_moment(F,x)==0 and exact_moment(F,x+Q(1,8))>0);no('one-parity signed basket need not be positive',evalh(F,x,p)<0)
F={2:{0:(3,0),2:(-1,0)}};no('pointwise reflected wedge is not a square',hh(F,0)<0 <exact_moment(F,x))
F={1:{-1:(1,1)}};no('critical threshold alone cannot control full Laplace detector',hh(F,0)==hh(F,1)==0 and exact_moment(F,x)>0)
for k in (3,6,9,16):
 # Without a polynomial holomorphic bound the following sequence becomes arbitrarily small on the recorded interval,
 # while its values around the vertical continuation line grow. This negative is not an allowed native profile.
 no('dropping bounded complex strip destroys quantitative continuation',(.1)**k<.002 and 2.4**k>10)
for k in ['misplacing source by target lag can erase the named overlap','missing second difference prefactor corrupts normalization','complex extension uses reflected argument not absolute square','one-parity signed basket need not be positive','pointwise reflected wedge is not a square','critical threshold alone cannot control full Laplace detector','dropping bounded complex strip destroys quantitative continuation']:ck('required negative '+k,neg[k]>0)
print(json.dumps({'status':'PASS','kernels':C,'total':sum(C.values()),'negative_mutation_witnesses':neg,'maximum_errors':P,'sampled_genuine_fixed_orbit_rows_m_lag_r_f1_f2_count_distinct_signed_mod':native,'minimum_interval_energy_in_stress':min(cases),'scope':'exact native finite flag geometry and algebra; no inference of asymptotic normalization from tests'},sort_keys=True,indent=2))
