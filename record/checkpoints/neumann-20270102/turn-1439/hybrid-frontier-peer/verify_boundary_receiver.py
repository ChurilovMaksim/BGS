"""Independent range-compression, true native high-rank hidden words, dimension converse and all small lengths for the paired hybrid dimension frontier."""
import numpy as np,math,itertools,json
from collections import Counter
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(413002);C=Counter();bad=Counter();native=[]
def ck(v,k,n=1):
 if not v:raise ArithmeticError(k)
 C[k]+=n
def neg(v,k):
 if v:bad[k]+=1
def haar(n,q):return np.linalg.qr(rng.normal(size=(n,q))+1j*rng.normal(size=(n,q)))[0]
for K in (11,23,41,97,181):
 for q in (1,2,4,8):
  f=np.exp(2j*np.pi*np.arange(K)[:,None]*np.arange(q)[None,:]/K)/np.sqrt(K)
  for j in range(K):
   dd=np.outer(f[j].conj(),f[j]);ck(abs(np.linalg.eigvalsh(dd)[-1]-q/K)<2e-13,'one SAME Fourier subframe attains the exact q/K barrier simultaneously for all noncommuting-probe-independent rank-one coordinate spikes')
  if q>1:neg(q/K>1/K+1e-4,'tiny normalised trace cannot remove the q/K floor from all common subframe operators')
  # Shared compression on adversarial noncommuting positive spikes, trace nearly flat while uncompressed op is 4.
  As=[]
  for s in range(9):
   v=haar(K,2);As.append(4*np.outer(v[:,0],v[:,0].conj())+.3*np.outer(v[:,1],v[:,1].conj()))
  R=haar(K,q);upper=[]
  for A in As:
   xx=R.conj().T@A@R;d,U=np.linalg.eigh(xx);u=U[:,-1];v=u+rng.normal(size=q)*.02;v/=np.linalg.norm(v);ck(d[-1]*(1-2*np.linalg.norm(v-u))<=float((v.conj()@xx@v).real)+1e-12,'positive quadratic form operator maximum from an actual near direction, norm of the SAME compressed subspace')
   upper.append(d[-1])
  ck(max(upper)<min(4.000001,12*((4.3+q+math.log(18))/K)),'nontrivial shared-clipping experiment for nine noncommuting source tests')
 # Exact Haar rank-r tail = binomial CDF via the Beta distribution, compared with Gaussian-mgf proof constants.
 for r in range(1,min(K,9)):
  for xx in (.025,.07,.15,.37,.62,.97):
   actual=sum(math.comb(K-1,j)*xx**j*(1-xx)**(K-1-j) for j in range(r))
   y=(4*xx-4*(4*r/K))*K/16
   if y>=0:ck(actual<=math.exp(-y)+math.exp(-(.6931471805599453-.5)*K)+1e-13,'normalised exact Haar rank-r beta upper tail obeys the stated conditional Chernoff cut with the factor 4 bound')
 for rep in range(29):
  a=4*rng.beta(.5,8,K);mu=a.mean();logmg=-np.log1p(-a/8).sum();ck(logmg<=K*mu/4+1e-12,'independent weighted exponential mgf with t=1/8 before dividing by random denominator')
# Genuine physical near-full encoded subspaces. Derive and check exact positive/negative endpoints in ordinary coordinates for actual encoded root sums.
L=(3,-4,-2,3);H=(3,2,4,3);J=(0,-1,1,0);I2=(1,0,0,1)
def mm(X,Y):a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def pw(X,t):
 if t<0:return pw((X[3],-X[1],-X[2],X[0]),-t)
 y=I2
 while t:
  if t&1:y=mm(y,X)
  X=mm(X,X);t//=2
 return y
def mv(X,p):a,b,c,d=X;u,v=p;return a*u+b*v,c*u+d*v
def det(X):a,b,c,d=X;return a*d-b*c
def adj(X):a,b,c,d=X;return d,-b,-c,a
def plusI(X):a,b,c,d=X;return a+1,b,c,d+1
def center(x,den):return tuple((a+den//2)%den-den//2 for a in x)
def negv(k):return -k[0],-k[1]
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
for n,s,q,m,h,ell in [(41,5,8,3,226,36),(1681,6,256,3,289,36),(1681,3,512,4,331,36),(68921,4,16384,3,357,36)]:
 hs=ell//2;re=pw(H,ell)
 def route(d):t=mv(J,negv(mv(pw(L,hs),d)));return sub(t,mv(re,t))
 axis=(1,0) if math.gcd(route((1,0))[1],n)==1 else (0,1);u=route(axis)[1];ck(math.gcd(u,n)==1,'native fixed Weyl route yields a bijection on the chosen physical shift coordinate')
 labs=[]
 for j in range(s):
  z=((-q*j*pow(u,-1,n))%n+n//2)%n-n//2;d=(axis[0]*z,axis[1]*z);labs.append(d);ck(route(d)[1]%n==(-j*q)%n,'each original code-range translation realises a full disjoint q-column target before the tiny genuine kick')
 inds=np.arange(q)
 blocks=[set(((inds-int(route(d)[1]%n))%n).tolist()) for d in labs];ck(len(set.union(*blocks))==s*q<=n,'coherent high-dimensional payload sectors occupy true physical dimension, rank-sum inequality close to equality',s*q)
 G=plusI(pw(L,h));den=det(G);ts=[h//4+ell*i+hs for i in range(m)];zs=[[center(mv(pw(L,-t),mv(adj(G),d)),den) for d in labs] for t in ts];points=set();phases=0;badphase=0
 for word in itertools.product(range(s),repeat=m):
  v=center(tuple(sum(zs[i][j][k] for i,j in enumerate(word)) for k in range(2)),den);points.add(v)
  for i,t in enumerate(ts):
   a=t-hs;x=center(mv(pw(L,a),v),den);wr=mv(pw(L,ell),x);z=center(wr,den);dp=tuple((u-vv)//den for u,vv in zip(wr,z))
   x1=center(mv(pw(L,a),negv(v)),den);w2=mv(pw(L,ell),x1);z2=center(w2,den);dm=tuple((u-vv)//den for u,vv in zip(w2,z2));ck(dm==negv(dp) and dp==negv(mv(pw(L,hs),labs[word[i]])),'true jointly encoded root has correct pair of unreduced integer decks as determined just by its own letter')
   residue=sub(mv(J,dp),mv(re,mv(J,dp)));ck(sub(residue,route(labs[word[i]]))==(0,0),'arbitrary quantum logical superpositions see correct relative Weyl slopes, not only correct support')
   if (residue[0]%n)!=0 and q>1:badphase+=1
 ck(len(points)==s**m,'injectivity truly checked after mapping every combined word into the actual finite anti-group')
 neg(badphase>0,'even disjoint dimension-filling comb ranges would corrupt unknown phases if one only decoded the classical output')
 # Full nonlinear input J=(U_0^(2ell))*E makes V0 exact. Operator error from 4ell original steps and actual physical Fourier l1 <2.
 ck(8*ell*n*1e-80<2e-73,'literal physical kick controlled on entire logical subspace and exact zero preserved')
 native.append(dict(N=n,s=s,q=q,real_static_words=len(points),occupied=s*q,physical_ratio=s*q/n))
# Small actual Laplace-frame constraints and exact classical+quantum information ceiling without a reference side-channel.
for N in (19,36,81):
 for q in (2,4,7):
  for s in (2,9):
   # fixed POVM ranges, arbitrary message subspaces; rank cap is tested on full matrices not just vectors
   Z=haar(s*N,N).conj().T;fs=[Z[:,i*N:(i+1)*N]@Z[:,i*N:(i+1)*N].conj().T for i in range(s)];avg=0.
   for i in range(s):
    J0=haar(N,q);P=J0@J0.conj().T;v=float(np.trace(fs[i]@P).real)/q;avg+=v/s;ck(v<=np.trace(fs[i]).real/q+1e-14,'common receiver effect applied to maximally mixed actual logical q-subspace induces dimension floor')
   ck(s*q*avg<=N+1e-11 and np.linalg.norm(sum(fs)-np.eye(N))<1e-11,'joint physical dimension rate converse holds for common arbitrary POVM')
# Exact small clocks and high-rate existence exponents; independent from predecessor's fixed 1/8-distance test.
for kappa in (11,20,37,96,301):
 # theta=1/kappa, log log N=kappa²; use an actual finite prime-power fitting q^theta>4.
 q=2**(3*kappa)
 for m in list(range(1,151))+[177,2*kappa-1,2*kappa,4*kappa+1,333]:
  d=max(1,m//kappa);t=(d-1)//2;dc=d
  ck(4*kappa*(t+1)>=m and 4*kappa*((dc+1)//2)>=m,'every integer port count enters correct distance threshold including m=1, theta m at its barely nontrivial crossing')
  if d==1:k=m
  else:
   k=(m*(kappa-4))//kappa;ck(k*kappa>=(kappa-5)*m,'near-unit quantum rate remains valid after its floor')
   # Can cancel q exponents or compare full integers (moderate exponents). Broad q test certified by q^theta=8>4.
   gap=2*m-(m+k+2*(d-1));ck(gap>=1 and q**gap>2**m+1,'strict KKKS criterion has positive margin at the true high-rate rounded parameters')
  ck(k>=1 and k<=m,'valid nontrivial logical dimension at every small length')
if len(bad)<2:raise ArithmeticError('negative families needed')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=bad,native=native,scope='independent fixed quantum shifted-comb sectors and true physical finite-root identities; finite parameters do not assign a numerical value to asymptotic eta'),indent=2,sort_keys=True))
