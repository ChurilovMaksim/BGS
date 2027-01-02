import numpy as np, math,json,itertools
from fractions import Fraction as Q
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
rng=np.random.default_rng(11611)
def local_wick(Cov,g1,g2,T,V,u):
 # Diagonal local edge derivatives, including nearest-neighbor Green correlation.
 diag=np.diag(Cov)
 out=u+.5*g2*diag+.5*g1*(Cov@g1)+2j*math.pi/24*V*3*diag**2
 # Wick(a,b,b,b)=3 C_ab C_bb.
 out+=2j*math.pi/6*g1*(Cov@(3*T*diag))
 # Wick(a,a,a,b,b,b)=9 C_aa C_bb C_ab+6 C_ab³.
 cross=9*diag[:,None]*diag[None,:]*Cov+6*Cov**3
 out+=(2j*math.pi)**2/72*T*(cross@T)
 return out
# Finite cyclic Green vs same bi-infinite periodic coefficients; edge-anchored values.
for d in [12,16,24,32,48]:
 diag=2.2+rng.random(d)*.15; e=.12+rng.random(d)*.08
 g1=rng.normal(size=d)*.1;g2=rng.normal(size=d)*.04;T=rng.normal(size=d)*.05;V=rng.normal(size=d)*.03; u=1j*rng.normal(size=d)*.04
 B=np.diag(diag)
 for i in range(d):
  j=(i+1)%d;B[i,j]-=e[i];B[j,i]-=e[i]
 finite=-1j*np.linalg.inv(B)/(2*math.pi)
 f=local_wick(finite,g1,g2,T,V,u)
 mult=7;D=d*mult;BB=np.diag(np.tile(diag,mult))
 for i in range(D-1):BB[i,i+1]=BB[i+1,i]=-e[i%d]
 infinite=-1j*np.linalg.inv(BB)/(2*math.pi)
 g=local_wick(infinite,np.tile(g1,mult),np.tile(g2,mult),np.tile(T,mult),np.tile(V,mult),np.tile(u,mult))[3*d:4*d]
 check(np.max(abs(f.real))<1e-12 and np.max(abs(g.real))<1e-12,'pure imaginary finite/infinite')
 check(np.max(abs(f-g))<.1*2**(-d/3),'periodic Green Wick locality')
 # Exact repeated periodic sums and inverse-row geometric tail.
 for i in range(d):
  dist=np.minimum(abs(np.arange(d)-i),d-abs(np.arange(d)-i))
  for K in range(1,d//2):
   check(np.sum(abs(finite[i,dist>=K]))<.5*.3**K+1e-15,'finite inverse row tail')
# Genuine finite winding quotient and dual Parseval, small periods with all compatible characters.
L=((3,-4),(-2,3));I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(A):
 a,b=A[0];c,d=A[1];t=a*d-b*c
 return ((Q(d,t),Q(-b,t)),(Q(-c,t),Q(a,t)))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
P=I
for d in [1,2,3]:
 P=mm(P,L);A=tuple(tuple(P[i][j]-I[i][j] for j in range(2)) for i in range(2));det=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0])
 IA=inv(A);IT=tuple(zip(*IA))
 reps={}; chars=set()
 for n in itertools.product(range(det),repeat=2):
  reps.setdefault(tuple(x%1 for x in mv(IA,n)),n)
  chars.add(tuple(x%1 for x in mv(IT,n)))
 reps=list(reps.values());chars=list(chars)
 check(len(reps)==len(chars)==det,'actual quotient cardinality')
 U=np.exp(2j*np.pi*np.array([[float(c[0]*n[0]+c[1]*n[1]) for n in reps] for c in chars]))
 check(np.linalg.norm(U.conj().T@U/det-np.eye(det))<1e-9,'all true winding characters')
 b=rng.normal(size=det)+1j*rng.normal(size=det)
 check(abs(np.mean(abs(U@b)**2)-np.sum(abs(b)**2))<1e-8,'exact winding Parseval')
# Variance phase replacement needs no signed cancellation before Parseval.
for d in [10,100,1000,3000]:
 weights=rng.random(200);weights/=weights.sum();v=rng.normal(size=200)*math.sqrt(d);N=max(41,d)
 diff=np.sum(weights*abs(np.exp(1j*v/N)-1)**2)
 check(diff<=np.sum(weights*v*v)/N**2+1e-15,'phase variance upper bound')
print(json.dumps({'status':'PASS','checks':C},sort_keys=True))
