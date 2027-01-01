"""Finite discrete gates; analytic sample propagation and Anosov pressure remain analytic proof inputs."""
import itertools,math,collections,random,json,sys
from fractions import Fraction as F
import mpmath as mp
mut=sys.argv[1] if len(sys.argv)>1 else ''
C=collections.Counter()
def ck(key,x):
 if not x:raise ArithmeticError(key)
 C[key]+=1
def groups(n,E):
 p=list(range(n))
 def f(a):
  while a!=p[a]:p[a]=p[p[a]];a=p[a]
  return a
 for a,b in E:p[f(a)]=f(b)
 D=collections.defaultdict(list)
 for a in range(n):D[f(a)].append(a)
 return D.values()
def arc(m,a,n):return {(a+i)%m for i in range(n)}
def circ(x,m):
 x=x%m;return min(x,m-x)
rnd=random.Random(43712)
for m in range(5,45):
 g=(m+1)//2
 for d in range(1,m):
  for s in set((0,1,m//2-1,m//2,m//2+1,m-1,(m*d+13*d+3)%m)):
   for n,k in [(g,g),(g+1,g),(min(m,g+3),min(m,g+2))]:
    I=arc(m,0,n);J=arc(m,s,k);YY={(t+d)%m for t in J}
    A=len(I&J);B=len(I&YY);L=max(A,B)
    ck('critical relative start separation close to antipodes on BOTH source and target',abs(m/2-circ(s,m))<=A and abs(m/2-circ(s+d,m))<=B)
    ck('small double overlaps force near equal lags without assuming orientation',circ(d,m)<=(A if mut=='one_shore' else A+B))
    ck('both true excess flight lengths bounded by overlap on each shore',max(n-m/2,k-m/2)<=min(A,B))
    E={(t,m+t) for t in I}|{(t,m+(t+d)%m) for t in J}
    G=list(groups(2*m,E));V=collections.Counter(v for e in E for v in e)
    exc=sum(len(cc) for cc in G if len(cc)!=2);D=sum(V[i]==2 for i in range(2*m));Z=sum(V[i]==0 for i in range(2*m))
    ck('critical calendar has exactly A+B degree-two vertices',D==A+B)
    ck('all non-two-vertex component mass is controlled by isolated and doubly used dates',exc<=Z+3*D and Z<=A+B)
    if m<=12:
     z={j:F(3,5)**j+F(4,5)**j for j in range(1,2*m+1)}
     G2=math.prod(z[len(cc)] for cc in G);q=math.prod(z[len(cc)] for cc in G if len(cc)!=2)
     ck('true pressure-zero matched two-vertex arcs have exactly unit benchmark partition',G2==(q*z[1] if mut=='pair_pressure' else q))
for m in range(4,24):
 for k in range(m+1):
  base=k-k*(k-1)//2;rem=(k>0)-base
  ck('Bonferroni hard once union residual vanishes below triple hits',k>=3 or rem==0)
  if k<=2:
   ck('exact-two seam coefficient in hard union is negative not positive',(k>0)==k+(1 if mut=='union_sign' else -1)*(k==2))
 for N in range(1,4):
  mA=max(N,int(.42*m))
  for starts in itertools.combinations(range(m),3):
   A=[arc(m,i,mA) for i in starts];D=sum(map(len,A));cap=sum(len(A[i]&A[j]) for i,j in ((0,1),(0,2),(1,2)))
   ck('sum of temporal pair overlaps dominates total assigned dates minus clock',cap>=D-m)
   if D>m:
    ck('three overbooked starts hence have a geometric overlap',max(len(A[i]&A[j]) for i,j in ((0,1),(0,2),(1,2)))>0)
# Fixed c< -b. Check sum-of-tails convolution vs actual positive envelope; then deliberate wrong moving support.
mp.mp.dps=65;H=mp.log(3+2*mp.sqrt(2));eps=mp.mpf('3e-8');lam=mp.mpf(11)/2;rho=mp.mpf('.4')
for b in range(4,46):
 actual=sum(rho**(i+j)*lam**(-(b-i-j)/2) for i in range(b+1) for j in range(b+1-i))
 bound=lam**(-b/2)/(1-rho*mp.sqrt(lam))**2
 ck('constant numeric convolution needs 0.4*sqrt(5.5) rather than the reciprocal',actual<=bound and rho*mp.sqrt(lam)<1)
 ck('omitting geometric inner tail from a lifted word is a genuine false bound',actual>(lam**(-b/2) if mut!='tail' else bound))
for rr in (mp.mpf('.412'),mp.mpf('.43'),mp.mpf('.5'),mp.mpf('.98')):
 ck('explicit .38 macro word beats native pressure envelope even beneath half',H*(mp.mpf('.5')-rr)+eps/2<mp.mpf('.38')*rr)
 ck('actual higher-order thresholds and guaranteed strict 1/3+1e-8 bound',2*eps/(3*mp.mpf('2.6'))<mp.mpf('1e-8'))
# Discounted Duhamel/renewal, independently enumerating fixed guiding and returning words including empty gaps.
for N in (16,32,64):
 for t in (F(11,10),F(6,5)):
  B=[F(1)]+[(F(2,5))**j for j in range(1,13)]
  E=[F(0)]+[F(1,N)*(F(1,4))**(j-1) for j in range(1,13)]
  c=0;G=[]
  for n in range(13):
   # recursive first-error splitting: leading gap i, first error length j, remaining arbitrary suffix.
   Q=B[n]+sum(B[i]*E[j]*G[n-i-j] for i in range(n) for j in range(1,n-i+1))
   G.append(Q)
   val=sum((t**j)*G[j] for j in range(n+1));b=1/(1-t*F(2,5));ex=F(1,N)*t/(1-t/4)
   ck('discounted physical renewal includes one factor B per error plus its endpoint',val<=b/(1-b*ex))
   if n==1:ck('true one-step correction is not dropped by connected-return bookkeeping',Q==B[1]+(0 if mut=='return' else E[1]))
for lN in (mp.mpf(50),mp.mpf(500),mp.mpf(1000)):
 c=mp.mpf('.86');nu=mp.mpf('.82');D=40;J=40;N=mp.exp(lN);block=int(mp.ceil(D*lN));cut=int(mp.floor(lN/(2*c)))
 hEnd=mp.exp(nu*block)*(mp.sqrt(N)*mp.exp(-c*block)+(1+block)*N**(-J-mp.mpf('.5')))
 ck('fixed order D,J leave actual discounted complete guiding block contractive',hEnd<mp.mpf('1e-12'))
 # Compute geometric sums evaluated stably at block endpoints, not large arrays.
 low=2*mp.expm1(nu*(cut+1))/mp.expm1(nu);tail=mp.sqrt(N)*mp.exp(-(c-nu)*(cut+1))/(1-mp.exp(-(c-nu)))
 s=low+tail+block*(1+block)*mp.exp(nu*block)*N**(-J-mp.mpf('.5'))
 ck('short kernel split saves N^(nu/2c), not a whole-block discount factor',s<100*N**(nu/(2*c)) and nu/(2*c)<mp.mpf('.5'))
 ck('actual nonvacuum .4 inner rate permits near-principal attenuation',(mp.mpf('1.4') if mut=='inner' else rho)*mp.exp(nu)<1)
# The mean f on a nonequilibrium binary example really gives a front strictly above 1/3.
p=mp.log(mp.mpf(7)/5);b=mp.log(mp.mpf(4)/5);crit=p/(p-2*b)
ck('unequal-weight control rule r*=p/(p-2b) not universal 1/3',crit>mp.mpf(1)/3 and crit<(mp.mpf(2)/3))
for j in range(1,100):
 r=mp.mpf(j)/100;ck('thermodynamic overbooking rate changes on the correct side',((1-r)*p+2*r*b<0)==(r>crit))
print(json.dumps(C,sort_keys=True));print('PASS: all-lag two-seam incidence, sign of exactly-two subtotal, true near-zero pressure benchmark, explicit lifted scalar budgets, positive discounted renewal. No claim to machine-verify WKB.')
