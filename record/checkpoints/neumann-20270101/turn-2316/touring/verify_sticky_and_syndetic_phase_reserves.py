"""Finite author checks, not a proof of W6 cancellation or the asymptotic reservoir.
Includes exact actual toral structural counts and high-precision native pinned derivative
and perturbative nonfixed hyperbolic periodic-orbit controls. All predicates survive python -OO.
The tiny-kick periodic closure is a first-order numerical cross-check, not an exact new orbit.
"""
import math, sys, json, argparse, itertools
from collections import Counter
from fractions import Fraction as F
import mpmath as mp
ap=argparse.ArgumentParser();ap.add_argument('--mutate',choices=('seam','syndetic','signed','prefix','root','gauge','turn','repeat','occupation','partial'));opt=ap.parse_args(); M=opt.mutate
C=Counter()
def ck(k,b):
 if not b: raise ArithmeticError(k)
 C[k]+=1
# Exact counts for literal topology; hyperbolic matrix structure, no kick=zero replacement for weights.
a,b,c,d=1,0,0,1;raw={};prim={};la=3+2*math.sqrt(2)
for k in range(1,151):
 a,b,c,d=3*a+2*b,4*a+3*b,3*c+2*d,4*c+3*d
 raw[k]=abs((a-1)*(d-1)-b*c)+(1 if M=='root' and k==5 else 0)
 imp=sum(prim[e] for e in range(1,k) if k%e==0)
 prim[k]=raw[k]-imp
 ck('actual cat-conjugate integer full trace-root count',raw[k]==a+d-2 and a*d-b*c==1)
 ck('exact least-period geometric count and proper envelope',prim[k]%k==0 and 0<=imp<=k*(a+d+2)**.5*1.1)
 if k>=12: ck('proper-repeat pressure gap finite samples',imp<raw[k]**.66)
# Actual native physical symbol and fixed-kick derivatives. Formula FM001 §§1-2.
mp.mp.dps=176;pi=mp.pi; tau=mp.mpf('1e-80');kap=tau/(2*pi); S=mp.matrix([[3,4],[2,3]]);O=mp.eye(2);J0=mp.matrix([[0,1],[-1,0]])
def rr(q): return (1-mp.cos(14*pi*q))*(1+mp.cos(2*pi*q))
def g(q,p): return mp.cos(14*pi*q)+rr(q)/10+rr(q)*mp.sin(2*pi*q)/100+rr(q+(0 if M=='gauge' else mp.mpf('.5')))*((-3*mp.cos(2*pi*p)+4*mp.sin(2*pi*p))/5)/100-mp.mpf('.1')
def grad(X):
 q,p=X;return mp.matrix([mp.diff(lambda z:g(z,p),q),mp.diff(lambda z:g(q,z),p)])
def hess(X):
 q,p=X;qp=mp.diff(g,(q,p),(1,1));return mp.matrix([[mp.diff(lambda z:g(z,p),q,2),qp],[qp,mp.diff(lambda z:g(q,z),p,2)]])
adjs=[]
for iq,ip in itertools.product(range(2),repeat=2):
 x=mp.matrix([mp.mpf(iq)/2,mp.mpf(ip)/2]); A=hess(x); D=S*mp.expm(kap*J0*A); v=D[0,0]+D[1,1];eig=(v+mp.sqrt(v*v-4))/2;bare=3+2*mp.sqrt(2);adjs.append((eig-bare)/kap)
 ck('true four pinned zero-gradient fixed points at tau=1e-80',mp.norm(grad(x))<mp.mpf('1e-145') and all(abs(z-mp.nint(z))<mp.mpf('1e-170') for z in S*x-x))
 ck('physical fixed derivative det and cone expansion',abs(mp.det(D)-1)<mp.mpf('1e-166') and eig>5 and abs(mp.log(eig/bare))<mp.mpf('1e-70'))
 ck('pinned first variation nonzero at precision 176',mp.mpf(10)<abs((eig-bare)/kap)<mp.mpf(10000))
ck('fixed-point first variations change with the base point',max(adjs)-min(adjs)>10)
# Direct ordinary-vs-raw symbol Fourier sign (not just a nonzero delta).
q=mp.mpf(1)/14;p=mp.mpf(1)/8
corr=mp.cos(14*pi*q)+rr(q)/10+rr(q)*mp.sin(2*pi*q)/100+rr(q+mp.mpf('.5'))*(-3*mp.cos(2*pi*p)+4*mp.sin(2*pi*p))/500-mp.mpf('.1')
ck('fixed gauge exact corrected mixed mode at nonfixed rational point',abs(g(q,p)-corr)<mp.mpf('1e-160') and abs(rr(q)-rr(q+mp.mpf('.5')))>1)
for k in (2,3,4,6,7):
 x=(S**k-O)**-1*mp.matrix([0,1] if k==2 else [1,0]); xs=[x]
 for t in range(k): xs.append(S*xs[-1]);xs[-1]=mp.matrix([v-mp.floor(v) for v in xs[-1]])
 rhs=mp.matrix(2,1)
 for t in range(k):rhs+=(S**(k-t))*J0*grad(xs[t]);
 dx=-(S**k-O)**-1*rhs; ds=[dx]
 for t in range(k): ds.append(S*(ds[-1]+J0*grad(xs[t])))
 ck('actual nonfixed linearized periodic-closure equation',mp.norm(ds[-1]-ds[0])<mp.mpf('1e-156'))
 # One full perturbative native period using Hamiltonian Taylor through second order.
 y=xs[0]+kap*dx; y0=y.copy()
 for t in range(k):
  X=J0*grad(y); y=S*(y+kap*X+kap**2*(J0*hess(y))*X/2); y=mp.matrix([v-mp.floor(v) for v in y])
 gap=max(abs(v-mp.nint(v)) for v in y-y0)
 ck('true-symbol positive-kick orbit-closure perturbative controls',mp.mpf('1e-169')<gap<mp.mpf('1e-145') and mp.norm(dx)>mp.mpf('.00001'))
# Every seam position for many durations; compare both offsets in same reference arc, not cross-arc.
for j in range(1,22):
 for s in sorted({1,max(1,j//3),j}):
  Ds=30*j+1
  for seam in range(-2*j,14*j+1):
   R=3*j if M=='seam' else 12*j
   # Representatives for a start of a J-comparison: all positions of both segments must be far from cuts.
   spans=any(all(j<=((t+a-seam)%Ds)<=Ds-j for a in range(j+s)) for t in range(max(0,R-j+1)))
   ck('geometric seam split true alignment range all starts',spans)
# Build a toy legal core+tours+exact tail system; inspect full cyclic phase schedule and apertures.
for s in (2,3,5,7):
 a=10*s;u=1;b=8*a;j=7*s;L=math.ceil((14*j+4*u+4*s)/s)*s
 for tail in (0,1,b//3,b-1):
  for n in (1,2,5):
   seq=[]
   def tour(k):return [t%s if u+1<=t<k-u-1 else -1 for t in range(k)]
   seq.extend(tour(L));
   for h in range(n):seq.extend(([-1]*a if M=='syndetic' else tour(a))+[-1]*(b-a+(tail if h==n-1 else 0)))
   D=L+n*b+tail; ck('exact cyclic schedule dimension and boundary remainder',D==len(seq) and n>=1)
   # The maximal gap is computed including the circular boundary. Its upper bound is stricter than H_N.
   for y in range(s):
    inds=[i for i,v in enumerate(seq) if v==y]; gaps=[(t-r)%D for t,r in zip(inds[1:]+inds[:1],inds)]
    ck('syndetic all-date cyclic visiting including last partial block',max(gaps)<=2*b+a)
   freq=sum(1 for v in seq[L:] if v>=0)/D
   ck('positive-occupation scale lower with finite endpoint loss',freq>=(.7*n*a/(D if M!='occupation' else D/5)))
   ck('nonzero-offset repeated track, not fixed point run',all(seq[i]==seq[i+s] for i in range(u+1,u+1+12*j)) and s>=2 and max(sum(1 for _ in g0) for key,g0 in itertools.groupby(seq) if key>=0)==1)
   K=set(range(0,s-1)); hlength=2*b+a+1; # possible symbols: -1 is unconstrained, do not treat it as certified failure.
   bad=[int(v==s-1) for v in seq];double=bad+bad;pref=[0]
   for x in double:pref.append(pref[-1]+x)
   if hlength<=D:
    ck('fixed-aperture monochromatic run impossible across wrap',min(pref[t+hlength]-pref[t] for t in range(D))>0)
# Exact exponential symbolic schedule multiplicity on the full two-edge one-vertex shift.
for d in range(15,77):
 for a in (1,2,3):
  H=8*a; n=(d-4)//H;t=(d-4)%H
  if n==0:continue
  # Two possible free labels per edge, fixed tour of each block, one common core length four.
  exponential=1
  for k in range(n):exponential*=2**(H-a+(t if k==n-1 else 0))
  power=d-4-n*a-(1 if M=='turn' and t else 0)
  ck('exact forced/free loop count with nonmultiple period',exponential==2**power)
# Independent site selection with positive nonconstant marks: exact enumerated deviations in Q(i).
for weights in ((1,1,1,1),(2,3,4,5),(2,4,6,8,2,3),(1,3,5,3,5)):
 for mode in range(4):
  vals=[((1,0),(0,1),(-1,0),(0,-1))[(i+mode)%4] for i in range(len(weights))]; probs=[F((2*i+1)%7+1,9) for i in range(len(weights))]
  mu=sum(p*w for p,w in zip(probs,weights)); sx=sum(p*w*x for p,w,(x,y) in zip(probs,weights,vals));sy=sum(p*w*y for p,w,(x,y) in zip(probs,weights,vals))
  mass=vr=vs=F(0);sr=si=0
  for bits in itertools.product((0,1),repeat=len(weights)):
   pr=math.prod(p if b else 1-p for p,b in zip(probs,bits)); z=sum(w*b for w,b in zip(weights,bits));x=sum(w*b*x for w,b,(x,y) in zip(weights,bits,vals));y=sum(w*b*y for w,b,(x,y) in zip(weights,bits,vals));mass+=pr*z;sr+=pr*x;si+=pr*y;vr+=pr*(z-mu)**2;vs+=pr*((x-sx)**2+(y-sy)**2)
  ck('exact Bernoulli expected sums and both variances',mass==mu and (sr,si)==((mu if M=='signed' else sx),sy) and vr==vs==sum(p*(1-p)*w*w for p,w in zip(probs,weights)) and vs<=max(weights)*mu)
# Reserve/current/background triangle. True W6 phase vector may be complex. Norm bounds sufficient.
for N in (3,5,11,41):
 R=12*N
 for u in (-N,0,N):
  for old in (-N,-1,1,N):
   for new in (-N,-1,1,N):
    for i,ip in itertools.product((-1,0,1),repeat=2):
     outside=old-i-u; nt=u+(new-old)+(i-ip if M!='repeat' else ip-i)
     ck('exact trace steering including old and new proper repeats',abs(nt)<=R and new==ip+outside+nt)
# Disk convex steering at saturated transition; phases may be opposite background, not required small.
for z in (F(-4),F(-2),F(2),F(4)):
 for r in (F(-1),F(1)):
  for s in (F(0),F(1,3),F(1)):
   v=(1-s)*(z+r)-r if M!='prefix' else (1-s)*z-r
   ck('saturated transition convex exact',v==(1-s)*z+s*(-r) and abs(v)<=4)
# Exact discrete Gronwall row-kernel convolution in rational toy with noncommutative chronology frozen as a norm majorant.
for denom in (101,503,997):
 eps=F(1,denom);c=2;A=22;chi=1+A*eps; vac=1+c*eps
 S0=chi/(chi-vac);subsum=sum((F(1,2)**n/chi**n) for n in range(12));gain=eps*S0*subsum
 ck('discounted O(epsilon) kernel absorbed at arbitrary chronology',gain<F(1,2) and (eps*S0 if M!='partial' else S0)<1)
print(json.dumps(C,sort_keys=True));print('PASS: bounded exact and pinned numerical checks; asymptotic W6 operator estimates are analytical inputs.')
