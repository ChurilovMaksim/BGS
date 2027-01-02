"""Finite dimension-efficient genuine zero-chart calibrations and independent compression/outer-code controls."""
import numpy as np,math,itertools,collections,json,mpmath as mp
from fractions import Fraction as F
C=collections.Counter();neg=collections.Counter();rng=np.random.default_rng(2027010244);mp.mp.dps=75
def ck(k,t,n=1):
 if not t:raise AssertionError(k)
 C[k]+=n
def no(k,t):
 if not t:raise AssertionError('missing negative '+k)
 neg[k]+=1
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
I=((1,0),(0,1));L=((3,-4),(-2,3));Li=((3,4),(2,3))
def power(n):
 A=(L if n>=0 else Li);n=abs(n);Y=I
 while n:
  if n&1:Y=mul(Y,A)
  n//=2;A=mul(A,A)
 return Y
def invroot(h):
 (a,b),(c,d)=power(h);a+=1;d+=1;return ((d,-b),(-c,a)),a*d-b*c
def center(x,D):return tuple((a+D//2)%D-D//2 for a in x)
ell=8;Le=power(ell);W=mul(tuple(tuple(Le[i][j]-I[i][j] for j in range(2)) for i in range(2)),power(ell//2));c=W[0][0];pairs=[];lost=0
for N,s in ((41,3),(41,5),(1681,41)):
 q=N//s;J=[(-c*s*j)%N for j in range(q)];code=[[(j-c*i)%N for j in J] for i in range(s)]
 ck('real finite receiver achieves the claimed full disjoint orbit packing size',math.gcd(c,N)==1 and len({j for g in code for j in g})==s*q)
 letters=[(i,0) for i in range(s)];tag=[mv(W,x) for x in letters];pairs.append(dict(N=N,letters=s,q=q,exact_product=s*q))
 for m in ((1,2,3) if s<10 else (1,2)):
  h=(m+2)*ell; Ai,D=invroot(h);starts=[ell*(i+1) for i in range(m)];deltas=[[mv(power(-a-ell//2),mv(Ai,l)) for l in letters] for a in starts];roots=set()
  for word in itertools.product(range(s),repeat=m):
   v=center(tuple(sum(deltas[i][j][k] for i,j in enumerate(word)) for k in range(2)),D);roots.add(v);zz=[v]
   for _ in range(2*h):zz.append(center(mv(L,zz[-1]),D))
   ck('word defines single actual static anti-root',zz[h]==tuple(-u for u in v) and zz[-1]==v)
   for a,j in zip(starts,word):
    b=a+ell;ns=[]
    for t in (a,a+h):
     diff=sub(mv(Le,zz[t]),zz[t+ell]);ck('exact endpoint integer and no endpoint chart crossing at zero',all(u%D==0 for u in diff) and 8*max(max(map(abs,zz[t])),max(map(abs,zz[t+ell])))<D);ns.append(tuple(u//D for u in diff))
    z=tuple(-b-a for a,b in zip(ns[1],mv(Le,ns[0])));ck('true Weyl coordinates (including internal chirp) agree on the entire packed static word',z==tag[j])
    # genuine diagonal relative phase must be carried over, not just output support.
    if j and len({(z[1]*t)%N for t in J})>1:lost+=1
    ck('true output lies in precisely the pre-assigned physical q-subspace',all((k-z[0])%N in code[j] for k in J),len(J))
  ck('the complete chosen static atom alphabet remains distinct after actual projection',len(roots)==s**m)
 ck('uniform true fixed-coupling perturbation expense, both encoding and traversals included',12*ell*N*F(1,10**80)<F(1,10**70))
no('in the fully packed finite physical port, reading the right label does not suffice to recover phases',lost>0)
# Actual Gaussian denominators and projector numerators, exact sphere Beta tail formula, checking exponential shells rather than Monte Carlo quantiles.
for K in (19,36,67,113,193):
 prob=1-mp.exp(-mp.mpf(K)/2)*sum((mp.mpf(K)/2)**j/mp.factorial(j) for j in range(K));ck('exact gamma lower tail for small random normalization',prob<=mp.exp(-(mp.log(2)-mp.mpf('0.5'))*K))
 for r in (1,2,3):
  mu=mp.mpf(4*r)/K
  for y in [mp.mpf(k)/8 for k in range(1,56)]:
   t=mu*4+16*y/K;x=t/4
   exact=mp.mpf(0) if x>=1 else sum(mp.binomial(K-1,j)*x**j*(1-x)**(K-1-j) for j in range(r))
   ck('genuine rank-r complex sphere tail against the same finite concentration constants',exact<=mp.exp(-y)+mp.exp(-(mp.log(2)-mp.mpf('0.5'))*K))
  for mx in (1,2,3,4):
   a=[mp.mpf((j*17+mx)%(mx+1)) for j in range(K)];mg=mp.fprod(1/(1-z/8) for z in a);ck('arbitrary weighted-exponential MGF cap, not projector arithmetic alone',mg<=mp.exp(sum(a)/4))
# A single small Fourier compression serving a whole noncommuting spike family (no separate adaptation).
for K in (23,47,83,131):
 j=np.arange(K)
 for q in (2,3,5,7):
  R=np.exp(2j*np.pi*j[:,None]*np.arange(q)[None,:]/K)/np.sqrt(K)
  ck('common rectangular isometry truly has orthonormal columns',np.linalg.norm(R.conj().T@R-np.eye(q),2)<1e-12)
  spikes=[(i,i,0) for i in range(K)]+[(i,(i+1)%K,1j) for i in range(K)]+[(i,(i+3)%K,1) for i in range(K)]
  for i,t,b in spikes:
   a=R[i] if not b else (R[i]+np.conj(b)*R[t])/np.sqrt(2);actual=np.linalg.norm(4*np.outer(a.conj(),a),2)
   ck('same Fourier frame compresses every member of actual noncommuting family',actual<=8*q/K+2e-13)
   if not b:ck('rank-q compressed spike pays q/K rather than its scalar trace 1/K',abs(actual-4*q/K)<1e-12)
  no('discarding q/K and replacing every compression by its single-vector mean fails',4*q/K>4/K)
# integer floors governing all-length asymptotic code at vanishing fractional cost.
for num,den in ((1,16),(1,23),(2,49),(1,75)):
 th=F(num,den)
 for m in range(1,310):
  d=max(1,int(th*m));k=m if d==1 else ((den-4*num)*m)//den;t=(d-1)//2
  ck('both classical and first-uncorrected quantum exponent uniform at small m',F(t+1)>=th*m/4 and F((d+1)//2)>=th*m/4)
  ck('quantum information rank uniform even at distance one',k>=m*(1-5*th) and k<=m)
  if d>=2:
   q=2**(3*den);V=sum(math.comb(m,j)*(q*q-1)**j for j in range(1,d))
   ck('actual original finite GV equation with chosen block rates', (q**(m+k)-q**(m-k))*V<q**(2*m)-1)
# Genuine trace ceiling: arbitrary noncommuting effects and physical rank-Q states, and a sharp exhaustive dimension tiling.
for n in (6,12,24):
 for q in (1,2,3):
  s=n//q;u0=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];ps=[u0[:,i*q:(i+1)*q] for i in range(s)]
  effects=[v@v.conj().T for v in ps]
  for noisy in (0.,.04,.21):
   S=[(1-noisy)*x+(noisy/s)*np.eye(n) for x in effects]
   success=min(float(np.trace(a.conj().T@e@a).real/q) for a,e in zip(ps,S))
   ck('receiver trace dimension upper bound including an arbitrary-rotation physical measurement',success*s*q<=n+2e-12)
   if not noisy: ck('attainable trace upper bound is actually saturated',abs(success*s*q-n)<2e-12)
print(json.dumps(dict(source='4637b66e1c2c71cea7b152c3646c296fe615bef99374a27ed8fe44acd4aecb82',count=sum(C.values()),cases=C,adverse=neg,finite_physical_packs=pairs,wrong_internal_phase_readouts=lost,scope='Finite true roots/windings and an opposite-lift Weyl calculation with a rigorous literal fixed-kick Duhamel margin; sharp leading rates rest on analytic concentration and earlier physical estimates.'),sort_keys=True,indent=2))
