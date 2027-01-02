"""Independent peer of e5d566a7. No author proof code, physical symbol FM001 eqs. (1-2)."""
import collections,cmath,itertools,json,math,random
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
rng=random.Random(582707)
cnt=collections.Counter();neg=collections.Counter();err={};avgs=[]
def ck(key,x,n=1):
 if not x: raise RuntimeError(key)
 cnt[key]+=int(n)
def eq(key,x,y,tol=4e-10):
 x,y=np.broadcast_arrays(x,y);e=float(np.max(abs(x-y)));err[key]=max(e,err.get(key,0));ck(key,e<tol,x.size)
def no(key,x):
 if x:neg[key]+=1
def mul(A,B,n):return tuple((A[(i//2)*2]*B[i%2]+A[2*(i//2)+1]*B[2+i%2])%n for i in range(4))
def powt(k,n):
 Z=(1,0,0,1);A=(3,2,4,3) if k>=0 else (3,-2,-4,3);k=abs(k)
 while k:
  if k&1:Z=mul(Z,A,n)
  A=mul(A,A,n);k//=2
 return Z
def op(A,x,n):return ((A[0]*x[0]+A[1]*x[1])%n,(A[2]*x[0]+A[3]*x[1])%n)
def wd(x,y):return x[1]*y[0]-x[0]*y[1]
def twist(t,x,n):return op(powt(t,n),x,n)
P=41
# Spectral sampling of the literal scalar potential, at a grid above its bandwidth.
x=2*np.pi*np.arange(43)[:,None]/43; y=2*np.pi*np.arange(11)[None,:]/11
r=lambda A:(1-np.cos(7*A))*(1+np.cos(A));alpha=math.atan2(4,-3)
g=np.cos(7*x)-.1+r(x)*(.1+np.sin(x)/100)+r(x+np.pi)*np.cos(y-alpha)/100
sp=np.fft.fft2(g)/g.size; freq=lambda n,i: i if 2*i<n else i-n
C={(freq(43,i),freq(11,j)):complex(z) for (i,j),z in np.ndenumerate(sp) if abs(z)>1e-10}
ck('full physical Fourier support',len(C)==32 and (0,0) not in C and max(abs(k) for k,l in C)==9)
for (k,l),c in C.items():
 eq('midpoint Hermitian coefficients',c,C[-k,-l].conjugate())
 ck('two units after true diagonalization',all((k+j*l)%P for j in (12,-12,17,-17)))
def ar(T,d):
 k,l=T
 for _ in range(abs(d)):
  if d<0:k,l=3*k-2*l,-4*k+3*l
  else:k,l=3*k+2*l,4*k+3*l
 return k,l
lag={}
for d in range(-10,11):
 v=0j
 for u,c in C.items():
  b=ar(u,d); v+=c*C.get((-b[0],-b[1]),0)
 lag[d]=v
eq('real symmetric lag covariance',list(lag.values()),list(reversed(lag.values())))
V=sum(lag.values());eq('native physical V',V,1650797/4000000);ck('only nearest lag',all(abs(z)<1e-12 for d,z in lag.items() if abs(d)>1))
for H in (13,24,41,97,389):
 tri=sum((H-abs(d))*z for d,z in lag.items() if 1<=d<H)+H*lag[0]/2;rect=sum((H-abs(d))*z for d,z in lag.items() if abs(d)<H)
 eq('exact rectangular equals twice ordered after calendar correction',rect,2*tri);eq('finite lag boundary coefficient',rect-H*V,-2*lag[1])
 no('separate traversal must count both lag orientations',abs(tri-rect)>1);no('cross-branch W W* otherwise not identity',abs(-2*tri+rect/2)>.1)
# Infinite Weyl products checked against direct evolution of every COMB column, not author's swap formula.
def pairings(z):
 if not z:yield ();return
 a=z[0]
 for i in range(1,len(z)):
  for rem in pairings(z[1:i]+z[i+1:]):yield ((a,z[i]),)+rem
def chord(K,labels,N):
 total=0;m=len(K)
 for i,(l,r) in enumerate(K):
  for j,(s,t) in enumerate(K):
   if l<s<r<t: total+=wd(labels[i],labels[j])
 return total%N
for q in range(1,6):
 for chordset in pairings(tuple(range(2*q))):
  for N in (41,41**2,41**6):
   w=[twist(rng.randrange(2*N),rng.choice(list(C)),N) for _ in range(q)]
   order=[None]*(2*q)
   for (i,j),u in zip(chordset,w):order[i]=u;order[j]=(-u[0],-u[1])
   z=chord(chordset,w,N); off=acc=0
   for k,l in order:acc+=k*(2*off+l);off+=l
   ck('chronological midpoint equals exact chord crossings',off==0 and (acc-2*z)%(2*N)==0)
   if N==41:
    rows=np.arange(N);off=0;theta=np.zeros(N,dtype=np.int64)
    for k,l in order:theta+=k*(2*(rows+off)+l);off+=l
    eq('every actual comb diagonal',np.exp(np.pi*1j*(theta%(2*N))/N),cmath.exp(2j*np.pi*z/N))
   no('forgetting crossing sign changes physical phase',z and 2*z%N and abs(cmath.exp(2j*np.pi*z/N)-1)>.25)
# Exact shift and conditional image counting at the growing splitter. Use 1,2,3 section moduli and original literal frequency choices.
for n in (3,4,5,6,7,8,9,10,12,15):
 R=n//3;M=P**R;N=P**n;d=5*P**(n-1-R);step=P**(n-R);T=powt(d,N);U=tuple((a-(1 if i in (0,3) else 0))//step for i,a in enumerate(T));ck('shift matrix truly of claimed valuation',all((a-(i in (0,3)))%step==0 for i,a in enumerate(T)) and (U[0]*U[3]-U[1]*U[2])%P!=0)
 for _ in range(60):
  a,b,c=[twist(rng.randrange(2*N),rng.choice(list(C)),N) for _ in range(3)];j=rng.randrange(2*M+31);acted=op(powt(j*d,N),a,N);lin=op(U,a,M)
  z=(wd(a,b)-wd(a,c))%N;zj=(wd(acted,b)-wd(acted,c))%N;jj=(wd(lin,b)-wd(lin,c))%M
  ck('all incident edge shifts combine with signs',zj==(z+step*j*jj)%N)
 if R>3:continue
 period=5*P**(R-1)
 for jj in range(18 if R==3 else 40):
  u=twist(rng.randrange(2*N),rng.choice(list(C)),N);v=twist(rng.randrange(2*N),rng.choice(list(C)),N);a=op(U,u,M);other=rng.randrange(M);v0=v[0]%M,v[1]%M
  hist=collections.Counter();v1=v0
  for i in range(period):
   hist[(wd(a,v1)+other)%M]+=1;v1=((3*v1[0]+2*v1[1])%M,(4*v1[0]+3*v1[1])%M)
  ck('complete orbit, not all residues',v0==v1,len(hist))
  ck('quadratic fibre multiplicity even near stationary values',max(hist.values())<=2*P**(R//2),len(hist))
  q=math.floor(M**.8);bad=sum(v for k,v in hist.items() if min(k,M-k)<M**.4); bound=(2*math.ceil(M**.4)+1)*2*P**(R//2);ck('conditional bad rows bound without restricting date-order event',bad<=bound)
  no('stationary value preimages are not always singletons',max(hist.values())>1)
 # exact orbit support, cross-trace folded bad pairs STILL POSSIBLE at selected cancellation target
 h=N+3
 for u in C:
  forms=[u,twist(h,u,N)];z=forms[-1];forms.append(((z[0]+u[0])%N,(z[1]+u[1])%N))
  for v in forms:
   starts=collections.Counter(twist(s,v,N) for s in range(min(850,5*N//41+5)));ck('one-point actual modulo-N selection',max(starts.values())<=1+850//(5*N//41))
   no('forbidden colour loss is asymptotic not exact',twist(17,v,N) in starts)
# Complete crossed domains and partially ordered subboxes. For two central crossing Weyls build actual date sum vs commutative surrogate.
for n in (1,2,3):
 N=P**n;P0=5*P**(n-1)
 for h in (N-2,N,N+9):
  for u,v,sh in (((7,0),(6,1),0),((1,-1),(7,0),h),((9,0),(-8,-1),-h)):
   v0=twist(sh,v,N);phase=[];v=v0
   for d in range(P0):
    phase.append(cmath.exp(2j*np.pi*(wd(u,v)%N)/N));v=((3*v[0]+2*v[1])%N,(4*v[0]+3*v[1])%N)
   phase=np.array(phase);r=np.arange(-h+1,h);ww=h-abs(r);allc=np.dot(ww,phase[r%P0])/h**2;ordered=np.dot(ww[r>0],phase[r[r>0]%P0])/h**2
   avgs.append([n,h,sh,float(abs(allc)),float(abs(ordered))]);no('actual full crossed sum is not unit mass',abs(allc)<.5)
# Direct count of change in domains when shifting an incident date; broad coloured boundaries not invariant.
for h in (9,17,29):
 for q in (1,3,7):
  pts=np.array(list(itertools.product(range(-q,h+q),range(h),range(h))))
  def domain(p):
   x,y,z=p.T;return (x>=1)&(x<h-1)&(x+2<=y)&(z-1<=x)&(z<h//2+2)
  m0=domain(pts);m1=domain(pts+np.array((q,0,0)))
  ck('ordered shift boundary surface cost',np.count_nonzero(m0!=m1)<=4*(q+1)*h*h); no('domain is not pointwise translation invariant',np.any(m0!=m1))
# Word-level common-clock free test. Enumerate Taylor terms of XY X* Y*, not just its individual marginal moments.
@lru_cache(None)
def NC(word):
 if len(word)%2:return 0
 if not word:return 1
 return sum(NC(word[1:j])*NC(word[j+1:]) for j in range(1,len(word),2) if word[j]==word[0])
def conv(a,b,K):return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(K+1)]
def pw(a,n,K):
 r=[F(1)]+[F(0)]*K
 for _ in range(n):r=conv(r,a,K)
 return r
K=6
# factors (i z)^j removed, so all signs are the adjoint signs only; odd coefficients vanish.
def wordcoeff(seq):
 output=[F(0) for _ in range(K+1)]
 def visit(j,word,wt):
  if j==len(seq):output[len(word)]+=wt*NC(word);return
  t,s=seq[j]
  for k in range(K-len(word)+1):visit(j+1,word+(t,)*k,wt*F(s**k,math.factorial(k)))
 visit(0,(),F(1));return output
b=[F(NC((0,)*j),math.factorial(j)) for j in range(K+1)]
for n,m in ((1,1),(1,3),(2,2),(2,3),(4,1)):
 xs=[(i,1) for i in range(n)];ys=[(i,1) for i in range(n,n+m)]
 adj=lambda q:[(j,-s) for j,s in q[::-1]]
 got=wordcoeff(xs+ys+adj(xs)+adj(ys)); xx=pw(b,2*n,K);yy=pw(b,2*m,K);xy=conv(xx,yy,K)
 ck('shared multitime commutator coefficients match free trace',got==[a+b-c for a,b,c in zip(xx,yy,xy)],K+1)
 comp=wordcoeff(adj(xs)+xs+ys);ck('same date cancellations across reversed traversal',comp==pw(b,m,K),K+1);no('redrawing each repeated increment changes moments',comp!=pw(b,m+2*n,K))
# Laguerre polynomials from the independent explicit one-time moment expression.
Q={0:[F(1)]}
for k in range(1,15):Q[k]=[F(math.comb(k,k-j-1)*(-k)**j,k*math.factorial(j)) for j in range(k)]
for k in range(2,15):
 rhs=[F(0) for _ in range(k-1)]
 for j in range(1,k):
  for a,qa in enumerate(Q[j]):
   for b,qb in enumerate(Q[k-j]):rhs[a+b]-=F(k,2)*qa*qb
 ck('free moment derivative identity',rhs==[j*Q[k][j] for j in range(1,k)],len(rhs))
no('scalar circular Brownian has a different second moment',Q[2]==[1,-1] and abs(-math.exp(-2)-math.exp(-4))>.1)
for tag in ['separate traversal must count both lag orientations','cross-branch W W* otherwise not identity','forgetting crossing sign changes physical phase','stationary value preimages are not always singletons','forbidden colour loss is asymptotic not exact','actual full crossed sum is not unit mass','domain is not pointwise translation invariant','redrawing each repeated increment changes moments','scalar circular Brownian has a different second moment']:ck('required adverse '+tag,neg[tag]>0)
print(json.dumps({'status':'PASS','checks':dict(cnt),'total':sum(cnt.values()),'native_true_V_from_sampled_physical_symbol':round(V.real,11),'negative_witnesses':dict(neg),'errors':err,'native_actual_crossed_date_average_samples':avgs,'scope':'independent midpoint Weyl/shift/fold-date arithmetic controls + finite mixed free-model Taylor gates; not a new fixed-strength or microscopic BGS test'},sort_keys=True,indent=2))
