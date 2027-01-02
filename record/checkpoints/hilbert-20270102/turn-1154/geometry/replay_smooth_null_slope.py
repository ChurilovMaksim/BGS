"""Finite slope and parity/alias tests. No inverse-power numerical output is labeled as an asymptotic proof."""
from fractions import Fraction as F
import math,json,random
import mpmath as mp
r=random.Random(82731);slope=guard=0;worst=F(10);pars=0
for N in (41,41**2,41**3,1201):
 for m in r.sample(range((5*N+3)//4,(7*N)//4-1),min(111,(7*N)//4-(5*N+3)//4-1)):
  x=F(m,N);y=F(m+2,N);h=lambda A,B:(F(A)/x**2-F(B)/y**2)/2
  assert h(m,m+2)==1/(x*y)
  assert h(N,N)==(x+y)/(x*x*y*y)
  gap=(x+y-x*y)/(x*x*y*y);assert gap==h(N,N)-h(m,m+2)>0
  b0,b1=[F(r.randrange(-10000,10001),r.randrange(1,111)) for _ in range(2)];b=(b0,b1)[m%2]
  assert h(b*m*m,b*(m+2)**2)==0
  p,p2=r.randrange(1,N*N+1),r.randrange(1,N*N+1)
  diff=h(p-N,p2-N);rem=h(p-m-b*m*m,p2-(m+2)-b*(m+2)**2)
  assert diff==rem-gap and abs(diff)+abs(rem)>=gap
  worst=min(worst,gap);slope+=1;guard+=1
mp.mp.dps=100
sq=mp.sqrt(2*mp.pi);g=lambda x:mp.exp(-x*x/2)/sq
def gauss(n,t,d,a):
 x=(t-a)/d
 return -x*g(x)/(d*d)
aliases=local=0;err=mp.mpf(0);adverse=[]
for N in (101,233,557):
 for width in (mp.mpf('.55'),mp.mpf('1.1'),mp.mpf('2.05'),mp.mpf('3.25')):
  d=width/N;a=(mp.mpf((3*N)//2)+mp.mpf('.5'))/N
  for eps in (0,1):
   S=sum(gauss(N,mp.mpf(m)/N,d,a) for m in range(2*int(N*a)//2-300,2*int(N*a)//2+302) if m%2==eps)
   # Fourier phase for f'(t-a), summing both positive and negative k; fixed harmonic.
   P=mp.fsum(((-1)**(eps*k))*2*(mp.pi*k*N)*mp.sin(mp.pi*k*N*a)*mp.exp(-(mp.pi*k*width)**2/2)*N/2 for k in range(1,52))
   E=abs(P-S)/max(1,abs(P));err=max(E,err);assert E<mp.mpf('1e-82');aliases+=1
   lead=((-1)**eps)*mp.pi*N*N*mp.sin(mp.pi*N*a)*mp.exp(-(mp.pi*width)**2/2)
   if width>=2 and eps==0:
    assert abs(P/lead-1)<mp.mpf('1e-66');adverse.append(float(P/lead))
 endpoints=((5*N+3)//4,(7*N)//4);u=mp.mpf('1.49');d=mp.sqrt(mp.log(N))/N
 M0=M1=mp.mpf(0)
 for k in range(endpoints[0],endpoints[1]+1):
  t=mp.mpf(k)/N;v=gauss(N,t,d,u)/N;M0+=v;M1+=(t-u)*v
 assert abs(M0)<mp.mpf('1e-18') and abs(M1+1)<mp.mpf('1e-16');local+=1
# A smooth compact bump: continuum quadratic moment zero and residual sign definitely positive.
u=mp.mpf('1.5');d=mp.mpf('.12');z=lambda t:mp.exp(-1/(1-((t-u)/d)**2)) if abs(t-u)<d else 0
zp=lambda t:mp.diff(z,t);w=lambda t:zp(t)/t**2
W=mp.quad(lambda t:(1-t)*w(t),[u-d,u,u+d]);c=mp.quad(lambda t:(2-t)*z(t)/t**3,[u-d,u,u+d]);q=mp.quad(lambda t:t*t*w(t),[u-d,u,u+d])
assert abs(W-c)<mp.mpf('1e-77') and c>0 and abs(q)<mp.mpf('1e-76')
print(json.dumps(dict(exact_native_band_pair_slopes=slope,unconditional_adverse_dichotomy=guard,min_gap=float(worst),
 independent_high_precision_gaussian_aliases=aliases,max_relative_alias_error=mp.nstr(err,6),single_parity_leading_term_tests=len(adverse),
 localized_gaussian_diagonal_and_plateau_moments=local,smooth_compact_continuum_gap=mp.nstr(float(c),12),
 exact_quadratic_weight_moment_residual=mp.nstr(q,5)),sort_keys=True,indent=2))
