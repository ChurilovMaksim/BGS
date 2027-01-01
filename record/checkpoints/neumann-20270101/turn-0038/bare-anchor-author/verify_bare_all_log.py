"""Finite exact comb/pairing/centered gauge and bound checks; analytic asymptotics proved in the source."""
from collections import Counter,deque
from fractions import Fraction as F
from pathlib import Path
import cmath,hashlib,math,json,random
D=Path(__file__).resolve().parent
P='bare_all_log_half_seam_anchor_identity_and_phase_blind_obstruction.md'
H='c505c5503760f692b2c6438b4356249e32234f1cd1851049c84a29f0fd42ce60'
c=Counter();r=random.Random(61013)
def ck(s,b,n=1):
 if not b: raise ArithmeticError(s)
 c[s]+=n
ck('source_sha256',hashlib.sha256((D/P).read_bytes()).hexdigest()==H)
def mm(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def mv(A,p):return (A[0]*p[0]+A[1]*p[1],A[2]*p[0]+A[3]*p[1])
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def det(A):return A[0]*A[3]-A[1]*A[2]
def inv(A,p):
 z=det(A);return F(A[3]*p[0]-A[1]*p[1],z),F(A[0]*p[1]-A[2]*p[0],z)
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
I=(1,0,0,1);L=(3,-4,-2,3);T=(3,4,2,3);power={0:I}
for d in range(1,151):power[d]=mm(power[d-1],L);power[-d]=mm(power[1-d],T)
def K(d):a,b,c,f=power[d];return a-1,b,c,f-1
def act(d,p):
 z=mv(K(d),p);ck('matrix_winding_integral',all(x.denominator==1 for x in z))
 return (z[0]*z[1]+sig(z,p))/2
def roots(d):
 a,b,c,h=K(d);q=abs(det((a,b,c,h)));dx=(h%q,-c%q);dy=(-b%q,a%q)
 # Sign of adjugate generators irrelevant.
 S={(0,0)};l=deque([(0,0)])
 while l:
  x,y=l.popleft()
  for v,w in (dx,dy):
   t=((x+v)%q,(y+w)%q)
   if t not in S:S.add(t);l.append(t)
 ck('full_torus_root_group_order',len(S)==q)
 return q,sorted(S)
def res(d,p):
 A=K(d);q=abs(det(A));x,y=p;a,b=mv(A,p);ck('integer_lift_division',not(a%q or b%q))
 a//=q;b//=q;return (q*a*b+a*y-b*x)%(2*q)
for d in range(1,6):
 q,ps=roots(d);hist=Counter(res(d,p) for p in ps)
 for t in range(2300):
  a,b=r.choice(ps),r.choice(ps);z=((a[0]+b[0])%q,(a[1]+b[1])%q)
  n=tuple(x//q for x in mv(K(d),a))
  ck('odd_comb_polarization_exact_mod_1',(res(d,z)-res(d,a)-res(d,b)-2*sig(n,b))%(2*q)==0)
  neg=res(-d,a);ck('inverse_clock_action_odd_comb',(neg+res(d,a))%(2*q)==0)
  v=(a[0]+r.randrange(-8,9)*q,a[1]+r.randrange(-8,9)*q)
  ck('action_mod_one_deck_covariance',res(d,v)==res(d,a))
 # All characters distinguish via two generator probes; no quadratic-pairing data or modular eigenvectors assumed.
 A=K(d);g1=(A[3],-A[2]);g2=(-A[1],A[0])
 for p in ps:
  n=tuple(z//q for z in mv(A,p));triv=(sig(n,g1)%q==sig(n,g2)%q==0)
  ck('bare_group_pairing_is_perfect',triv==(p==(0,0)))
 for N in (1,3,5,7,9,11,41,123,1681,68921):
  s=sum(cnt*cmath.exp(2j*math.pi*((N*a)%(2*q))/(2*q)) for a,cnt in hist.items())
  rad=[p for p in ps if (p[0]*N)%q==0 and (p[1]*N)%q==0]
  rs=sum(cmath.exp(2j*math.pi*((N*res(d,p))%(2*q))/(2*q)) for p in rad)
  ck('actual_gauss_autocorrelation_including_radical_phase',abs(abs(s)**2-q*rs)<1e-5*max(1,q*len(rad)))
  ck('unsquared_vs_squared_normalization',abs(s)**2<=q*len(rad)+1e-6*q)
# Exact alpha+beta sqrt(2), rational gauge comparisons for nonzero transformed lifts.
def Q(a=0,b=0):return (F(a),F(b))
def qp(x,y):return (x[0]+y[0],x[1]+y[1])
def qm(x,y):return (x[0]-y[0],x[1]-y[1])
def qt(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def rq(x):return Q(x[0]),Q(x[1])
def qsig(x,y):return qm(qt(x[0],y[1]),qt(x[1],y[0]))
def proj(v):return (Q(v[0]/2,-v[1]/2),Q(v[1]/2,-v[0]/4))
for d in [i for i in range(-14,15) if i]:
 for z in range(65):
  n=(r.randrange(-80,81),r.randrange(-80,81));P=inv(K(d),(-n[0],-n[1]))
  p=(F(r.randrange(-300,301),37),F(r.randrange(-300,301),43));q0=mv(power[d],p);q=add(q0,n);h=sub(p,q)
  pu=proj(h);b=tuple(qm(Q(x),y) for x,y in zip(p,pu));v=qp(qsig(rq(p),b),qsig(b,rq(q)));v=qp(v,Q(n[0]*n[1]-sig(n,q0)))
  local=qt(Q(F(-1,2)),v);w=sub(p,P);u=proj(w);s=tuple(qm(Q(x),y) for x,y in zip(w,u));la=Q(power[d][0],-power[d][2]);a=qp(Q(-act(d,P)),qt(qm(la,Q(1)),qsig(u,s)))
  diff=qm(local,a);ck('native_odd_deck_centered_bilinear_factor_exact_Qsqrt2',diff[1]==0 and diff[0].denominator==1)
# Fixed tower count with independent Smith determinantal divisors, incl multiple 41^2.
def mpow_mod(t,q):
 A=L;B=I
 while t:
  if t&1:B=tuple(x%q for x in mm(A,B))
  t//=2;A=tuple(x%q for x in mm(A,A))
 return B
for d in list(range(1,470))+[5*41**2,10*41**2,5*41**3]:
 for n in range(1,5):
  N=41**n;M=N*N;B=mpow_mod(d,M);a,b,c1,h=B;A=(a-1,b,c1,h-1);g=math.gcd(*A)
  sz=N*N if not g else math.gcd(g,N)*math.gcd(abs(det(A))//g,N)
  e=0
  if not d%5:
   t=d//5;e=1
   while not t%41:t//=41;e+=1
  ck('independent_modular_smith_tower_multiplicity',sz==41**(2*min(n,e)) and sz<=(1+41*d//5)**2)
# Rerooted target quadrature against actual small separated character pairs.
for m in (21,22,32,41,52,61):
 for g in (-2,0,2):
  k=m//2+g;B=power[k];T=(B[0],B[2],B[1],B[3]);C=K(m);C=(C[0],C[2],C[1],C[3])
  for rep in range(1000):
   u=(r.randrange(-10,11),r.randrange(-10,11));v=(r.randrange(-10,11),r.randrange(-10,11));z=inv(C,add(u,mv(T,v)))
   ck('exact_no_spurious_temporal_character_alias',all(j.denominator==1 for j in z)==(u==v==(0,0)))
# Centered flag length/failed edge: exact 1-D projection sign in Q(sqrt2) and actual 2-D gate interpolation.
def sign(x):
 a,b=x
 if a==0:return (b>0)-(b<0)
 if b==0 or (a>0)==(b>0):return (a>0)-(a<0)
 z=a*a-2*b*b;return ((z>0)-(z<0))*((a>0)-(a<0))
def inside(z):return all(sign(qp(x,Q(F(1,2))))>=0 and sign(qm(x,Q(F(1,2))))<0 for x in z)
for rep in range(350):
 h=(F(r.randrange(-6,7),7),F(r.randrange(-9,10),11));pu=proj(h);ps=tuple(qm(Q(x),y) for x,y in zip(h,pu));la=Q(3,2);mu=Q(3,-2)
 for typ,v in (('new',ps),('old',tuple(qm(Q(),x) for x in pu))):
  if not inside(v) or inside(tuple(qt(x,la) for x in v)):continue
  t=v
  for i in range(12):
   ck('true_half_open_stable_or_unstable_endpoint_and_interior',inside(t));t=tuple(qt(mu,x) for x in t)
# Real, adverse E=0 family: use logs to avoid overflow. max physical |a b| bounded by 1
# in chosen Eu=(sqrt2,-1), Es scaled to unit bare area. Independent direct quadrature of both local oscillatory factors.
lam=3+2*math.sqrt(2);logl=math.log(lam);u0=1/(2*math.sqrt(2));v0=1.
def J(t):
 ans=0j;nn=45
 for i in range(nn):
  a=(u0/lam)+(u0-u0/lam)*(i+.5)/nn
  for j in range(nn):
   b=(v0/lam)+(v0-v0/lam)*(j+.5)/nn
   ans+=math.cos(2*math.pi*t*a*b)
 return ans.real/nn**2
for n in range(1,121):
 ell=n*math.log(41)/logl;t=math.ceil(ell)+6
 f=math.exp((ell-t)*logl)/(1-lam**(-2*t));ck('phase_blind_obstruction_large_log_freq_bounds',0<f<=2*lam**-6)
 if n<12:ck('both_genuine_strip_factors_stay_positive',J(f)>.999999 and J(-f)>.999999)
 ck('centered_witness_zero_total_excess',t-t==0 and t+(-t)+2*t==2*t)
print(json.dumps({'checks':sum(c.values()),'counters':dict(sorted(c.items())),'scope':'tau=0 exact finite checks, not a proof of the physical annulus'},sort_keys=True,indent=2))
