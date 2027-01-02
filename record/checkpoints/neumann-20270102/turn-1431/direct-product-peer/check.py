import numpy as np, math,json,random,itertools
from fractions import Fraction as Q
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
I=((1,0),(0,1)); H=((1,-2),(-2,5))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(A):
 a,b=A[0];c,d=A[1];t=a*d-b*c
 return ((Q(d,t),Q(-b,t)),(Q(-c,t),Q(a,t)))
def power(A,n):
 if n<0:return power(inv(A),-n)
 B=I
 while n:
  if n&1:B=mm(B,A)
  n//=2;A=mm(A,A)
 return B
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def norm(x):return max(float(min(a%1,(-a)%1)) for a in x)
rng=random.Random(4311); lam=3+2*math.sqrt(2)
# Genuine anti-grid translation and locality in both opposing traversals.
for h in [23,34,41,60,101,142]:
 A=add(power(H,h),I); invA=inv(A)
 centers=list(range(4,h-4,9))
 labels=[(rng.randrange(-5,6),rng.randrange(-5,6)) for _ in centers]
 shifts=[mv(mm(power(H,-u),invA),x) for u,x in zip(centers,labels)]
 total=tuple(sum(x[i] for x in shifts) for i in range(2))
 check(all(x.denominator==1 for x in mv(A,total)),'actual anti-root shift')
 for t in range(h):
  v=mv(power(H,t),total);opp=mv(power(H,t+h),total)
  check(all((v[i]+opp[i]).denominator==1 for i in range(2)),'opposing shift')
  parts=[norm(mv(power(H,t),s)) for s in shifts]
  dist=[min((t-u)%h,(u-t)%h) for u in centers]
  check(norm(v)<=sum(parts)+1e-14,'geometric local shift')
  for x,k in zip(parts,dist):check(x<=50*lam**(-k)+1e-25,'single pulse envelope')
 # Uniform root translation exact group kernel.
 check(all((x%1)==0 for x in mv(A,total)),'closure')
# Conditional finite-menu product inequality exact in synthetic distinct arrays.
for k in range(1,7):
 own=[[(Q(i+1,19)*(Q(j+1,9)) + Q(1,77)) for j in range(3)] for i in range(k)]
 rates=[sum(row)/len(row) for row in own]
 expected=Q(0)
 for choices in itertools.product(range(3),repeat=k):
  majors=[own[i][j] for i,j in enumerate(choices)]
  scores=[x*Q(1+sum(choices)%2,2) for x in majors]
  expected+=math.prod(scores)/3**k
 check(expected<=math.prod(rates),'local multiplication before averaging')
# Exact mesh crossing count with wrap and nearly aligned boundaries; no independence.
for q in range(3,34):
 for b in [Q(0),Q(1,5),Q(3,7)]:
  for shift in [-Q(1,100),Q(1,7),Q(0),Q(2,5)]:
   def crossed(x):
    delta=shift;d=(b-x)%1 if delta>=0 else (x-b)%1
    return d<=abs(delta)
   num=sum(crossed(Q(i,q)) for i in range(q))
   check(num<=q*abs(shift)+2,'true circle cut count')
# Any ancilla decomposition uses same pulse variable: Minkowski+Cauchy.
nr=np.random.default_rng(882)
for k in [1,2,5,11]:
 for d in [2,3,7]:
  for cnt in [3,9]:
   # Matrix coefficients with arbitrary shared labels, finite exact numerical check of the key inequality.
   X=nr.normal(size=(k,d))+1j*nr.normal(size=(k,d));Y=nr.normal(size=(k,d))+1j*nr.normal(size=(k,d))
   X/=np.linalg.norm(X);Y/=np.linalg.norm(Y)
   U=[]
   for j in range(cnt):
    z=nr.normal(size=(d,d))+1j*nr.normal(size=(d,d));u,_=np.linalg.qr(z);U.append(u)
   cols=np.array([[np.vdot(Y[i],u@X[i]) for u in U] for i in range(k)])
   val=np.linalg.norm(cols.sum(axis=0))/math.sqrt(cnt)
   rhs=sum(np.linalg.norm(row)/math.sqrt(cnt) for row in cols)
   check(val<=rhs+1e-12,'ancilla shared-label Minkowski')
# Pin-preserving expurgation by polar factor with arbitrary reference overlap.
for D in [9,20,50]:
 for k in [2,4,7]:
  if k>=D:continue
  for _ in range(30):
   G=nr.normal(size=(D,k))+1j*nr.normal(size=(D,k));G/=np.linalg.norm(G,axis=0)
   g0=np.eye(D)[:,0];projected=G.copy();projected[0,:]=0
   gram=projected.conj().T@projected
   U,s,V=np.linalg.svd(projected,full_matrices=False);O=U@V
   check(np.linalg.norm(O.conj().T@O-np.eye(k))<1e-10,'polar orthogonality')
   check(np.linalg.norm(O[0,:])<1e-10,'reference pin orthogonal')
   check(np.linalg.norm(O-projected,'fro')**2<=np.linalg.norm(gram-np.eye(k),'fro')**2+1e-10,'Gram polar distance')
   errors=1-np.abs(np.sum(O.conj()*G,axis=0))**2
   check(np.all(errors<=np.sum(np.abs(O-G)**2,axis=0)+1e-10),'decoding error')
# Collision probability vs code atoms, deliberately noninjective labels.
labels=[0,0,1,2,2,2,3];B=max(labels.count(x)/len(labels) for x in labels)
check(B>=3/7,'atom bound cannot assume injection')
# Resolution count on one/eight actual translated q meshes (bounded examples).
for q in range(3,60):
 for w in [Q(1,8),Q(1,13),Q(1,2*q),Q(3,7*q)]:
  for offset in [Q(0),Q(1,8*q),Q(3,8*q)]:
   n=sum(min((Q(j,q)+offset)%1,(-Q(j,q)-offset)%1)<=w for j in range(q))
   check(n<=2*q*w+2,'one-dimensional exact mesh packing')
# Local geometric packet exponent: q w=e^z, radius polynomial R, block span S=κz.
for z in [80,160,320,640]:
 for k in [.01,.03,.07]:
  check(math.log(3)+z/3+(k*z/2)*math.log(lam)<z,'radius budget in all resolutions')
print(json.dumps({'status':'PASS','checks':C},sort_keys=True))
