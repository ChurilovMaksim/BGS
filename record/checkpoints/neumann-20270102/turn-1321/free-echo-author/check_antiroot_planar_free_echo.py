"""Finite tests for the primitive chord and free-calendar mechanisms. No inference from finite data to Sine statistics."""
import math,cmath,itertools,collections,json,functools,random
from fractions import Fraction as F
import numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1)
C=collections.Counter();neg=set(); samples=[]; rng=random.Random(582139)
def ck(ok,m):
 if not ok: raise ArithmeticError(m)
 C[m]+=1
def mul(A,B,n):return tuple((A[i//2*2]*B[i%2]+A[i//2*2+1]*B[2+i%2])%n for i in range(4))
def power(T,k,n):
 v=(1,0,0,1);u=tuple(x%n for x in T)
 while k:
  if k%2:v=mul(v,u,n)
  u=mul(u,u,n);k//=2
 return v
def act(A,w,n):return ((A[0]*w[0]+A[1]*w[1])%n,(A[2]*w[0]+A[3]*w[1])%n)
def initT(a,n):return power((3,2,4,3),a,n)
def dom(a,b):return a[0]*b[1]-a[1]*b[0]
def negv(a):return (-a[0],-a[1])
def allpairs(lst):
 if not lst:yield ();return
 x=lst[0]
 for j in range(1,len(lst)):
  for rem in allpairs(lst[1:j]+lst[j+1:]):yield ((x,lst[j]),)+rem
def edges(pair):
 return [(i,j) for i,(a,b) in enumerate(pair) for j,(c,d) in enumerate(pair) if a<c<b<d]
def gens(pair,labels):
 W=[None]*(2*len(pair))
 for (a,b),v in zip(pair,labels):W[a]=v;W[b]=negv(v)
 return W
def crossphase(E,U):return -sum(dom(U[i],U[j]) for i,j in E)
def Wmatrix(v,n):
 k,l=v;I=np.arange(n);M=np.zeros((n,n),dtype=complex);M[I,(I+l)%n]=np.exp(1j*np.pi*((k*(2*I+l))%(2*n))/n);return M
for q in range(1,6):
 count=0
 for pair in allpairs(tuple(range(2*q))):
  ee=edges(pair);count+=not ee
  U=[(rng.randrange(-53,76),rng.randrange(-42,52)) for _ in range(q)]
  W=gens(pair,U);twice=-sum(dom(u,v) for i,u in enumerate(W) for v in W[i+1:]);e=crossphase(ee,U)
  ck(twice==2*e,'exact integral crossing character with conjugate phases')
  if not ee:ck(e==0,'nested or disjoint words have exactly unit trace')
  if q<4 or rng.randrange(89)==0:
   for n in (41,43):
    M=np.eye(n,dtype=complex)
    for u in W:M=M@Wmatrix(u,n)
    ck(np.max(abs(M-np.eye(n)*cmath.exp(2j*np.pi*(e%n)/n)))<1e-12,'full raw midpoint Weyl matrix not commutative surrogate')
  if e%41 and not 'erase crossed phase' in neg:neg.add('erase crossed phase')
 ck(count==math.comb(2*q,q)//(q+1),'native chord sign table gives Catalan planar count')
# Lift correct derivative for complete crossed diagrams, with other graph interactions, large second-half rotations and time shifts.
for n in (3,4,5,7,9,12,16,19,24):
 R=n//3;P=41**n;M=41**R;e=P//M;D=5*41**(n-1-R);A=initT(D,P)
 ck(all((x-y)%e==0 for x,y in zip(A,(1,0,0,1))),'actual elementary lift digit')
 B=tuple((x-y)//e for x,y in zip(A,(1,0,0,1)));ck(math.gcd(dom((B[0],B[1]),(B[2],B[3])),41)==1,'both split derivative digits units')
 for j in [0,1,2,-1,-17,41**2+3,M*2+1]+[rng.randrange(-2*M,2*M) for _ in range(8)]:
  Aj=initT((j%M)*D,P);ck(tuple((x+j*e*y)%P for x,y in zip((1,0,0,1),B))==Aj,'large positive and negative moving phases exact linear lift')
 for it in range(190):
  q=rng.randrange(2,7);order=list(range(2*q));rng.shuffle(order);pair=sorted(sorted(order[2*i:2*i+2]) for i in range(q));E=edges(pair)
  if not E:continue
  # Frequencies of native dictionary have bounded k and |l|<=1. Allow larger set in tests, excluding zero.
  ds=[(rng.choice(tuple(range(-9,0))+tuple(range(1,10))),rng.choice((-1,0,1))) for _ in range(q)]
  starts=[rng.randrange(0,3*P) for _ in range(q)];h=rng.randrange(P,2*P);halves=[rng.randrange(2) for _ in range(q)]
  U=[act(initT(s+k*h,P),d,P) for s,k,d in zip(starts,halves,ds)];s0=rng.choice(rng.choice(E));dt=rng.randrange(M);dU=act(B,U[s0],M)
  J=-sum(dom(dU,U[j]) if i==s0 else dom(U[i],dU) if j==s0 else 0 for i,j in E)
  v=act(initT(starts[s0]+dt*D+halves[s0]*h,P),ds[s0],P);uu=U.copy();uu[s0]=v
  ck((crossphase(E,uu)-crossphase(E,U)-dt*e*J)%P==0,'whole crossed-graph derivative on genuine physical calendar')
  if (crossphase(E,uu)-crossphase(E,U))%P:neg.add('Taylor phase is not constant upon p-adic date shifts')
# Finite complete split circles, derivative fibre counts, including true zero-branch of square at composite level.
def sqrt2(n):
 x=17;M=41
 for _ in range(1,n):x=(x-((x*x-2)//M)*pow(2*x,-1,41)*M)%(M*41);M*=41
 return x
for R in (1,2,3):
 M=41**R;b=sqrt2(R);lam=(3+2*b)%M;period=5*41**(R-1);ck(pow(lam,period,M)==1 and pow(lam,period//5,M)!=1 and (R==1 or pow(lam,period//41,M)!=1),'exact primitive split-orbit period')
 for a,bb,c in ((1,1,0),(1,-1,0),(2,19,34),(113,51,-211),(1,1,-2)):
  fib=collections.Counter((a*y+bb*pow(y,-1,M)+c)%M for y in range(1,M) if y%41)
  ck(max(fib.values())<=2*41**(R//2),'exact all-unit quadratic double root bound')
  oo=collections.Counter();y=1
  for j in range(period):oo[(a*y+bb*pow(y,-1,M)+c)%M]+=1;y=y*lam%M
  for res,cnt in oo.items():ck(cnt<=fib[res] and cnt<=2*41**(R//2),'every native orbit derivative fibre')
  if R>1 and max(fib.values())>2:neg.add('discarding the ramified double-root square branch')
  for lim in (1,2,math.ceil(M**.4)):
   bad=sum(val for k,val in oo.items() if min(k,M-k)<=lim);ck(bad<=(2*lim+1)*2*41**(R//2),'unconditioned absolute size of bad derivative phases')
 for k in range(-9,10):
  for l in (-1,0,1):
   if k==l==0:continue
   ck((k+b*l)%41 and (k-b*l)%41 and (k+pow(b,-1,M)*l)%41 and (k-pow(b,-1,M)*l)%41,'all literal bounded labels primitive in both possible axis conventions')
# One actual crossed trace, averaged over both genuine arithmetic calendars of full periods.
for n in (1,2,3,4):
 N=41**n;P=5*41**(n-1);d=(7,1);v=d;acc=[0j]*3;UU=((7,1),(6,1),(1,0))
 for j in range(P):
  for i,u in enumerate(UU):acc[i]+=cmath.exp(-2j*np.pi*(dom(u,v)%N)/N)
  v=((3*v[0]+2*v[1])%N,(4*v[0]+3*v[1])%N)
 ck(v==d,'native primitive full circle closes');samples.append([n,P,[round(abs(x/P),10) for x in acc]])
ck(abs(samples[1][-1][1]-.2)<1e-10 and samples[-1][-1][1]>.0001,'reject the false exact annihilation of every crossing');neg.add('all crossed terms exactly zero instead of averaging')
ck(max(samples[-1][-1])<.009,'actual large Heisenberg crossing lost vs identically one planar word')
# Independent finite free-Wick enumeration of noncommutative chronological powers; partial path followed by its adjoint cancels term by term after summation.
@functools.lru_cache(None)
def wick(w):
 if not w:return 1
 return sum(wick(w[1:k])*wick(w[k+1:]) for k in range(1,len(w),2) if w[0]==w[k])
def coeff(cells,sgn,k):
 z=F(0)
 for seq in itertools.combinations_with_replacement(range(len(cells)),k):
  v=wick(tuple(cells[i] for i in seq))
  if not v:continue
  multiplicities=collections.Counter(seq);den=math.prod(math.factorial(m) for m in multiplicities.values());z+=F(v*math.prod(sgn[i] for i in seq),den)
 return z
for L in (2,3,4):
 for k in (0,2,4,6):
  b=tuple(range(L));u=b+tuple(reversed(b));ck(coeff(u,(1,)*L+(-1,)*L,k)==(k==0),'free path and its exact adjoint cancel every finite coefficient')
 # At order four two traversals have m2(T)=1-2T+3/2 T²...; finite date correction from the single-step SC cumulants.
 b=tuple(range(L))*2;SG=(1,)*(2*L);a2=coeff(b,SG,2);a4=coeff(b,SG,4)
 ck(a2==2*L and a4==F(3,2)*L*L-F(1,6)*L,'true finite free product two-pass quadratic/quartic, including single-date correction')
# Closed moment formula tested as independent exact ODE polynomial identity, not matrix heat substitution.
def poly(r):
 if not r:return [F(1)]
 return [F((-1)**k*math.comb(r,k+1)*r**max(0,k-1),math.factorial(k)*(r if k==0 else 1)) for k in range(r)]
for r in range(1,17):
 p=poly(r);ck(p[0]==1,'free heat moment initial')
 for j in range(r):
  dc=(j+1)*p[j+1] if j+1<len(p) else F(0)
  rr=sum((sum((x*poly(r-i)[j-k] for k,x in enumerate(poly(i)) if 0<=j-k<r-i),F(0)) for i in range(1,r)),F(0))
  ck(dc==-F(r,2)*rr,'finite triangular free moment generator, not classical m_r')
if poly(2)!=[F(1)]:neg.add('commutative exp(-2T) has the wrong second physical moment')
print(json.dumps(dict(total=sum(C.values()),cases=C,actual_deterministic_single_crossed_trace=samples,negative=sorted(neg),scope='finite mechanisms and exact Taylor controls; no fixed-strength local limit'),indent=2,sort_keys=True))
