"""New controls of 46e78279: actual torus anti-lattice, local windows, finite depolarization, fixed/superlarge calendars."""
import itertools,math,collections,json
from fractions import Fraction as Q
import mpmath as mp
import numpy as np
mp.mp.dps=110;rng=np.random.default_rng(907062);C=collections.Counter();neg=collections.Counter();P={}
def ck(s,t,n=1):
 if not t:raise AssertionError(s)
 C[s]+=int(n)
def eq(s,a,b,e):
 ar,br=np.broadcast_arrays(a,b);z=float(np.max(abs(ar-br)));P[s]=max(P.get(s,0),z);ck(s,z<e,ar.size)
def no(s,t):
 if t:neg[s]+=1
H=np.array([[3,2],[4,3]],dtype=object);hi=np.array([[3,-2],[-4,3]],dtype=object)
def roots(M):
 D=int(M[0,0]*M[1,1]-M[0,1]*M[1,0]);adj=np.array([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]],dtype=int)
 idx={(0,0):0};L=[(0,0)]
 for x in L:
  for w in adj.T:
   v=tuple((w+x)%D)
   if v not in idx:idx[v]=len(L);L.append(v)
 return D,np.array(L),idx,adj
ds=[]
for h in range(1,8):
 M=np.asarray(np.linalg.matrix_power(H,h),dtype=int)+np.eye(2,dtype=int);s=h//2
 if h%2:
  g0,g1=1,5
  for _ in range(s):g0,g1=g1,6*g1-g0
  g=g0;Y=np.linalg.matrix_power(H,s)@(H+np.eye(2,dtype=int));p=8
 else:
  Y=np.linalg.matrix_power(H,s);g=int(np.trace(Y));p=1
 ck('true even and odd anti-mesh exact matrix identity',np.array_equal(M,g*Y),4)
 D,G,idx,adj=roots(M);ep,gp=divmod(D,g*g);ck('correct multiplicity of true full square grids',D==p*g*g and len(G)==D)
 uniq,ct=np.unique(g*G%D,axis=0,return_counts=True);ck('actual physical Bloch offset cosets',len(uniq)==p and np.all(ct==g*g),len(uniq))
 Z=2*np.pi*G/D
 fun=(1+.3*np.cos(Z[:,0]-2*Z[:,1])+.11*np.sin(3*Z[:,0]+Z[:,1]))/1.41;ck('positive bounded conditional mark',fun.min()>=0 and fun.max()<=1,len(G))
 for it in range(19):
  d=rng.integers(-23,24,2);c=int(rng.integers(0,h));v=(np.linalg.matrix_power(hi,c)@adj@d)%D;v=np.array(v,int)
  ck('true shifted pulse remains on anti-grid',np.all((M@v)%D==0))
  v2=(G+v)%D;alpha=rng.integers(0,D,2);sides=np.minimum(D,np.maximum(1,rng.integers(1,D+1,2)));masks=[np.all(((xx-alpha)%D)<sides,axis=1) for xx in (G,v2)]
  u=float(sides.min()/D);e=max(min(t,D-t) for t in v)/D;orig,shift=masks
  ck('translation preserves total number in hard half-open rectangle',int(orig.sum())==int(shift.sum()))
  if not orig.any(): no('smaller-than-grid unsupported window may be empty',True);continue
  loss=np.logical_xor(orig,shift).sum()/orig.sum();Bound=15*(e+1/g)/u
  if g*u>=8:
   ck('explicit relative rectangular counting boundary',loss<=Bound)
   ck('every allowed hard rectangle is occupied at lattice scale',orig.sum()>=p*g*g*sides.prod()/D**2/2)
  diff=abs(fun[orig].mean()-fun[shift].mean());ck('protect conditional mean by symmetric difference directly',diff<=loss+1e-14)
  no('dividing unconditional estimate by shrinking volume incurs large factor',1/np.prod(sides/D)>9)
  if e and loss:no('conditioning is not shift-invariant without boundary term',diff>1e-7)
 ds.append([h,D,g,p])
# Lift pulse arithmetic scales without any h/N assumption. Direct exact formula uses the spectral projector evaluation.
lam=3+2*mp.sqrt(2);Hm=mp.matrix([[3,2],[4,3]]);Pu=(Hm-mp.eye(2)/lam)/(lam-1/lam);Ps=mp.eye(2)-Pu
norm=lambda v:max(abs(z) for z in v)
for h in list(range(5,34))+[140,501,2048,1000001]:
 for j in range(7):
  d=mp.matrix([int(rng.integers(-150,151)),int(rng.integers(-150,151))]);R=max(1,norm(d));qp=Pu*d;qm=Ps*d;a=lam**(-h);Q0=(qm+a*qp)/(1+a)
  if h<70:
   Q1=(Hm**h+mp.eye(2))**-1*d;ck('true inverse anti-periodic lift equals spectral formula',norm(Q0-Q1)<mp.mpf('1e-55')*R)
  for t in (0,1,h//6,h//3,h//2,h//2+1,h-1,h):
   # Real-lift bound by the exact small numerator, not cancellation of two nearly equal doubles.
   Y=(lam**(-t)*qm+lam**(t-h)*qp)/(1+a)
   ck('actual stable/unstable decaying anti-root outside its block',norm(Y)<=5*R*lam**(-min(t,h-t)))
   if t<=h//2 and h<100:
    ck('representative used at first half',norm(Y-Hm**t*Q0)<mp.mpf('1e-55')*R)
  # Difference to stable lift is a times (P_u-P_s)d; evaluate that expression to avoid astronomical floating cancellation.
  dv=a*(qp-qm)/(1+a);ck('stable endpoint comparison includes tail R lambda^-h',norm(dv)<=4*R*a)
# Geometric scale selection in exposed parameters, not just at h proportional to N; huge numbers handled by logs/ints.
for n in [30,500,5000,100000]:
 ln=mp.log(41)*n;p=mp.mpf('1.77');K=mp.mpf(35);A=100;ep=mp.mpf(1)/(10000*K*A)
 for h in [int(mp.ceil(1e6*ln)),10**n if n<=5000 else 10**(n//100),int(mp.ceil(mp.exp(mp.sqrt(n))*1e5))]:
  if h<1e6*ln:continue
  for lw in [mp.mpf(0),mp.log(h),ep*h]:
   J=int(mp.ceil(K*(1+ln+mp.log(2*h)+lw)));ck('one fixed broad pulse count fits at arbitrarily large h',h>A*J)
   a=mp.log(h)+p*ln+(-2*J+2)*mp.log(lam);b=mp.log(h)+p*ln+(5*J+2-h)*mp.log(lam)
   ck('accumulated hR tails pay dimensions',max(a,b)<-10*ln and p*ln+(-2*J+2)*mp.log(lam)+lw < -4*ln)
   ck('even odd group mesh adequate relative to exp-small window',-mp.mpf(h)*mp.log(lam)/2+lw<-4*ln)
# Exact finite quantum covariance channel: actual N-dimensional Weyl pair (all d^2 labels), independent broad occurrences with possible noncommuting transports.
def W(n,j,k):
 U=np.zeros((n,n),complex)
 for u in range(n):U[(u+j)%n,u]=np.exp(2j*np.pi*k*u/n)
 return U
for n in (3,5,7):
 I=np.eye(n);tp=I.flatten()/np.sqrt(n);Delta=tp[:,None]@tp[None,:].conj()
 ws=np.array([W(n,j,k) for j,k in itertools.product(range(n),repeat=2)]);ch=np.mean([np.kron(z,z.conj()) for z in ws],axis=0);eq('exact Weyl conjugation channel on one physical leg',ch,Delta,3e-15)
 w=1/(n+1);S=(1-w)*ch+w*np.eye(n*n);A=np.eye(n*n)
 for r in range(1,7):
  z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(z)[0];A=np.kron(U,U.conj())@S@A;eq('genuine noncommuting intermediate transports yield fixed-power one-leg gap',np.linalg.norm(A-Delta,2),w**r,5e-14)
  st=rng.normal(size=n)+1j*rng.normal(size=n);st/=np.linalg.norm(st);f=ws@st;M=np.einsum('pi,pj->pij',f,f.conj()).reshape(n*n,-1)
  qs=(M.conj()@A@M.T/n**3).real;expected=np.ones_like(qs)/n**4;tv=.5*np.sum(abs(qs-expected));ck('packet barycentre weighted TV, with its n cost',tv<=n*w**r+2e-13)
  eq('trace-one paired frame both marginals exactly',qs.sum(axis=0),expected.sum(axis=0),3e-15);eq('return marginals do not require mutual tape independence',qs.sum(axis=1),expected.sum(axis=1),3e-15)
  no('discarding broad pulses at finite n leaves nontrivial covariance',r<3 and tv>1e-5)
# Independent congruence formula sums on full proportional calendars, larger n by divisor histogram not enumeration over 41^n.
def count(t,a,b):return b//t-(a-1)//t
for n in range(1,66):
 N=41**n;a=5*N//13+1;b=23*N//10
 dens={};zero=count(5*N//41,a,b)
 dens[1]=zero
 for j in range(1,n):dens[41**j]=count(5*N//(41*41**j),a,b)-count(5*N//(41**j),a,b)
 dens[N]=b-a+1-count(5,a,b)
 ck('complete bare conductor class counts without alias',sum(dens.values())==b-a+1 and min(dens.values())>=0)
 if n<=3:
  vals=collections.Counter()
  for i in range(a,b+1):
   k=i;q=N
   if i%5==0:
    q//=41
    while k%41==0 and q>1:q//=41;k//=41
   vals[q]+=1
  ck('exhaustive native classes agree with arithmetic histogram',all(vals[q]==k for q,k in dens.items()),b-a+1)
 for Qcut in [1,41,max(1,41**(n//3)),N]:
  ck('true calendar bare measure tail and square-root log tally',sum(Q(k,q*q) for q,k in dens.items() if q>Qcut)<=Q(30,Qcut) and sum(Q(k,q) for q,k in dens.items())<=30*(n+1))
  ck('true low-conductor count with growing support',sum(k for q,k in dens.items() if q<=Qcut)<=30*Qcut)
for k in ['dividing unconditional estimate by shrinking volume incurs large factor','conditioning is not shift-invariant without boundary term','discarding broad pulses at finite n leaves nontrivial covariance']:ck('required negative '+k,neg[k]>0)
print(json.dumps({'status':'PASS','kernels':C,'total':sum(C.values()),'negative_mutation_witnesses':neg,'maximum_errors':P,'physical_mesh_h_roots_g_offset_count':ds,'scope':'independent geometry/quantum-channel/calendar kernels; no finite direct all-clock trace claimed'},sort_keys=True,indent=2))
