from fractions import Fraction as Q
import itertools,random
import mpmath as mp
mp.mp.dps=120
rng=random.Random(310126)
# Exact integral identities, Pell ring and recurrence.
def mm(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def scale(A,n):return tuple(tuple(n*x for x in r) for r in A)
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
L=((3,-4),(-2,3));Li=((3,4),(2,3));R=((1,0),(0,-1));I=((1,0),(0,1))
Lp={0:I}
for i in range(1,7):Lp[i]=mm(Lp[i-1],L);Lp[-i]=mm(Lp[-i+1],Li)
cnt=0;twopiece=0
for a,b,c,d in itertools.product(range(-4,5),repeat=4):
 A=((a,b),(c,d)); C=((2*(a+d),2*(b+2*c)),(b+2*c,2*(a+d))); D=((2*(a-d),2*(2*c-b)),(2*c-b,2*(a-d)))
 assert scale(A,4)==add(C,mm(D,R))
 for P in [C,D]:
  if P!=((0,0),(0,0)):assert det(P)!=0 and mm(P,L)==mm(L,P)
 if det(C) and det(D):twopiece+=1
 for j in range(-6,7):
  assert scale(mm(Lp[j],A),4)==add(mm(C,Lp[j]),mm(mm(D,R),Lp[-j]));cnt+=1
print('PASS exact arbitrary affine split identities',cnt,'two-piece',twopiece)
def mul(x,y):
 a,b=x;c,d=y;return (a*c+2*b*d,a*d+b*c)
p={0:(1,0)}
for i in range(1,51):p[i]=mul(p[i-1],(3,2));p[-i]=mul(p[-i+1],(3,-2))
sol=[]
for a,b in itertools.product(range(-50,51),repeat=2):
 for s,t in itertools.product([-1,1],repeat=2):
  if tuple(s*x+t*y for x,y in zip(p[a],p[b]))==(6,0):sol.append((a,b,s,t))
assert sol==[(-1,1,1,1),(1,-1,1,1)]
print('PASS exact peak recurrence',101**2*4,sol)
# Exact branch algebra with arbitrary active/inactive states, two independent directions.
cnt=0
for q,t in itertools.product([Q(1,100),Q(1,7),Q(1,2),Q(99,100)],[Q(1,100),Q(1,3),Q(1,2),Q(1)]):
 for inactive in [None,-1,0,1]:
  assert sum((1 if e==0 else t/2)*(1 if e==inactive else q) for e in [-1,0,1])<=1+q*t;cnt+=1
print('PASS exact ternary branch bounds',cnt)
# High-precision activity at 4a for arbitrary nonnormalizer; normalize both tails.
lam=3+2*mp.sqrt(2);H=mp.log(lam);delta=mp.mpf('0.0001');D=5
def phase(x):return abs(x-mp.nint(x))
def norm_dates(w):
 m,n=w;a=mp.mpf(m)/2-mp.mpf(n)/(2*mp.sqrt(2));b=-mp.mpf(m)/2-mp.mpf(n)/(2*mp.sqrt(2))
 if a==0 or b==0:return None
 jp=int(mp.ceil(mp.log(8*delta/abs(a))/H));jm=int(mp.floor(mp.log(abs(b)/(8*delta))/H))
 assert 8*delta<=abs(a)*lam**jp<8*delta*lam
 assert 8*delta<=abs(b)*lam**(-jm)<8*delta*lam
 assert abs(a*b)>=mp.mpf(1)/8-mp.mpf('1e-100')
 return a,b,jp,jm
count=0;max_tail=mp.mpf('0')
for _ in range(100):
 w=(rng.randint(-1000,1000),rng.randint(-1000,1000))
 data=norm_dates(w)
 if data is None:continue
 a,b,jp,jm=data
 for orientation in [1,-1]:
  theta=(a*lam**jp if orientation==1 else b*lam**(-jm))
  # any later-fixed partial phase; unknown digits geometrically decay.
  tail=abs(theta)/(lam**D-1);max_tail=max(max_tail,tail)
  assert tail<delta/2
  for _ in range(40):
   offset=mp.mpf(rng.random())
   candidates=[e for e in [-1,0,1] if phase(offset+e*theta)<=delta+tail]
   assert len(candidates)<=1;count+=1
print('PASS 120-digit normalized two-tail active decoder',count,'max tail',mp.nstr(max_tail,8))
