"""Finite/replay only, not a proof of infinite-time WKB, mixing or BGS.
Original integer inverse cat, real-half Zak at either parity, fixed-weight full binary
switching Gibbs comparison, time-dependent renewal, finite root subgroup Fourier
budget. Includes independent algebraic/metric controls of bd53b09d."""
import collections,itertools,functools,cmath,json,math,random,sys
from fractions import Fraction as F
import mpmath as mp
mut=sys.argv[1] if len(sys.argv)>1 else ''
C=collections.Counter();rng=random.Random(2438518)
def ck(k,t):
 if not t:raise ArithmeticError(k)
 C[k]+=1
L=((3,-4),(-2,3));S=((3,4),(2,3));I=((1,0),(0,1));M={0:I}
def act(A,w):return tuple(sum(a*b for a,b in zip(row,w)) for row in A)
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
for m in range(1,70):M[m]=mm(L,M[m-1]);M[-m]=mm(S,M[1-m])
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def AM(m):
 (a,b),(c,d)=M[m];return ((a-1,b),(c,d-1))
def inv(A,n):
 (a,b),(c,d)=A;q=a*d-b*c;return F(d*n[0]-b*n[1],q),F(a*n[1]-c*n[0],q)
def inside(v):return all(-F(1,2)<=z<F(1,2) for z in v)
def center(v,rev=False):
 if rev:return tuple(F(1,2)-(F(1,2)-x)%1 for x in v)
 return tuple((F(1,2)+x)%1-F(1,2) for x in v)
mp.mp.dps=100;lam=3+2*mp.sqrt(2);h=1/mp.sqrt(2)
# Manufacture by winding rounding; every accepted predicate uses integer/rational
# original orbit and the *two* neighboring edge tests, not floating eigenvectors.
for m in (13,19,25,37,48,57):
 A=AM(m)
 for l in range(3,m-5,2):
  for ss,su in itertools.product((-1,1),repeat=2):
   cs=mp.mpf(ss)/4;cu=mp.mpf(su)*lam**(-l)/4
   ref=(cs+cu,h*(cs-cu));wstar=act(A,ref);wc=[int(mp.nint(t)) for t in wstar]
   got=None
   for j,k in sorted(itertools.product(range(-5,6),repeat=2),key=lambda q:q[0]**2+q[1]**2):
    v=inv(A,(wc[0]+j,wc[1]+k));fin=act(M[l],v)
    if inside(v) and inside(fin) and not inside(act(S,v)) and not inside(act(L,fin)) and v[0]*ss>0 and fin[0]*su>0:
     got=v;break
   ck('positive lower two-ended annuli have actual period-m inverse-cat roots for all four signed corners',got is not None)
   v=got
   ck('periodic winding closes in both integer coordinates',all(t.denominator==1 for t in sub(act(M[m],v),v)))
   seq=[center(act(M[i],v)) for i in range(-1,l+2)]
   ck('exact m-root realized maximum is positive and has both original failed adjacent carries',
      all(act(L,seq[t+1])==seq[t+2] for t in range(l)) and act(L,seq[0])!=seq[1] and act(L,seq[l+1])!=seq[l+2])
   ck('entire lifted clean calendar uses unrecentered genuine orbit',
      all(act(M[t],v)==seq[t+1] for t in range(l+1)))
# Reversing the observed trajectory must negate the half-open fundamental cube.
for m in (2,3,4,5):
 for i in range(-8,9):
  for j in range(-7,8):
   v=(F(i,2*m),F(j,2*m));old=center(v);new=center(tuple(-a for a in v),mut!='halfopen')
   ck('shore reversal preserves the literal half-open representative at rational ties',new==tuple(-a for a in old))
# Full binary Gibbs with physical-pattern two temperatures: positive weights 3/5,4/5,
# sum squares 1, sum 7/5. Periodic cylinder mass computed by complete enumeration.
for m in range(3,14):
 words=list(itertools.product((0,1),repeat=m));ams=[math.prod(3+t for t in u) for u in words]
 for r in range(5):
  T=1+(m+r)%max(1,m-1);g=m-T
  xslots=rng.sample(range(m),T);yslots=rng.sample(range(m),T)
  tab=collections.Counter()
  for x,a in zip(words,ams):tab[tuple(x[i] for i in xslots)]+=a
  z=0;single=0
  for y,b in zip(words,ams):
   d=tuple(y[j] for j in yslots);pin=tab[d]
   ck('one complete target pins the true weighted mass on the free source dates',pin==7**g*math.prod(3+t for t in d))
   z+=pin*b;single+=b*math.prod(3+t for t in d)
  ck('two-temperature target replaces f by 2f only on the disjoint target calendar',single==25**T*7**g)
  ck('two free strand pressures, not one, after native-pattern matching',
      z==25**T*(7**(g if mut=='pressure' else 2*g)))
# Mesh optimization, explicit exponent bound without a hidden dependence on threshold.
for p in range(3,19):
 m=10**p;logm=math.log(2*m)
 for r in (.57,.62,.75,.9,1):
  u=int(m**r);w=math.ceil((m*u*logm)**(1/3))
  optimal=((m/w)**2*logm+(1+m/u)*w)
  formula=m**(4/3)*u**(-2/3)*logm**(1/3)
  ck('balancing the heavy-cell label and geometric-template terms costs at most fixed constants',1<optimal/formula<4)
  for t in (.23,.61,1.77,3.54):
   z=w*t
   ck('cube-root bin width is constant-factor optimal among both coarser and finer panels',
      optimal<2*((m/z)**2*logm+(1+m/u)*z))
# Build full TRUE G_m and entire dual from independent column images mod det.
def subgroup(gens,Q):
 seen={(0,0)};stack=[(0,0)]
 while stack:
  a=stack.pop()
  for b in gens:
   c=tuple((u+v)%Q for u,v in zip(a,b))
   if c not in seen:seen.add(c);stack.append(c)
 return seen
def mu(n):
 p=2;z=1
 while p*p<=n:
  if n%p:p+=1;continue
  n//=p;z=-z
  if n%p==0:return 0
  p+=1
 return -z if n>1 else z
for m in (2,3,4):
 (a,b),(c,d)=AM(m);den=a*d-b*c;Q=abs(den);sgn=1 if den>0 else -1
 gx=((sgn*d,-sgn*c),(-sgn*b,sgn*a))
 grid=subgroup(gx,Q);dual_raw=((gx[0][0],gx[1][0]),(gx[0][1],gx[1][1]))
 dual={(0,0):(0,0)};st=[(0,0)]
 while st:
  A=st.pop();ch=dual[A]
  for j,b0 in enumerate(dual_raw):
   n=tuple((x+y)%Q for x,y in zip(A,b0))
   if n not in dual:dual[n]=tuple(v+(i==j) for i,v in enumerate(ch));st.append(n)
 ck('entire fixed-root group and its actual torus-character dual share the determinant cardinality',len(dual)==len(grid)==Q)
 div=[d for d in range(1,m+1) if m%d==0]
 subgs={d:[p for p in grid if all(x%Q==0 for x in act(AM(d),p))] for d in div}
 for p in grid:
  P=min(d for d in div if p in subgs[d]);mo=sum((1 if mut=='mobius' else mu(m//d)) for d in div if p in subgs[d])
  ck('divisor Fourier-Mobius selector is exactly the original least-period test',mo==(P==m))
 cs=0;sup=[0 for d in div];tw=[cmath.exp(2j*math.pi*j/Q) for j in range(Q)]
 for a,b in dual.values():
  pch=lambda p:(a*p[0]+b*p[1])%Q
  vals=[sum(tw[pch(p)] for p in subgs[d]) for d in div]
  for j,d in enumerate(div):
   want=len(subgs[d]) if not any(pch(p) for p in subgs[d]) else 0
   ck('Fourier of each actual divisor subgroup is its exact normalized annihilator',abs(vals[j]-want)<1e-8)
   sup[j]+=want
  cs+=abs(sum(mu(m//d)*v for d,v in zip(div,vals)))
 ck('normalized Wiener cost of subgroup is one, primitive indicator no larger than divisor count',
    all(e==Q for e in sup) and cs<=Q*len(div)+1e-7)
# Real-half K-comb. Integral shifts use ordinary b/2 including even K.
def E(x):return cmath.exp(2j*math.pi*float(x%1))
def ang(K,a,b,j):
 half=F(b,2) if mut!='zak' or K%2 else F(b//2)
 return F(a,K)*(j+half)
for K in (4,5,8,9,10,13,16,19,34):
 for a,b,c,d in itertools.product((-2,-1,1,2),repeat=4):
  for j in (0,1,K-1):
   lhs=E(ang(K,a,b,j)+ang(K,c,d,(j+b)%K))
   rhs=E(F(b*c-a*d,2*K)+ang(K,a+c,b+d,j))
   ck('actual finite Zak operators obey full Heisenberg multiplication at both K parities',abs(lhs-rhs)<1e-11)
  for r,s in ((-1,-1),(0,1),(1,0),(1,1)):
   j=K//2
   wrap=(-1)**((a*s+b*r+K*r*s)%2)
   ck('both integer index re-lifts have the correct quadratic deck factor on the true K-comb',
        abs(E(ang(K,a+K*r,b+K*s,j))-wrap*E(ang(K,a,b,j)))<1e-10)
# Datewise WKB discount and actual summable vacuum-return coefficient budget.
for K in (41**2,41**5,41**11,41**20,41**37,41**58):
 eps=.04;B=.91-eps;ep0=.007
 cross=math.log(K)/(2*B+eps);A=B/(2*B+eps)
 main=sum(math.exp(min(math.log(2)+B*j,.5*math.log(K)-eps*j/2)) for j in range(0,math.ceil(cross+150/eps)))
 ck('short leading-kernel sum exponent is strictly below one-half',A<.5 and main<125*K**A)
 ck('two normalized guiding kernels absorb an order-minus-one vacuum excursion',K**(2*A)/K<1)
 for start in range(12):
  fs=[-.879+.009*math.sin(1.37*(i+start))+.006*math.cos(.23*(i+start)) for i in range(130)]
  for j in (1,2,7,23,54,99,130):
   raw=sum(fs[:j])+2*ep0*j
   disc=sum((-v if mut!='discount' else v)-eps for v in fs[:j])
   ck('time-dependent Jacobian cancels locally for every contiguous chronology',
      abs(raw+disc+(eps-2*ep0)*j)<6e-12)
   ck('genuine .4^j nonvacuum tail remains summable after the trajectory-dependent discount',
      math.exp(j*math.log(.4)+disc)<1)
# Independent bd53: true inverse-cat prequantum deck/inverse and transported odd sign
# using the symmetric primitive α_x(w)=(p w_q-q w_p)/2 on the universal cover.
def alpha(x,w):return (x[1]*w[0]-x[0]*w[1])/2
def deck(n,x,K):return K*(alpha(n,x)+F(n[0]*n[1],2))
def xlin(A,n,x):return add(act(A,x),n)
def invn(A,n):return tuple(-t for t in act(A,n))
def spair(x,y):return alpha(x,y)
for K in (5,8,9):
 for e in (-3,-2,-1,1,2,3):
  B=M[e];IB=M[-e]
  for _ in range(33):
   x=tuple(F(rng.randint(-13,15),17) for j in range(2));n=tuple(rng.randint(-3,4) for j in range(2));r=tuple(rng.randint(-4,3) for j in range(2))
   q=xlin(B,n,x);ni=invn(IB,n)
   ck('true odd-level prequantum affine inverse on the torus (both full line-bundle lifts)',
      (deck(n,act(B,x),K)+deck(ni,act(IB,q),K))%1==0)
   ck('quadratic signed lattice character is genuine, including odd mixed deck jumps',
      (deck(r,x,K)+deck(n,add(x,r),K)-deck(add(n,r),x,K))%1==0)
# Independent finite symbolic Baker check of a nonconstant half-Jacobian: R_e is
# affine on cylinder with derivative reciprocal product of its symbol widths.
# Arbitrary local reward v tests genuine two-sided imaginary coboundary separately.
for m in (7,11,14,17,23,29):
 w=rng.choices(range(2),k=m);p=lambda j:w[j%m]
 for e in range(1,m//2+1):
  z=lambda j:p(j if j<0 else j+e)
  def reward(t,j):return 13*t(j-3)+8*t(j-1)*t(j+1)-9*t(j)*t(j+3)+t(j+2)
  def dur(t,j,d):return sum(reward(t,i) for i in range(j,j+d)) if d>0 else -sum(reward(t,i) for i in range(j+d,j))
  def D(old,cross,t,slip):
   return sum(reward(cross,j+t)-reward(old,j+t) for j in range(-2*m,0))+sum(reward(cross,j+t)-reward(old,j+t+slip) for j in range(2*m))-dur(old,t,slip)
  for j in range(-4,5):
   ck('corrected imaginary local branch defect is unchanged after moving the time cut and negated after the true inverse',
       D(p,z,j,e)==D(p,z,0,e)==-D(z,p,j,-e))
  widths=[F(3,7),F(4,7)];width=math.prod(widths[p(j)] for j in range(e))
  beg=F(0);end=F(1)
  for j in range(e):
   if p(j):beg+=widths[0]*(end-beg)
   else:end=beg+widths[0]*(end-beg)
  jac=F(1,end-beg);half2=(width if mut=='jacobian' else 1/width)
  ck('nonconstant physical-type branch area Jacobian is exp(+2D_e f), not the inverse',
      jac==half2 and jac>1)
print(json.dumps({'total':sum(C.values()),'groups':dict(C)},sort_keys=True,indent=2))
