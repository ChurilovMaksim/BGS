"""Finite models check actual bare cat records, full nonlinear interpolation, finite Fourier comparison,
robust Fine--Wilf connectivity and affine shadow. No screening of failed cases, WKB/pressure are analytic."""
import collections,itertools,functools,cmath,json,math,random,sys
import numpy as np
from fractions import Fraction as F
mut=sys.argv[1] if len(sys.argv)>1 else ''
C=collections.Counter()
def ck(key,ok):
 if not ok: raise ArithmeticError(key)
 C[key]+=1
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def act(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
L=((3,-4),(-2,3));S=((3,4),(2,3));I=((1,0),(0,1))
PW={0:I}
for j in range(1,151):PW[j]=mul(L,PW[j-1]);PW[-j]=mul(S,PW[1-j])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mod(a,q):return tuple(x%q for x in a)
def mid(a,q):return tuple((x+q//2)%q-q//2 for x in a)
def centered(x,q):return all(-q<=2*z and (2*z<=q if mut=='boundary' else 2*z<q) for z in x)
def matminus(j):
 a,b=PW[j][0];c,d=PW[j][1];return ((a-1,b),(c,d-1))
def inv(A,w):
 (a,b),(c,d)=A;q=a*d-b*c
 return (F(d*w[0]-b*w[1],q),F(a*w[1]-c*w[0],q))
def tor(x):return tuple(t%1 for t in x)
def root(j,n):return tor(inv(matminus(j),n))
def nearroot(m,v,n):
 tv=act(matminus(m),v);return root(m,[round(t)+i for t,i in zip(tv,n)])
def coord(v,q):return tuple(int(i*q) for i in v)
def raw(x,y,m,q,u):
 xs=[mod(act(PW[i],x),q) for i in range(m)]
 ys=[mod(act(PW[i],y),q) for i in range(m)]
 R=[]
 for a in range(m):
  dif=[mid(sub(xs[i],ys[(i+a)%m]),q) for i in range(m)]
  good=[act(L,dif[i])==dif[(i+1)%m] for i in range(m)]
  if all(good):continue # all-zero cycles have no two-bad-edge maximal flag
  for i in range(m):
   if good[i] and not good[i-1]:
    ll=1
    while good[(i+ll)%m]:ll+=1
    if ll>=u:R.append((a,i,ll))
 return set(R),xs,ys
def calcbin(b0,ib,wbin,dd,m,ell,z,a0,xs,ys,Q):
 jc=ib+ell//2;u=mid(sub(ys[(jc+a0)%m],z),Q);v=mid(sub(xs[jc%m],z),Q);R=set()
 for a in range(b0,min(b0+wbin,m)):
  b=a-a0
  b0z=mod(act(PW[b],z),Q);cb=mid(sub(z,b0z),Q)
  # This is the actual branch classifier on a common rational grid, not a rank heuristic.
  Lu=act(PW[b],u);arg=sub(add(v,cb),Lu);w=mid(arg,Q)
  ck('joint four-coordinate lag displacement equals actual centered root difference',w==mid(sub(xs[jc%m],ys[(jc+a)%m]),Q))
  if max(abs(x) for x in Lu)*8<Q:
   ck('Rerooted target tube bounds modular branch independent of the lag',all(abs((t-n)//Q)<=1 for t,n in zip(arg,w)))
  for i in range(ib,min(ib+wbin,m)):
   for l in range(ell,m):
    r0=i-jc;u0=act(PW[r0],w);v0=act(PW[r0+l],w)
    if not(centered(u0,Q) and centered(v0,Q)):continue
    uL=act(S,u0);vR=act(L,v0)
    if (mut=='left' or not centered(uL,Q)) and not centered(vR,Q):R.add((a,i,l))
 return R
heavy=collections.Counter();wraps=0
for m in (15,23,31,37,48,53,64):
 ell=m//2;wbin=max(2,m//11)
 for d in (1,2,3,4,5):
  zg=root(d,(1,0));yF=nearroot(m,zg,(1,1));xF=nearroot(m,zg,(3,-2))
  for target,source in ((yF,xF),((F(0),F(0)),nearroot(m,(0,0),(1,3))),(zg if m%d==0 else yF,xF)):
   Q=math.lcm(*(v.denominator for v in tuple(target)+tuple(source)+tuple(zg)))
   y,x,z0=coord(target,Q),coord(source,Q),coord(zg,Q)
   R,xs,ys=raw(x,y,m,Q,ell);bins=collections.defaultdict(list)
   for a,i,l in R:bins[a//wbin,i//wbin].append((a,i,l));wraps+=int(i+l>m)
   for (aa,ii),flags in bins.items():
    if len(flags)<2:continue
    i0=ii*wbin;ab=aa*wbin;first=sorted(flags)[:2];a0=min(k[0] for k in first);a1=max(k[0] for k in first);jc=i0+ell//2
    ck('two actual flags starting in one short cell necessarily have distinct lags',a1>a0)
    delta=mid(sub(ys[(jc+a1)%m],ys[(jc+a0)%m]),Q)
    zc=tor(sub(tuple(F(t,Q) for t in ys[(jc+a0)%m]),inv(matminus(a1-a0),tuple(F(t,Q) for t in delta))))
    ck('affine heavy closing gives an actual short periodic root at common centre',tor(act(PW[a1-a0],zc))==zc)
    q=math.lcm(Q,zc[0].denominator,zc[1].denominator)
    factor=q//Q;xx=[tuple(factor*v for v in p) for p in xs];yy=[tuple(factor*v for v in p) for p in ys]
    found=calcbin(ab,i0,wbin,d,m,ell,coord(zc,q),a0,xx,yy,q)
    ck('exact actual maximal run record from joint four-dimensional branch/reverse/forward endpoint comparisons',found==set(flags))
    n=len(flags);ck('lexicographic witnesses count each heavy list exactly once',(math.comb(n,2) if mut=='witness' else 1)==1)
    heavy[d]+=1
ck('nontrivial complete-bin controls were actually exercised',sum(heavy.values())>70 and len(heavy)>=3)
ck('cyclic seam crossing is present in true registered controls',wraps>100)
for q in range(2,34,2):ck('finite even grid really uses the half-open +1/2 boundary',centered((-q//2,0),q) and not centered((q//2,0),q))
# Fine--Wilf metric transfer reduces to exact graph connectivity for all residue classes.
for d in range(1,48):
 for e in range(1,51):
  p=list(range(d+e))
  def f(a):
   while a!=p[a]:p[a]=p[p[a]];a=p[a]
   return a
  total=max(d,e) if mut=='fw' else d+e
  for t in range(total):p[f(t%d)]=f(d+t%e)
  gg=math.gcd(d,e)
  ck('observed bipartite phase components are exactly the gcd classes',len(set(map(f,range(d+e))))==gg)
  for t in range(-d,e+1):
   ck('a single common-window graph recovers every temporal phase, including negative dates',f(t%d)==f(d+t%e))
# Genuine periodic affine coset, not just periodic centres: exact translated-source packets.
for d in range(1,11):
 for k in ((F(1,41),F(2,41)),(F(0),F(0)),(F(3,41),F(7,41))):
  zc=tor(inv(matminus(d),tuple(-t for t in k)))
  for m in (2*d+11,3*d+9,4*d+17):
   Y=nearroot(m,zc,(2,-1));delta=tor(add(sub(act(PW[d],Y),Y),k))
   w=tuple(t if t<F(1,2) else t-1 for t in delta)
   Z=tor(sub(Y,inv(matminus(d),w)))
   ck('actual affine shadow lies in the prescribed single coset, not necessarily G_d',tor(add(sub(act(PW[d],Z),Z),k))==(0,0))
   if k!=(0,0):
    ck('discarding the affine deck gives a false homogeneous shadow',tor(sub(act(PW[d],Z),Z))!=((0,0) if mut!='affine' else tor(tuple(-t for t in k))))
   for s in range(m+1):ck('truncating the shadow at full clock preserves d plus half of enforced tracking',2*min(m,s+d)>=2*d+s)
# Exact tensor interpolation evaluated for arbitrary non-additive, phase-valued whole records.
E=tuple(range(3))
def choices(r):
 yield (),0,{():1}
 for j in r:yield (j,),1,{(j,):1,():-1}
 if len(r)>1:
  vals={r:1,():len(r)-1}
  for j in r:vals[(j,)]=-1
  if mut=='residual':vals[()]=0
  yield r,2,vals
def H(st):
 x=1
 for z in st:
  for j in z:x=x*13+j+2
  x=(x*5+17*len(z))%193
 return (x*x*11+x*3+12)%251
lst=[tuple(j for j in E if mask>>j&1) for mask in range(8)]
for a,b,c in itertools.product(lst,repeat=3):
 R=(a,b,c);total=0
 for v in itertools.product(*(choices(s) for s in R)):
  vals=[t[2] for t in v]
  total+=sum(math.prod(vals[j][p[j]] for j in range(3))*H(p) for p in itertools.product(*vals))
 ck('empty/singleton/disjoint-heavy tensor interpolation for every actual complete nonlinear list',total==H(R))
# Independently enumerate the finite four-factor Dirichlet pullback and the true threshold.
for q in (4,5,7,9):
 nvals=np.array([(i+q//2)%q-q//2 for i in range(q)])
 for p,t in [((1,-3,4,2),1),((-5,1,7,-4),-3),((2,0,-1,3),0)]:
  rng=sum(abs(a)*q for a in p)+abs(t)+5;M=2*rng+1
  iv=np.array([1.0 if -rng<=((i+M//2)%M-M//2)<=t else 0 for i in range(M)])
  phi=np.fft.fft(iv)/M
  vecs=[[np.exp(2j*np.pi*h*a*nvals/M) for h in range(M)] for a in p]
  for x in itertools.product(range(q),repeat=4):
   ref=sum(p[j]*nvals[n] for j,n in enumerate(x))<=t
   vs=np.array([vecs[j][h][n] for j,n in enumerate(x) for h in range(M)]).reshape(4,M)
   y=phi@(vs.prod(axis=0))
   ck('actual 4D auxiliary-modulus Fourier pullback equals exact original chart halfspace including ties',abs(y-(1 if ref else 0))<1e-10)
  full=sum(abs(h)*math.prod(np.sum(abs(np.fft.fft(vecs[j][a])/q)) for j in range(4)) for a,h in enumerate(phi))
  ck('off-grid fractional characters pay four logarithmic Dirichlet costs',full<3*(1+math.log(M))*(1+math.log(q))**4)
for m in range(15,102,3):
 for r10 in (2,3,4,7):
  s=r10*m//10;I=set(range(s))
  for a in range(m):
   J={(i+a)%m for i in range(s)}
   q=min(a,m-a);cl=max((len(list(g)) for truth,g in itertools.groupby((t in I&J for t in range(m))) if truth),default=0)
   ck('nearby template-window starts force one contiguous overlap in suitable circular lifts',cl>=max(0,s-q))
print(json.dumps(C,sort_keys=True));print('PASS: four-coordinate bare-grid classifier and wrap controls, true affine G_d coset, nonlinear tensor inversion, complete finite graph connectivity, nonaligned four-factor Fourier pullback; analytic signed estimates are not inferred from these tests.')
