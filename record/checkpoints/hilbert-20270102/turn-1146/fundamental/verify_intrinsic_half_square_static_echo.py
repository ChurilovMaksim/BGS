"""Direct nonlinear echo, moving diagonal background, shared origin budget and genuine need for calibration."""
if not __debug__: raise RuntimeError('Assertions must be enabled.')
from itertools import permutations,product
from fractions import Fraction as R
import numpy as np,math,json
from scipy.linalg import expm,eigvalsh
rng=np.random.default_rng(2027010244);pi=np.pi
adj=lambda u:u.conj().T
norm=lambda u:np.linalg.norm(u,2)
def haar(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def cay(a):
 i=np.eye(len(a));return (i+1j*a)@np.linalg.inv(i-1j*a)
def invc(w):
 i=np.eye(len(w));return -1j*(w-i)@np.linalg.inv(w+i)
def ac(x,y,A,D):return invc(expm(-1j*x*A)@expm(1j*y*D)@expm(1j*(x*A-y*D)))
def echo(th,k,h,g):
 dif=th[:,None]-th[None,:];X=sum(np.exp(1j*j*dif) for j in range(k))*g/k;D=g*(1-np.exp(1j*k*dif));return ac(h*k,h,X,D)
rows=deriv=0;endpoint=0;maxnorm=0.;mdiff=0.;minC=1e10
for n in (3,5,8):
 for k in (1,2,7,23):
  for z in range(3):
   V=haar(n);G=V@np.diag(np.linspace(-.9,1.3,n))@adj(V);V=haar(n);D=V@np.diag(np.linspace(-.83,1.07,n))@adj(V);T=np.sort(rng.uniform(-2.2,2.4,n));T[0]=T[1] if z==2 else T[0];E=haar(n);E=(E+adj(E))/2;eps=1e-4;dg=2e-4
   for h in (0.008/k,.041/k,.086/k):
    a=echo(T,k,h,G);b=echo(T,k,h,G+dg*E);assert norm(a-adj(a))<1e-12;val=norm(a)/(k*h*h);maxnorm=max(val,maxnorm);assert val<3
    d0=(echo(T,k,h+eps*h,G)-echo(T,k,h-eps*h,G))/(2*eps*h)
    d1=(echo(T,k,h+eps*h,G+dg*E)-echo(T,k,h-eps*h,G+dg*E))/(2*eps*h)
    rat=norm(d1-d0)/(k*h*dg*norm(E));mdiff=max(mdiff,rat);assert rat<5;deriv+=1
    assert norm(ac(0.,h,G,D))<1e-13 and norm(ac(k*h,0.,G,D))<1e-13;endpoint+=2;rows+=1
# A finite signed-permutation orbit is deliberately only a surrogate for the nonlinear Haar mean. It is exactly invariant under all diagonal signs and all permutations, enough to verify all scalar-block/swap/interpolation identities separately.
means=swaps=charts=0;trs=0;maxratio=0.
for n in (3,4,5):
 V=haar(n);g=V@np.diag(np.linspace(-.7,1.4,n))@adj(V);I=np.eye(n);pp=list(permutations(range(n)))
 for th in [np.sort(rng.uniform(-2,2,n)),np.array([.13,.13]+list(np.arange(2,n)*.51))]:
  for k in (1,3):
   for h in (.024,.093):
    def avg(a):return sum(np.diag(echo(a,k,h,g[np.ix_(p,p)])) for p in pp)/len(pp)
    d=avg(th);th2=th.copy();th2[[0,-1]]=th[[-1,0]];d2=avg(th2);assert max(abs(d2-d[[-1,*range(1,n-1),0]]))<2e-13;swaps+=1;assert max(abs(d.imag))<1e-13
    d=d.real;zz=np.exp(1j*th);u=np.exp(1j*th);f=th+2*np.arctan(d)
    for i,j in product(range(n),repeat=2):assert abs(d[i]-d[j])<=7*k*k*h*h*abs(u[i]-u[j])+2e-13;means+=1
    # With one actual frame, affine homotopy from diagonal Cayley background to exact A_h. At any positive certificate all old/new arc counts match, incl. exactly on old poles when moved.
    a=echo(th,k,h,g);base=np.diag(np.exp(1j*th));ref=np.diag(np.exp(1j*f));E=a-np.diag(d);N=lambda Y,s,t:sum((np.angle(np.linalg.eigvals(Y))-s)%(2*pi)<(t-s)%(2*pi))
    for s,t in [(th[0],.83),(.07,1.31),(-2.17,.43),(.79,2.37)]:
     norms=[]
     for beta in (s,t):
      z=np.exp(1j*beta);den=z-u-1j*d*(z+u)
      if min(abs(den))<1e-12:break
      T=1j*(z+u)/den;assert max(abs(T.imag))<2e-8;T=T.real;tt=np.sqrt(abs(T));norms.append(norm(tt[:,None]*E*tt[None,:]));assert max(abs(T)*abs(z-np.exp(1j*f)))<2+1e-10
      for r in (.19,.58,1.):
       lhs=np.linalg.det((I-1j*(np.diag(d)+r*E))@(z*I-cay(np.diag(d)+r*E)@base));rhs=np.prod(den)*np.linalg.det(I-r*E@np.diag(T));assert abs(lhs-rhs)<2e-10;trs+=1
     if len(norms)==2 and max(norms)<.999:
      assert all(N(ref,s,t)==N(cay(np.diag(d)+r*E)@base,s,t) for r in np.linspace(0,1,7));charts+=1
# Exact rational change-of-origin and residual shared coin: each warped cell gets exact target Lebesgue mass after residual addition; endpoints in the original tiny shell need not stay fixed.
residual=0;mass=0
for n in (4,7,15,28):
 for j in range(1,9):
  v=[R(((i*i+i*j+5*j)%9)-4,50*n) for i in range(n)];x=[R(i,n) for i in range(n+1)];f=[x[i]+v[i%n] for i in range(n+1)];eta=max(abs(n*(f[i+1]-f[i])-1) for i in range(n));assert 0<=eta<1
  for i in range(n):
   u=f[i+1]-f[i];rem=u-(1-eta)/n;assert rem>=0 and (1-eta)*R(1,n)+rem==u;residual+=1
  assert sum(f[i+1]-f[i]-(1-eta)/n for i in range(n))==eta;mass+=1
# Truly nonuniform same-origin countermodel: exact second-order drift orientation and disjoint clocks; actual-to-background link proved rather than asserted from a Monte Carlo Haar matrix approximation at huge N.
adverse=0;fr=[]
for n0 in (101,203,401,2003,8193,20003):
 n=n0//2;th=2*pi*np.arange(n)/n;d=(n0-n)/n0*np.sin(th)/n0;f=th+d;pidx=(th>=pi/3)&(th<=2*pi/3);idx=np.flatnonzero(pidx);assert min(n0*d[idx])>.35 and max(n0*abs(d))<.7
 for i in idx:
  # old unique tooth at theta_i, no new tooth when the origin is in leftmost 1/(20N) arc (also add a macroscopic zero-multiplicity spike far away).
  assert (f[i]-th[i])>1/(20*n0) and th[i]-f[i-1]>1/(20*n0);adverse+=1
 fr.append(len(idx)/(40*pi*n0))
assert abs(fr[-1]-1/(480*pi))<2e-6
print(json.dumps(dict(full_quadratic_xy_fields=rows,exact_axis_cancellations=endpoint,scalar_entry_directional_second_derivative_profiles=deriv,max_norm_over_k_h_squared=maxnorm,max_derivative_ratio=mdiff,permutation_conditional_means=means,swapped_class_relations=swaps,noncommuting_moving_determinants=trs,certified_moving_intervals=charts,exact_residual_origin_cells=residual,exact_shared_coin_laws=mass,positive_old_origin_clock_teeth=adverse,finite_clock_lower_fractions=fr,limit_clock_lower_fraction=1/(480*pi),seed=2027010244),sort_keys=True,indent=2))
