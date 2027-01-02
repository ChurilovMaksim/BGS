"""Finite peer controls for e453919a; scalar FM001 -> frequency samples; direct physical chirp via Fourier metaplectic action."""
import itertools,math,cmath,json,random,collections
import numpy as np
rng=random.Random(89513);cnt=collections.Counter();neg=collections.Counter();err={};scores=[]
def ck(k,t,n=1):
 if not t:raise ValueError(k)
 cnt[k]+=int(n)
def eq(k,a,b,tol=4e-9):
 a,b=np.broadcast_arrays(a,b);z=float(np.max(abs(a-b)));err[k]=max(err.get(k,0),z);ck(k,z<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
def mul(A,B,n):return tuple((A[(i//2)*2]*B[i%2]+A[2*(i//2)+1]*B[2+i%2])%n for i in range(4))
def powt(k,n):
 Z=(1,0,0,1);A=(3,2,4,3)
 while k:
  if k&1:Z=mul(Z,A,n)
  A=mul(A,A,n);k//=2
 return Z
def op(A,x,n):return ((A[0]*x[0]+A[1]*x[1])%n,(A[2]*x[0]+A[3]*x[1])%n)
def wd(x,y):return x[0]*y[1]-x[1]*y[0]
def qfun(u,C,q):return wd(u,op(C,u,q))*pow(2,-1,q)%q
def chirp(x,q):return np.exp(2j*np.pi*(x%q)/q)
def act(u):return 3*u[0]+2*u[1],4*u[0]+3*u[1]
def centre(n,i):return i if 2*i<n else i-n
x=2*np.pi*np.arange(41)[:,None]/41;y=2*np.pi*np.arange(7)[None,:]/7
f=lambda w:(1-np.cos(7*w))*(1+np.cos(w));g=np.cos(7*x)-.1+f(x)*(.1+np.sin(x)/100)+f(x+np.pi)*np.cos(y-math.atan2(4,-3))/100
spec=np.fft.fft2(g)/g.size;cs={(centre(41,i),centre(7,j)):complex(z) for (i,j),z in np.ndenumerate(spec) if abs(z)>1e-12}
groups=[];seen=set()
for u in cs:
 if u in seen:continue
 grp=[u]
 for sg in (-1,1):
  x=u
  for _ in range(14):
   if sg==1:x=act(x)
   else:x=(3*x[0]-2*x[1],-4*x[0]+3*x[1])
   if x in cs:grp.append(x)
 seen.update(grp);groups.append(grp)
weights=[(a[0],abs(sum(cs[u] for u in a))**2) for a in groups];V=sum(w for _,w in weights);eq('reconstructed true V',V,1650797/4000000);big=sum(w for u,w in weights if u in [(7,0),(-7,0)]);eq('two literal seventh harmonic orbit weights',big,81/200)
def args(h,n,r):
 D=41**(n-r);N=41**n;q=41**r;ee=1 if h%5==0 else 5;S=powt(2*h,N);A=powt(2*h*ee,N);C=tuple((a-(i in (0,3)))//D for i,a in enumerate(A));ck('actual torsion lift level',all((a-(i in (0,3)))%D==0 for i,a in enumerate(A)) and (C[0]+C[3])%q==0 and (C[0]*C[3]-C[1]*C[2])%41!=0); return N,D,q,ee,S,C
# Physical EGO identity and actual diagonalization of M^{2he} using its exact chirp-FFT kernel.
# q^2=N small illustrative depth is sufficient for the exact static chirp algebra; asymptotic gates below use q<=N^(1/4).
n=2;N=41**n;q=41;D=41;I=np.arange(N);fac=-pow(8,-1,N);eta=chirp((fac*3*(I*I%N))%N,N);ind=(I*(-2*fac))%N
st=[(0,0)]+[(rng.randrange(q),rng.randrange(q)) for _ in range(44)];bases=np.zeros((N,len(st)),complex)
for j,(s1,s2) in enumerate(st):
 j0=(-s2)%q;bases[j0+D*np.arange(q),j]=chirp(s1*np.arange(q),q)/np.sqrt(q)
for h in (1253,1255,1262,1263):
 N,D,q,ee,S,C=args(h,2,1);active=bases.copy()
 # M^{5*41} is projectively scalar (exact modular Weyl Egorov); the calibration divides by the (0,0) entry.
 for _ in range(2*h*ee%(5*41)):
  active=eta[:,None]*np.fft.ifft(eta[:,None]*active,axis=0)[ind,:]*np.sqrt(N)
 diag=np.sum(bases.conj()*active,axis=0);eq('full bare metaplectic action diagonal on valid torsion chars',active,bases*diag,tol=1e-10);eq('physical quadratic sign no arbitrary orientation',diag/diag[0],chirp(np.array([qfun(u,C,q) for u in st]),q),tol=1e-10)
 no('chirp conjugate fails in fixed midpoint convention',np.max(abs(diag/diag[0]-chirp(-np.array([qfun(u,C,q) for u in st]),q)))>.5)
# Direct genuine multiplication and difference equation for toral symbols, both degree branches and actual eligible growing levels.
for n,r in ((4,1),(6,1),(8,2),(11,2),(12,3),(15,3)):
 q=41**r;N=41**n;M=41**(n-1-r);base=3*41**(r+1)//4
 for dt in range(8):
  j=base+dt
  if j%41==0:continue
  h=M*j;N,D,q,ee,S,C=args(h,n,r);inv2=pow(2,-1,q);inv4=pow(4,-1,q)
  for _ in range(150):
   s=tuple(rng.randrange(q) for i in range(2));u=rng.choice(list(cs));v=rng.choice(list(cs));c=op(C,v,q);sm=tuple((s[i]-v[i])%q for i in (0,1))
   ck('Egorov-derived difference equation', (qfun(s,C,q)-qfun(sm,C,q)-wd(s,c)-wd(c,v)*inv2)%q==0)
   ss=tuple((s[i]-inv2*v[i])%q for i in (0,1));ck('true quadratic completion', (qfun(s,C,q)+qfun(sm,C,q)-2*qfun(ss,C,q)-qfun(v,C,q)*inv2)%q==0)
   ck('orbital phase T-invariance',qfun(act(u),C,q)==qfun(u,C,q));ck('true symplectic polarization', (wd(u,op(C,v,q))-wd(v,op(C,u,q)))%q==0)
  if r!=1:continue
  a,b=np.meshgrid(np.arange(q),np.arange(q),indexing='ij')
  Q=lambda a,b:(((C[2]*a+C[3]*b)*a-(C[0]*a+C[1]*b)*b)*inv2)%q
  A=chirp(Q(a,b),q);tt=A.mean();tt2=(A*A).mean();eq('unabbreviated Gauss magnitudes',[abs(tt),abs(tt2)],[1/q,1/q])
  K=np.zeros_like(A);psi=0j
  for u,w in weights:
   psi+=w*chirp(wd(u,op(C,u,q))*inv4,q);v=u
   for _ in range(5):K+=w/5*np.roll(A,v,axis=(0,1));v=op((3,2,4,3),v,q)
  eq('physical Markov covariance with quadratic character',np.mean(K*A),tt2*psi)
  for time in (.07,.9,2.1):
   actual=tt2-time*(K*A).mean();independent=tt2-time*V*tt*tt;gap=q*abs(actual-independent)/time
   ck('literal uniform numerical strict separation',gap>.387);scores.append([n,ee,h,round(gap,9)]);no('absolute differences of moduli can miss the signal',q*abs(abs(actual)-abs(independent))/time<.37)
# Independent crossed product A*Z_5 with nonconstant torsion. Compare direct C-Wick expression to A-colored freeness explicitly.
q=11;ee=5;grid=np.arange(q);sig=3;tau=chirp((grid**5)%q,q);one=np.ones(q,complex);zero=np.zeros(q,complex);K=lambda f:sum(np.roll(f,pow(sig,j,q)) for j in range(ee))/ee
def autom(f,j):return f[(grid*pow(sig,j,q))%q]
def mult(x,y):return x[0]*autom(y[0],x[1]),x[1]+y[1]
def add(x,y):
 # input grades need not be equal initially; after multiplication every contracted term has same total full grade.
 ck('aggregate C grade exact',x[1]==y[1]);return x[0]+y[0],x[1]
def expectA(x):return zero.copy() if x[1]%ee else x[0]*tau**(x[1]//ee)
def rat(coeff,col):
 if len(col)%2:return (zero.copy(),sum(s for _,s in coeff))
 if not col:return coeff[0]
 pieces=[]
 for j in range(1,len(col),2):
  if col[0]!=col[j]:continue
  ip=rat(coeff[1:j+1],col[1:j]); outside=rat(coeff[j+1:],col[j+1:])
  # inner homogeneous degree must be absorbed into the torsion; keep its integer grade externally to avoid ambiguity.
  deg=ip[1]
  if deg%ee:middle=(zero.copy(),deg)
  else:middle=(K(expectA(ip))/tau**(deg//ee),deg)
  pieces.append(mult(mult(coeff[0],middle),outside))
 if not pieces:return zero.copy(),sum(s for _,s in coeff)
 r=pieces[0]
 for z in pieces[1:]:r=add(r,z)
 return r
for degree in (2,4,6,8):
 for it in range(50):
  js=[rng.randrange(5) for i in range(degree)];names=[rng.randrange(2) for i in js]
  if it%3==0: # positive targeted nested or crossed repeated conjugates, not only zeros
   left=[rng.randrange(5) for i in range(degree//2)];js=left+left[::-1];names=[0]*degree
  fs=[chirp(grid**2*rng.randrange(1,11)+grid*rng.randrange(11),q) for i in js]
  coeff=[(one,js[0])]+[mult(mult((one,-js[i]),(fs[i],0)),(one,js[i+1])) for i in range(degree-1)]+[mult((one,-js[-1]),(fs[-1],0))]
  c=expectA(rat(coeff,names));target=expectA(rat([(one,0)]+[(f,0) for f in fs],list(zip(js,names))));eq('same-path conjugates independent over A only after true C Wick',c,target,tol=2e-10)
  no('identifying sheets forces spurious contraction',np.max(abs(c-expectA(rat([(one,0)]+[(f,0) for f in fs],names))))>.02)
for tag in ['chirp conjugate fails in fixed midpoint convention','absolute differences of moduli can miss the signal','identifying sheets forces spurious contraction']:ck('required negative '+tag,neg[tag]>0)
print(json.dumps({'status':'PASS','nchecks':sum(cnt.values()),'kernels':dict(cnt),'max_errors':err,'negative':dict(neg),'physical_normalized_separation_samples':scores,'scope':'actual physical bare FFT, true torsion arithmetic and finite Gibbs/Wick algebra controls, not finite numerical validation of the stochastic or fixed-tau limit'},sort_keys=True,indent=2))
