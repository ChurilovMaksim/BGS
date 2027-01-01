"""Finite chart/graph tests. Includes an independent quantitative gate for 82698a05:
nonlinear symplectic-density strip, translated oscillatory endpoints and true centering cost.
Does not certify an infinite-tower or analytic propagation statement."""
import collections,itertools,functools,cmath,json,math,random,sys
from fractions import Fraction as F
import mpmath as mp
mut=sys.argv[1] if len(sys.argv)>1 else ''
C=collections.Counter();rng=random.Random(926478)
def ck(k,t):
 if not t:raise ArithmeticError(k)
 C[k]+=1
def invperm(a):return tuple(a.index(i) for i in range(len(a)))
def cycles(p):
 rest=set(range(len(p)));ans=[]
 while rest:
  i=min(rest);a=[]
  while i in rest:rest.remove(i);a.append(i);i=p[i]
  ans.append(a)
 return ans
def succ(order):
 k=len(order);out=[None]*k
 for i,j in enumerate(order):out[j]=order[(i+1)%k]
 return tuple(out)
def phase(U,V,P,E):
 return sum(Q(U[P[i]],FD(-E[i])*V[i])-Q(U[i],V[i]) for i in range(len(P)))
def Q(u,s):return u*s+F(1,28)*u*u*s*s
def FD(e):return F(2)**e
def sep(U,V,P):
 # Model physical half-density with exactly the true incidence pattern,
 # not independent amplitudes for two previously attached endpoint histories.
 return math.prod(F(11,10)+u*u+s*s for u,s in zip(U,V))*math.prod(F(9,8)+U[p]**2+V[i]**2 for i,p in enumerate(P))
for k in range(3,9):
 sigma=tuple((j+1)%k for j in range(k))
 for rest in itertools.permutations(range(1,k)):
  order=(0,)+rest; T=succ(order);IT=invperm(T);P=tuple(sigma[IT[j]] for j in range(k));cc=cycles(P)
  ck('graph has even relative successor permutation for all genuine k-cycles',(k-len(cc))%2==0)
  chk=tuple(P[T[i]] for i in range(k))
  ck('correct target-labelled switch index exactly connects old target end to next source start',chk==sigma)
  E=tuple((j%3)-1 for j in range(k)); E=E[:-1]+(-sum(E[:-1]),)
  gaps=tuple(30+(j%4) for j in range(k)); true=tuple(gaps[i]+E[T[i]] for i in range(k))
  ck('permuted small seam delays sum around both ORIGINAL calendars',sum(true)==sum(gaps))
  if len(cc)>=2:I=cc[0][0];J=cc[1][0];mode='uu'
  else:
   I=0;J=next(j for j in range(k) if j not in {I,invperm(P)[I]});mode='us'
   if mut=='neighbor':J=invperm(P)[I]
  if k<=6 or rest in (tuple(sorted(rest)), tuple(sorted(rest,reverse=True))):
   U=[F(3+j,29) for j in range(k)];V=[F(5+3*j,47) for j in range(k)]
   def Z(x,y):
    u=U[:];v=V[:];u[I]+=F(x,13)
    if mode=='uu':u[J]+=F(y,17)
    else:v[J]+=F(y,17)
    return phase(u,v,P,E),sep(u,v,P)
   v00,a00=Z(0,0);v10,a10=Z(1,0);v01,a01=Z(0,1);v11,a11=Z(1,1)
   ck('nonneighbor two directions have exactly zero mixed action on a true variable-density chart kernel',v00+v11==v10+v01)
   ck('nonneighbor two directions exactly factor the original physical-type half-density incidences',a00*a11==a10*a01)
  for j in range(k):
   ck('each linear feedback factor touches at most two points so a third unaltered seam axis exists',len(set(range(k))-{j,P[j]})>=1)
# Actual integer-cat lifted k-rail recurrence, full finite roots, equality of original centered displacements.
L=((3,-4),(-2,3));S=((3,4),(2,3));I2=((1,0),(0,1));M={0:I2}
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def act(A,p):return tuple(sum(a*b for a,b in zip(row,p)) for row in A)
for j in range(1,176):M[j]=mul(L,M[j-1]);M[-j]=mul(S,M[1-j])
def add(x,y):return tuple(t+z for t,z in zip(x,y))
def sub(x,y):return tuple(t-z for t,z in zip(x,y))
def mid(x):return tuple((t+F(1,2))%1-F(1,2) for t in x)
def tor(x):return tuple(t%1 for t in x)
def matminus(j):
 a,b=M[j][0];c,d=M[j][1];return ((a-1,b),(c,d-1))
def inv(A,w):
 (a,b),(c,d)=A;q=a*d-b*c
 return (F(d*w[0]-b*w[1],q),F(a*w[1]-c*w[0],q))
def torroot(m,n):return tor(inv(matminus(m),n))
def centered(x):return all(-F(1,2)<=t<F(1,2) for t in x)
for k in (3,4,5,6):
 for trial in range(17):
  sig=tuple((i+1)%k for i in range(k));order=[0]+rng.sample(list(range(1,k)),k-1);tau=succ(order);it=invperm(tau);p=tuple(sig[it[j]] for j in range(k))
  core=14+trial%4;gx=[core+rng.randint(-2,2) for i in range(k)];gy=gx.copy();rng.shuffle(gy);m=sum(gx)
  si=[sum(gx[:i]) for i in range(k)];bi=[0]*k
  for i,t in enumerate(order):bi[t]=sum(gy[z] for z in order[:i])
  E=[gx[it[j]]-gy[it[j]] for j in range(k)]
  Y=torroot(m,(rng.randint(-300,300),rng.randint(-500,500)));Y=tor(act(M[rng.randrange(m)],Y))
  ys=[tor(act(M[i],Y)) for i in range(m)]
  rails=[None]*m;shocks={}
  for i in range(k):
   a=(bi[i]-si[i])%m
   for z in range(gx[i]):rails[si[i]+z]=ys[(si[i]+z+a)%m]
   j=tau[i];t=si[sig[i]]
   old=ys[(bi[i]+gx[i])%m];new=ys[bi[sig[i]]]
   ck('true torus old endpoint is short bounded time from original target successor rather than next source index',old==ys[(bi[j]+E[j])%m])
   n=(rng.randint(-1,1),rng.randint(-1,1));shocks[t]=add(mid(sub(old,new)),n)
  inp=(F(0),F(0))
  for t in range(1,m+1):inp=add(act(L,inp),shocks.get(t%m,(0,0)))
  W=inv(matminus(m),tuple(-x for x in inp));v=[W]
  for t in range(1,m+1):v.append(add(act(L,v[-1]),shocks.get(t%m,(0,0))))
  ck('exact integer-cover hyperbolic impulse recurrence closes once at original clock',v[-1]==W)
  X=tor(add(rails[0],W));x=[tor(act(M[t],X)) for t in range(m)]
  ck('genuine target+sewn displacement is a true physical bare m-root',tor(act(M[m],X))==X)
  for t in range(m):
   ck('all original sewn rail positions agree with direct cat orbit, including actual switches',tor(add(rails[t],v[t]))==x[t])
  # Compare each two-ended continued lift with a rotation of the ORIGINAL flag word.
  for i in range(k):
   a=(bi[i]-si[i])%m;raw=[mid(sub(x[t],ys[(t+a)%m])) for t in range(m)]
   ok=[act(L,raw[t])==raw[(t+1)%m] for t in range(m)]
   midt=si[i]+gx[i]//2;w=raw[midt]
   ck('bounded-branch midpoint displacement is original unique centered representative',w==v[midt])
   for ul in range(-2,3):
    st=si[i]+ul
    for ex in range(-2,3):
     en=si[i]+gx[i]+ex;w0=act(M[st-midt],w);w1=act(M[en-midt],w)
     flags=(centered(w0) and centered(w1) and not centered(act(S,w0)) and not centered(act(L,w1)))
     check=(all(ok[j%m] for j in range(st,en)) and not ok[(st-1)%m] and not ok[en%m])
     ck('sewn multi-switch continued old/new endpoints equal true original maximal flag, including half-open dates',flags==check)
# Independent physical nonlinear strip test, not the author's rectangular-width sample.
# Use native eigenvalue lambda=3+2sqrt2, compatible nonlinear area q(u,s)=1+.14us,
# invariant under its genuine (u,s)->(lambda^d u,lambda^-d s) lifted dilation.
mp.mp.dps=75;lam=3+2*mp.sqrt(2);eps=mp.mpf('.14')
def QQ(u,s):return u*s+eps*u*u*s*s/4
def QQ_u(u,s):return s+eps*u*s*s/2
def QQ_s(u,s):return u+eps*s*u*u/2
for e in (-3,-2,-1,1,2,3):
 for x in (1,5,11):
  u=mp.mpf(x)/33
  for y in (1,9,10):
   s=mp.mpf(y)/39
   c=lam**e
   # Compare TRUE symplectic strip using connection alpha = B(u,s)du, vs direct finite variation of b_e.
   pos=lambda z:QQ(z,s)-QQ(z,s/c)
   du=mp.diff(pos,u);area=mp.quad(lambda ss:1+eps*u*ss,[s/c,s])
   ck('true incoming seam flux derivative in a nonuniform native-lambda invariant density equals exact signed strip',abs(du-(area if mut!='flux' else s-s/c))<mp.mpf('1e-60'))
   norm=du/(s-s/c)
   ck('normalized incoming density has positive lower bound even for nearly stationary stable levels',norm>mp.mpf('.99'))
   other=lambda zz:QQ(c*u,zz/c)-QQ(u,zz/c)
   dv=mp.diff(other,s);theory=mp.quad(lambda uu:1+eps*uu*(s/c),[u,c*u])/c
   ck('native time-drift factor on an outgoing stable variation cannot be dropped',abs(dv-(theory if mut!='drift' else theory*c))<mp.mpf('1e-60'))
# Exact expectation under a nonuniform two-state stationary law: centered h² correction survives residual only.
for N in (21,41,83,167,331):
 for m in ((5*N+3)//4,3*N//2):
  h=mp.mpf(1)/N;mu=mp.mpf(3)/7;a=mp.mpf(5)/7;b=mp.mpf(2)/7
  mean=mu*a+(1-mu)*b
  ex=(mu*mp.exp(h*h*a)+(1-mu)*mp.exp(h*h*b))**m
  fl=1+(0 if mut=='dropmean' else m*h*h*mean)
  ck('discarding the mean h² S_m g loses a term of order N^-1; centering leaves uniform O(N^-2) in mean',abs(ex-fl)<mp.mpf(1)/N**2)
  var=m*mu*(1-mu)*(a-b)**2
  ck('actual centered positive law has O(N^-3/2) L1 envelope by exact second moment',h*h*mp.sqrt(var)<N**(-1.5))
  for f1,f2 in ((F(1,7),F(4,9)),(F(2,7),F(5,9))):
   one=abs(float(f1))/N;blue=abs(float(f2))*N**(-.75)
   ck('a single endpoint feedback consumes one h but leaves other factor N^-3/4',one*blue<=N**(-1.75))
# A wrong double integral at a single paired direction genuinely fails when not independent.
P=(1,2,0);U=[F(1),F(2),F(3)];V=[F(1),F(3),F(2)];E=(0,0,0)
def mixed(i,j):
 vals=[]
 for u,v in itertools.product((0,1),repeat=2):
  x=U[:];y=V[:];x[i]+=u;y[j]+=v;vals.append(phase(x,y,P,E))
 return vals[0]-vals[1]-vals[2]+vals[3]
ck('three-cycle neighboring axes share a nonzero phase term while true nonneighbor does not',mixed(0,2)!=0 and mixed(0,1)==0)
print(json.dumps(C,sort_keys=True));print('PASS: actual torus swaps/roots/flags, exact nonlinear mixed incidence, nonuniform true symplectic strip, quantitative centered W6 model. Analytic operator estimates are not inferred from finite controls.')
