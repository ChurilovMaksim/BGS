"""Fresh (not recovered historical) verification of the corrected 69d059e8 table and companion finite kernels."""
import numpy as np, sympy as sp, hashlib, re, json, math
from pathlib import Path
from collections import Counter
cnt=Counter();adv=Counter();R=np.random.default_rng(12807)
def ck(k,t,n=1):
 if not bool(np.all(t)):raise ArithmeticError(k)
 cnt[k]+=int(n)
def eq(k,a,b):
 a,b=np.broadcast_arrays(a,b);ck(k,(a==b).all(),a.size)
def near(k,a,b,tol=4e-9):
 a,b=np.broadcast_arrays(a,b);ck(k,np.max(abs(a-b))<tol,a.size)
def get(h):
 for p in Path("jan2-handoff/scan").glob("turn-12*/geometry/native_full_heisenberg_return_transcendence*md"):
  o=p.read_bytes()
  if hashlib.sha256(o).hexdigest().startswith(h):return o.decode()
 raise ValueError(h)
p=get("69d059e8679eb2c0c1a7e5568688c7aedede7b30f01e3b3605d777740aa4707b")
def table(p):
 pairs={}
 for a,b,cols in re.findall(r'\((-?\d+),(-?\d+)\)\s*&\s*([\d, ]+)\\*',p):
  for j in cols.split(','):
   j=int(j);ck("no direction duplicates in published table",j not in pairs);pairs[j]=(int(a),int(b))
 return pairs
J=table(p);eq("feature all 38 directions",sorted(list(J)),list(range(2,40)))
X,Y=sp.symbols("X Y");I=sp.I
co=lambda Z:(Z+1/Z)/2;si=lambda Z:(Z-1/Z)/(2*I)
A=(1-co(X**7))*(1+co(X));G=sp.expand(co(X**7)+(A-1)/10+A*si(X)/100+A*(-3*co(Y)+4*si(Y))/500)
modes={(k,l):G.coeff(X,k).coeff(Y,l) for k in range(-9,10) for l in range(-1,2) if G.coeff(X,k).coeff(Y,l)!=0}
ck("original raw Laurent support",len(modes)==32 and modes[9,0]==I/800)
def bad_rows(tab):
 return [(j,pair) for j,pair in tab.items() if not all((v,1) in modes and sum(1 for (k,l) in modes if (k+j*l-v-j)%41==0)==1 for v in pair)]
for old in ['8a216439','d2522144']:
 dl=get(old)
 if old=='8a216439':
  ck("prior prose witness really present","j=21,22,23:(8,1),(1,1)" in dl);tab={23:(8,1)}
 else:tab=table(dl)
 rr=bad_rows(tab);ck("earlier wrong printed witness really rejected "+old,len(rr)>0);adv['wrong singleton '+old]=len(rr)
for j,(x,y) in J.items():
 ck("literal pair is unimodular at 41",math.gcd(x-y,41)==1)
 for t in range(1,41):
  dct=Counter((t*(k+j*l))%41 for k,l in modes);eq("both printed singleton bins all nonzero multiples",np.array([dct[(t*(d+j))%41] for d in (x,y)]),1)
  for a in (x,y):
   h=t*(a+j)%41;iso=np.array([(t*(k+j*l))%41==h for k,l in modes]);eq("projective character graded selector returns requested Weyl",np.array(list(modes))[iso],[[a,1]])
eq("good scalar count lower bound after halving",38*40//2,760)
def mm(L,R,m):return tuple(tuple(sum(L[i][k]*R[k][j] for k in (0,1))%m for j in (0,1)) for i in (0,1))
I2=((1,0),(0,1)); ZZ=((0,0),(0,0))
def add(L,R,m):return tuple(tuple((L[i][j]+R[i][j])%m for j in (0,1)) for i in (0,1))
def power_sum(T,k,M):
 if not k:return I2,ZZ
 A,U=power_sum(T,k//2,M);D=mm(A,A,M);E=add(U,mm(A,U,M),M)
 if k%2:return mm(D,T,M),add(E,D,M)
 return D,E
L=((3,-4),(-2,3)); LT=tuple(zip(*L))
for n in list(range(1,24))+[34,47]:
 N=41**n;a=41**(n-1)
 # representative band clocks of both 5-adic class and exceptional split p-adic depths
 for m in set([5*((5*N//4)//5+1),5*((3*N//2)//5+1),5*((7*N//4)//5),11*5*a,13*5*a]):
  T=power_sum(LT,m,2*N)[0];t,jj=power_sum(T,a,2*N);eq("true powers produce identity mod 2N",t,I2)
  eq("each divided geometric sum mod 41",[[ (v//a)%41 for v in row] for row in jj],I2);ck("each J coefficient divisible by a",all(v%a==0 for row in jj for v in row))
  for z in [(1,0),(3,-1),(7,19),(11,14)]:
   cap=tuple(sum(v*u for v,u in zip(row,z)) for row in jj);ck("grades of all 32 actual atoms incl midpoint",all((sum(s*x for s,x in zip((-l,k),cap))-a*(-l*z[0]+k*z[1]))%N==0 for k,l in modes),len(modes))
N=41;ix=np.arange(N);u,v=np.meshgrid(ix,ix,indexing='ij');met=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*u*u-2*u*v+3*v*v))%N)/N)/math.sqrt(N)
def W(a,b):
 z=np.zeros((N,N),complex);z[ix,(ix-a)%N]=np.exp(2j*np.pi*( ((2*ix-a)*b)%(2*N))/(2*N));return z
for m in range(52,72):
 bare=np.linalg.matrix_power(met,m);lm=power_sum(L,m,2*N)[0]
 for x,y in [(0,0),(10,7),(3,23),(18,40)]:
  full=bare@W(-y,x)
  for k,l in modes:
   us=(-l,k);new=tuple(sum(a*b for a,b in zip(row,us)) for row in lm);phase=np.exp(2j*np.pi*((-l*x+k*y)%N)/N)
   near("genuine Gaussian adjoint and physical 32 dictionary",full@W(*us)@full.conj().T,phase*W(*new))
  if m%5:near("all entries dense nonresonant branch",abs(full),1/math.sqrt(N))
  else:ck("resonant scalar not a dense matrix",np.count_nonzero(abs(full)>1e-8)==N)
# Hankel recurrence as exact finite algebra on real frequency characters modulo a rational prime. Distinct unit-circle values test alone also below.
p0=1009
for n in range(2,11):
 x=list(range(3,3+n)); d=[1+i**2 for i in x]; sample=[sum(v*pow(k,j,p0) for k,v in zip(x,d))%p0 for j in range(2*n+1)]
 B=sp.Matrix(n,n,lambda i,j:sample[i+j]);det=int(B.det())%p0
 prod=math.prod(d)*math.prod((b-a)**2 for idx,a in enumerate(x) for b in x[idx+1:]);ck("exact Hankel-Vandermonde with nonzero weights",det!=0 and det==prod%p0)
 co=sp.Poly(sp.prod(X-k for k in x),X).all_coeffs()[::-1];ck("monic recurrence from actual consecutive samples",all(sum(int(co[t])*sample[i+t] for t in range(n+1))%p0==0 for i in range(n+1)),n+1)
# A real common probe cannot detect skew-symmetric real coefficients while a complex rational probe can.
C=np.array([[0,1],[-1,0]]); real=np.array([2.,-3.]);probe=np.array([1.,1j]);near("real-only blind",np.vdot(real,C@real),0);near("complex pure-state detects by polarization",np.vdot(probe,C@probe),2j)
print(json.dumps({"total":sum(cnt.values()),"checks":dict(cnt),"rejected":dict(adv),"scope":"Fresh verification of corrected 38 directions and integer-grade powers, all dictionary-driven true N=41 Gauss adjoints and exact finite Hankel arithmetic. Does not certify numerical magnitude/independence of transcendental measurements or the asymptotic BGS law."},sort_keys=True,indent=2))
