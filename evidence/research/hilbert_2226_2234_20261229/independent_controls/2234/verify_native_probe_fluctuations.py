"""Independent fourth-moment Dirichlet tensor coefficients, Hermite hybrid characteristic/tail checks,
and a separate Fourier-bandlimited deterministic tooth (sinc^12, not the author's bump)."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as F
import itertools,math,random,collections,json,numpy as np
rng=random.Random(2229); c=collections.Counter()
# Haar-simplex fourth moments on ordered labels, including coincidences, for half-open phase spectra.
for n in range(2,9):
 for trial in range(8):
  phases=[rng.randrange(4) for _ in range(n)]
  w=[rng.randrange(5) for _ in range(9)]; T=sum(w)
  C=[[sum(t*int((1j**((a-b)*k)).real) for k,t in enumerate(w)) for b in phases] for a in phases]
  row=[sum(rr) for rr in C];A=sum(row);mu=F(A+n*T,n*(n+1));d=T-mu
  ell=[2*(v-F(A,n)) for v in row];J=[[C[i][j]-mu if i!=j else F() for j in range(n)] for i in range(n)]
  s=sum(a*a for a in ell)+4*n*d*d+2*sum(e*e for r in J for e in r)
  count=0
  for i,j,k,h in itertools.product(range(n),repeat=4):
   moment=math.prod(math.factorial(m) for m in collections.Counter((i,j,k,h)).values())
   count+=C[i][j]*C[k][h]*moment
  norm=math.prod(range(n,n+4))
  assert F(count,norm)-mu*mu==F(s,norm); c['exact_distinct_and_coincident_Dirichlet_variances']+=1
# Exact scalar cumulants from raw Gaussian and exponential moments, including signed c and lambda.
def prodpoly(x,y):
 out=[0]*(len(x)+len(y)-1)
 for i,a in enumerate(x):
  for j,b in enumerate(y):out[i+j]+=a*b
 return out
def cent4(poly,mom):
 sq=prodpoly(poly,poly);p4=prodpoly(sq,sq);return sum(a*mom(i) for i,a in enumerate(p4))-3*sum(a*mom(i) for i,a in enumerate(sq))**2
def gm(k):return 0 if k%2 else math.factorial(k)//(2**(k//2)*math.factorial(k//2))
for l,a in itertools.product(range(-7,8),repeat=2):
 assert cent4([-l,a,l],gm)==48*(l**4+l*l*a*a)
 assert cent4([-a,a],math.factorial)==6*a**4;c['exact_nonnegative_mixed_cumulant_identities']+=1
# Independent bandlimited smooth-enough passive model: Fourier support [-6/14,6/14].
# Its tails decay |ω|^-12, enough for the asserted construction with truncation L=M^(1/8).
from scipy.integrate import cumulative_trapezoid
for n in (257,513,1025,2049,4097,8193,16385):
 M=math.isqrt(n);K=n-M;L=M**(1/8);xx=np.linspace(-L,L,12001);ff=np.sinc(xx/14)**12;cdf=cumulative_trapezoid(ff,xx,initial=0);cdf/=cdf[-1];xs=np.interp((np.arange(M)+.5)/M,cdf,xx)
 ks=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1); v=16*np.maximum(0,1-4*np.abs(ks/n-1.5))**2;T=sum(v)
 assert all((u%K)!=0 for u in ks)
 # Exact lower for central interval Rayleigh from explicit signed cosines (tooth-only).
 center=xs[np.abs(xs)<.09];phase=np.exp(2j*np.pi*np.outer(ks/n,center)); total=np.sum(v*np.abs(phase.sum(axis=1))**2)/len(center)
 assert total>.5*T*len(center)-1e-8
 for t in (1.25,1.4,1.6,1.75):
  cell=np.exp(2j*np.pi*t*xs)
  ref=np.trapezoid(np.exp(2j*np.pi*t*xx)*ff,xx)/np.trapezoid(ff,xx)
  assert abs(cell.sum()-M*ref)<4*math.pi*t*L+1e-5;c['independent_bandlimited_tooth_quadratures']+=1
 c['actual_clock_bulk_zero_checks']+=len(ks);c['passive_tooth_Rayleigh_lower_tests']+=1
print(json.dumps(dict(status='PASS',**c),sort_keys=True))
