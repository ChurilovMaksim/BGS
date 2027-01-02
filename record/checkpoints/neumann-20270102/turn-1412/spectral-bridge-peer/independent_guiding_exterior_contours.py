"""Finite peer controls for 0c3b4d90: genuine finite guiding Weyls; noncommuting projected real-control supertrace, exterior minor sums, reflected parity and both Cauchy radii, sharp logarithmic budgets. Finite packet matrices below explicitly stress models."""
import math,cmath,itertools,collections,json
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import expm
from numpy.linalg import norm
C=collections.Counter();neg=collections.Counter();mx={};R=np.random.default_rng(90755)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
lam=3+math.sqrt(8);rho=1/lam;H=math.log(lam);aa=(H+1e-5)/2;theta=.4
def bare(n):
 i=np.arange(n);j=i[:,None];return np.exp(2j*np.pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
def weyl(n,k,l):
 W=np.zeros((n,n),complex);q=np.arange(n);W[q,(q+l)%n]=(-1)**(k*l)*np.exp(2j*np.pi*k*(2*q+l)/(2*n));return W
def ham(n):
 z=np.array([(-3+4j)/5]);q=np.arange(n)/n
 def rr(q):return (1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
 f=np.cos(14*np.pi*q)+rr(q)/10+rr(q)*np.sin(2*np.pi*q)/100-.1;A=np.diag(f).astype(complex);ii=np.arange(n)
 A[ii,(ii+1)%n]+=rr(q+.5+.5/n)*z.conj()/200;A[ii,(ii-1)%n]+=rr(q+.5-.5/n)*z/200;return A
def matwedge(A,j):
 seq=list(itertools.combinations(range(len(A)),j));return np.array([[np.linalg.det(A[np.ix_(x,y)]) if j else 1.0 for y in seq] for x in seq])
# The actual central K_t M is used as a single unitary even when the stress strength makes it far from M. The tiny fixed coupling is also included on manageable finite N (where it is invisible to double precision).
for n in (3,5,7,9,13):
 M=bare(n);A=ham(n);eq('ordinary genuine finite half-shifts hermitian',A,A.conj().T,2e-14)
 wm=[weyl(n,k,l) for k,l in itertools.product(range(n),repeat=2)]
 for t in (1e-80,.14):
  U=expm(1j*n*t*A)@M;eq('actual finite guiding unitary: factor not charged as small',U.conj().T@U,np.eye(n),3e-14)
  if t>.001:no('central unitary cannot be treated as infinitesimal at visible physical phase',norm(U-M,2)>.12)
  for d in (1,2,3,5):
   W=np.linalg.matrix_power(U,d);coeff=np.array([np.vdot(w,W)/n for w in wm]);eq('complete raw Weyl Parseval reproduces unnormalized trace with exact N only at zero',coeff[0]*n,np.trace(W),2e-13)
   eq('complete true finite guiding field Parseval in normalized Hilbert norm',np.sum(abs(coeff)**2),np.linalg.norm(W,'fro')**2/n,1e-13)
   no('unmultiplying the zero coordinate loses a physical ordinary trace',abs(coeff[0]-np.trace(W))>.4)
# Genuine noncommuting guiding cosine/sine axes, exact finite real-control decomposition of bounded paths; Gaussian/hyperbolic sequence and fibre tangent are stress models.
for n in (3,5,7):
 M=bare(n);K=expm(.27j*n*ham(n));H1=weyl(n,1,1);H2=weyl(n,0,1);H3=weyl(n,1,0)
 labels=[(H1+H1.conj().T)/2,(H2-H2.conj().T)/(2j),(H3+H3.conj().T)/2]
 pro=[];ev=[]
 for hh in labels:
  v,U=np.linalg.eigh(hh);pro.append([u[:,None]@u[:,None].conj().T for u in U.T]);ev.append(v)
 out=np.zeros((n,n),complex);miss=out.copy()
 for inds in itertools.product(range(n),repeat=3):
  B=np.eye(2);V=np.eye(3);guid=np.eye(n,dtype=complex);ext=[np.eye(math.comb(3,j)) for j in range(4)]
  for i,s in enumerate(inds):
   b=ev[i][s]
   # Distinct signed real scalar-controlled hyperbolic/vertical fragments; geometric scalar traces are computed separately from the exterior minors.
   J=np.array([[lam,.012*(i+1)*b],[0,rho]])@np.array([[1,0],[.008*b,1]])
   U=np.diag([rho,rho**2,rho**3])+(.008*b)*np.array([[0,1,-1],[-1,0,.4],[0,-.8,0]])
   B=J@B;V=U@V
   ext=[matwedge(U,j)@x for j,x in enumerate(ext)];guid=(K@pro[i][s]@M)@guid
  ly=(np.trace(B)+np.sqrt(np.trace(B)**2-4))/2;d0=np.linalg.det(np.eye(3)-V)
  alg=sum((-1)**j*np.trace(x) for j,x in enumerate(ext));eq('noncommuting chronological compound matrix determinant cancellation',alg,d0,3e-14)
  for j,x in enumerate(ext):eq('all exterior chronological lifts before scalar trace',x,matwedge(V,j),4e-14)
  raw=(1-1/ly)**-1/d0;fil=sum((-1)**(j+h)*np.trace(x)/ly**h for j,x in enumerate(ext) for h in [0,1]);eq('full finite alternating scalar correction equals exactly one per projected real-control path',raw*fil,1,9e-14)
  out+=raw*fil*guid;miss+=raw*alg*guid
  if len(inds)>1:no('removing inverse expanding line leaves a genuine uncompensated Gaussian factor',abs(raw*alg-1)>.0005)
 eq('partial supertrace collapses noncommuting spectral projectors in chronological order',out,np.linalg.matrix_power(K@M,3),4e-13)
 no('matrix output changes if omitting the spectral line in all paths',norm(miss-out,2)>.001)
# Quantitative circle deformation and real-parameter parity under two-sided HS partial trace on nonnormal packet models. Array axes [guide,trans].
def ptr(A,n,k):return np.trace(A.reshape((n,k,n,k)),axis1=1,axis2=3)
def QQ(A,r):
 n=len(A);I=np.eye(n);out=0*A
 for j in range(72):
  z=r*np.exp(2j*np.pi*(j+.21)/72);out+=z*np.linalg.solve(z*I-A,I)/72
 return out
for n in (3,5,7):
 k=4;M=bare(n);K=expm(.29j*n*ham(n));U=K@M;T=np.diag([1,-1,1,-1]);P=np.kron(np.eye(n),T);S=np.eye(k);S[0,2]=.87;S[1,3]=-1.54;D=S@np.diag(rho**np.arange(k))@np.linalg.inv(S)
 wg=[weyl(n,0,1),weyl(n,1,1),weyl(n,2,-1)]
 vs=[R.normal(size=(k,k)) for i in range(3)]
 for q in range(3):vs[q]=(vs[q]+(-1)**q*T@vs[q]@T)/2
 for sector in (False,True):
  bare0=np.kron(U,D)*(rho if sector else 1)
  def Op(z):return bare0+.006*sum(z**i*np.kron(wg[i],vs[i]) for i in range(3))
  E=Op(0);Q0=QQ(E,.4)
  eq('old and new contours enclose the same perturbed operator spectral projection',Q0,QQ(E,.5),1e-11);eq('Cauchy inner-sector idempotent',Q0@Q0,Q0,1e-11)
  ck('all nontrivial twists are fully inside, trivial twist retains all N genuine centre multiplicities',abs(np.trace(Q0)-(n*k if sector else (k-1)*n))<1e-9)
  lo=.09
  if not sector:no('circle cannot be moved below the first bare stable return just because spectrum is stable',abs(np.trace(Q0)-np.trace(QQ(E,lo)))>.85)
  for z in (.03,.07,.15):
   ep=Op(z);em=Op(-z);eq('real parity exact on whole finite nonnormal step',P@ep@P,em,1e-12);Qp=QQ(ep,.4);Qm=QQ(em,.4)
   for d in range(2,15):
    inner=np.linalg.matrix_power(ep,d)@Qp;par=np.linalg.matrix_power(em,d)@Qm
    eq('transverse partial trace eliminates first order odd coefficient only after conjugation',ptr(inner,n,k),ptr(par,n,k),2e-12)
    base=ptr(np.linalg.matrix_power(E,d)@Q0,n,k);ck('real-parameter second-order and inner geometric bound together',norm(ptr(inner,n,k)-base,2)<20*z*z*.4**d+2e-12)
    if not sector:no('applying inner geometric bound to whole operator fails',d>4 and norm(np.linalg.matrix_power(ep,d),2)>.7 and norm(inner,2)<.01)
# Independent arithmetic for all three thresholds; factor e^{ad} is indispensable AFTER squaring the trace.
ratio=theta*np.exp(aa+.02);ck('summability gained only below entropic boundary',ratio<.986 and .5*np.exp(aa+.02)>1)
for n in [19,28,51,95,141,328,809,2251,3001,7001]:
 logn=n*np.log(41);l=logn/H
 for d in [1,2,max(1,int(.04*l)),int(.1*l)]:
  if d<1 or d>.1*l:continue
  for r in [math.ceil(l/8),math.ceil(l/3),round(1.7*l),round(45*l)]:
   for s in [math.ceil(l/8),math.ceil(l/3),round(2*l),round(99*l)]:
    oo=s-d;B=max(0,d+r)+max(d,oo);EE=r+s-d
    # logarithm base lambda for positive Gram error after multiplier N²; coefficient ranges arbitrary fixed.
    P=-EE+2e-7*B+1e-5*d;ck('actual hard positive remainder using B* even where s<2d',P<-.1499*l)
    ck('no fake relation s>=2d in the widened wedge',r+s-d-.1*l+1>0 and s>d)
    no('blindly using B*=r+s fails in the extended exterior',B!=r+s)
 for c in (.25,.1,.036):
  if c>.1:no('extending bridge to larger d breaks the threshold flag domain',l/8<l*c)
ck('new per-root field gain vs two root masses retains power margin',Q(99999,100000)/8-Q(1,100)-2*Q(50001,10**6)>Q(13,1000))
for s in ('central unitary cannot be treated as infinitesimal at visible physical phase','unmultiplying the zero coordinate loses a physical ordinary trace','removing inverse expanding line leaves a genuine uncompensated Gaussian factor','matrix output changes if omitting the spectral line in all paths','circle cannot be moved below the first bare stable return just because spectrum is stable','applying inner geometric bound to whole operator fails','blindly using B*=r+s fails in the extended exterior','extending bridge to larger d breaks the threshold flag domain'):ck('required adverse '+s,neg[s]>0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,weighted_entropy_ratio=ratio,scope='primary-source contour/supertrace audit separately; actual finite guiding matrices plus labelled finite scalar/twisted stress, not a simulation of infinite packet space or the full cold observable'),indent=2,sort_keys=True))
