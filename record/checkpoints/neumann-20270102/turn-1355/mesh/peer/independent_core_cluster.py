"""Finite peer controls of f99d8a92, exact native negative-closing lattice and chronology after omission of remote tails."""
import math,collections,random,json,itertools
import mpmath as mp
import numpy as np
mp.mp.dps=160;rng=random.Random(8162);ng=np.random.default_rng(8149);C=collections.Counter();neg=collections.Counter();P={};examples=[]
def ck(s,t,n=1):
 if not t:raise AssertionError(s)
 C[s]+=int(n)
def eq(s,a,b,e):
 ar,br=np.broadcast_arrays(a,b);z=float(np.max(abs(ar-br)));P[s]=max(P.get(s,0),z);ck(s,z<e,ar.size)
def no(s,t):
 if t:neg[s]+=1
def mul(A,B):return tuple(A[2*(i//2)]*B[i%2]+A[2*(i//2)+1]*B[2+i%2] for i in range(4))
def powr(A,n):
 I=(1,0,0,1)
 while n:
  if n&1:I=mul(I,A)
  n//=2;A=mul(A,A)
 return I
def mv(A,v):return (A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
H=(3,2,4,3);HI=(3,-2,-4,3);la=3+2*mp.sqrt(2)
for h,J,r in ((35,2,2),(41,2,2),(52,3,2),(61,4,2),(85,4,3),(108,5,3),(125,5,3),(351,7,3),(397,8,4)):
 M=powr(H,h);M=(M[0]+1,M[1],M[2],M[3]+1);D=M[0]*M[3]-M[1]*M[2];adj=(M[3],-M[1],-M[2],M[0]);s=h//2;g=sum(powr(H,s)[::3]) if h%2==0 else 0
 if h%2:
  a,b=1,5
  for i in range(s):a,b=b,6*b-a
  g=a
 ck('true anti-group mesh size',D==(1 if h%2==0 else 8)*g*g)
 cen=lambda a:((a+D//2)%D)-D//2
 centers=[h//2+(4*i-2*r)*J for i in range(r+1)]
 for rep in range(18):
  labels=[(rng.randrange(-5,6),rng.randrange(-5,6)) for k in centers];R=max(1,max(max(map(abs,x)) for x in labels))
  V=[];allmax=0
  for c,d in zip(centers,labels):
   v=mv(powr(HI,c),mv(adj,d));v=tuple(map(cen,v));series=[]
   for n in range(h+1):
    series.append(v);v=tuple(map(cen,mv(H,v)))
   ck('direct integer anti-periodic lift including protected deck seam',series[h]==tuple(-x for x in series[0]));V.append(series)
  v0=tuple(cen(sum(v[0][j] for v in V)) for j in (0,1))
  ck('true clustered input shift lies within proven mesh units',mp.mpf(max(map(abs,v0)))*g/D<=30*(r+1)*R*la**((2*r+1)*J+2))
  for i,(c,arr) in enumerate(zip(centers,V)):
   errs=0
   for t,v in enumerate(arr[:-1]):
    dist=min(abs(t-c),h-abs(t-c));dist2=min(abs(t+1-c),h-abs(t+1-c))
    if dist<J:continue
    nd=mp.mpf(max(map(abs,v)))/D;errs+=nd
    ck('true per-date two-sided off-core geometric envelope',nd<=4*R*la**(-dist))
    if dist>=J and dist2>=J and nd<mp.mpf('.06'):
     ck('short real transports really obey H without integer jump',mv(H,v)==arr[t+1]);allmax+=1
   ck('all nonmain contributions summed per pulse cost NO h',errs<=12*R*la**(-J))
  if rep==0:examples.append([h,r,J,len(str(D)),allmax])
# Actual averaging on individual small cell packets: enumerate by mesh COSets rather than whole group, include boundary atoms and wraps.
def anti1():
 return [(Q,R) for Q in range(8) for R in range(8) if (4*Q+2*R)%8==(4*Q+4*R)%8==0]
orig=anti1();ck('eight actual one-step offset cosets',len(orig)==8)
for h in (47,48,77,78,201,202):
 s=h//2
 if h%2==0:g=sum(powr(H,s)[::3]);cos=[(0,0)]
 else:
  a,b=1,5
  for _ in range(s):a,b=b,6*b-a
  g=a;cos=orig
 G=8*g
 def domain(v0,lens,jitter=(0,0)):
  out=set()
  for a,b in cos:
   low=[(v0[j]+jitter[j]-(a,b)[j]+7)//8 for j in (0,1)]
   high=[(v0[j]+jitter[j]+lens[j]-(a,b)[j]+7)//8 for j in (0,1)]
   out.update((((8*x+a)%G),((8*y+b)%G)) for x in range(low[0],high[0]) for y in range(low[1],high[1]))
  return out
 for j in range(14):
  l1,l2=rng.randrange(11,42),rng.randrange(11,45);v0=(rng.randrange(G-4,G+10),rng.randrange(-14,G));lens=(8*l1+rng.randrange(8),8*l2+rng.randrange(8));delta=(8*rng.randrange(-5,5),8*rng.randrange(-5,5))
  B=domain(v0,lens);B1=domain(v0,lens,delta);ratio=len(B^B1)/len(B);w=min(lens)/8;ck('true smallest permitted packets count polynomially many not ambient grid',len(cos)*l1*l2<=len(B)<=len(cos)*(l1+1)*(l2+1));ck('sharp fractional boundary cost in grid cells',ratio<=5*(max(abs(x) for x in delta)/8+1)/w);ck('true window shift preserves cardinality including wraps',len(B1)==len(B))
  if len(B^B1):no('singleton or exactly invariant conditioning false',True)
# Noncommuting full chronology with real long inactive arcs, exact anti pairing and axis choice; finite abstract stress model, not an actual torus simulation.
pa=np.array([[0,1],[1,0]],complex);pb=np.array([[0,-1j],[1j,0]],complex);I=np.eye(2);invlam=float(1/la)
def rot(x,A):return np.cos(x)*I+1j*np.sin(x)*A
for h in (57,79,149,401,899):
 J=4;r=2;centers=[h//2+(4*i-2*r)*J for i in range(r+1)]
 for rep in range(4):
  prod=[];delta_sum=0
  for leg in (1,-1):
   full=I.copy();cut=I.copy();skip=I.copy()
   for t in range(h):
    E=rot(.36*np.sin(.27*t+1.1*rep),pa)@rot(.3*np.cos(.17*t+.1),pb);yf=[];yq=[]
    for i,c in enumerate(centers):
     dist=min(abs(t-c),h-abs(t-c));q=leg*np.sin(.31*(i+rep)+.68)*(invlam**dist);yf.append(q);yq.append(q if dist<J else 0)
     if dist>=J:delta_sum+=abs(q)
    def step(v):
     z=E.copy()
     for j,x in enumerate(v):z=rot(x,pa if j%2==0 else pb)@z
     return z
    full=step(yf)@full;cut=step(yq)@cut
    if any(yq):skip=step(yq)@skip
   prod.append((full,cut,skip))
  F=prod[1][0]@prod[0][0];M=prod[1][1]@prod[0][1];S=prod[1][2]@prod[0][2]
  ck('leg-correlated genuine chronological matrix telescope bound no factor h',np.linalg.norm(F-M,2)<=delta_sum+2e-13 and delta_sum<20*(r+1)*invlam**J)
  no('discarding unpulsed background is NOT proper factorization',abs(abs(np.trace(F))**2-abs(np.trace(S))**2)>.12)
  eq('opposite legs preserve true swap trace',np.trace(np.kron(prod[0][0],prod[1][0])@np.eye(4)[[0,2,1,3]]),np.trace(F),2e-13)
for key in ['singleton or exactly invariant conditioning false','discarding unpulsed background is NOT proper factorization']:ck('required negative '+key,neg[key]>0)
print(json.dumps({'status':'PASS','kernels':C,'total':sum(C.values()),'negative_mutation_witnesses':neg,'maximum_errors':P,'genuine_group_h_r_J_digits_of_D_nonmain_edge_checks':examples,'scope':'true integer anti-torus lifts plus independent noncommuting telescope stress; no exact single Bloch pin inferred'},indent=2,sort_keys=True))
