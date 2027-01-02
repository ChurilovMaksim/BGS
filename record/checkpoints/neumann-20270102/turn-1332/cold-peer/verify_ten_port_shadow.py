"""Fresh numerical and rational controls of the literal finite ten-port veto; no enormous physical matrix is instantiated."""
from fractions import Fraction as F
import numpy as np, math, hashlib,json
from pathlib import Path
from collections import Counter
cnt=Counter();adv=Counter();rng=np.random.default_rng(12810)
def ck(k,t,n=1):
 if not bool(np.all(t)):raise ArithmeticError(k)
 cnt[k]+=int(n)
def eq(k,t,u):
 z,w=np.broadcast_arrays(t,u);ck(k,(z==w).all(),z.size)
def near(k,t,u):
 z,w=np.broadcast_arrays(t,u);ck(k,np.max(abs(z-w))<2e-8,z.size)
def wit(k,t):
 if bool(t):adv[k]+=1
def pin(p,s):ck("exact input SHA",hashlib.sha256(Path(p).read_bytes()).hexdigest().startswith(s))
pin('jan2-cold-selection/tower-shadow/native_cold_ten_port_shadow_veto_on_literal_41_tower.md','60cd30107d2916dd91b1937af9ce35d953409d066453a54b53d423a4979f2cc6');pin('jan2-cold-selection/input/native_n33_independent_geometric_sign.md','d458987e');pin('jan2-cold-selection/input/physical_native_41_n33_common_diagonal_certificate.md','db199602')
D=F(41,5);P=41*D;K=4096;R=10;epsilon=F(1,8);A=F(5,2);b=F(2,5);top=b+epsilon;tol=F(1,200);delta=.005;dt=F(1,25)
ck("unrounded old shift includes all four moving labels",(D*F(45,100))**2*D*F('.056467')<(2*F('3.14')*b)**2)
c=1/P;ck("sine union log proof rational",sum(F('10.44')**i/math.factorial(i) for i in range(26))>34001)
h2=2*(top+tol)+2*A/3;up=(2*(top+tol)+A)+dt*h2/(2*(1-dt/3))+F('10.44')/(K*dt);ck("DPP reference upper guard",up<F('3.68'))
los=[];towers=[]
for n in range(11,34):
 N=41**n; T=5*N//41
 old=T//41;multi=T//41**2;eq("actual old grid count",P*old,N);eq("old deeper capped population exactly one in 41",41*multi,old)
 base=16*old+8*multi;lose=120 if n==33 else 0
 for r in range(11):
  budget=F('.000898')/(4*epsilon)+F('.01614') if n==33 else F('.001')
  low=F(base-lose,old)-r-budget/(A*c);ck("all literal levels all ranks precise bound",low-up>F('.10'));los.append(low)
 ck("circumference covers the scan length",K*P+P+2*(top+A)<N)
 # Full geometric census incl one singleton and five deepest phases, not all five old sites treated as the same index.
 count=sum(8*(T//(41**a)) for a in range(n))+1;eq("bare full multiplicity N",count,N);towers.append([n,str(old)])
eq("K=4096 scan requires both endpoints",P/F(34000,1)/2<tol,True)
def tent(t,aa=float(top)):return np.clip(1.-np.maximum(abs(t)-aa,0.)/float(A),0.,1.)
# Real circular interlacing under genuine dense arbitrary W−I of rank r, not a row-by-row amplitude assumption.
for n in (16,31,53):
 for r in (1,3,7,10):
  a=np.sort(rng.random(n));x=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r));V,_=np.linalg.qr(x);s=np.exp(2j*np.pi*rng.random(r))-1
  unit=np.eye(n)+(V*s)@V.conj().T;near("true unitary",unit@unit.conj().T,np.eye(n));eq("exact numerical port rank",np.sum(np.linalg.svd(unit-np.eye(n),compute_uv=False)>1e-10),r)
  U=unit*np.exp(2j*np.pi*a)[None,:];bph=np.mod(np.angle(np.linalg.eigvals(U))/(2*np.pi),1)
  # All complementary half-open intervals through a difference of two circular counting staircases.
  e=np.r_[a,bph];sg=np.r_[np.ones(n),-np.ones(n)];t=np.argsort(e);d=np.r_[0,np.cumsum(sg[t])];ck("complete all oriented circular arc counts",max(d)-min(d)<=r,(2*n)*(2*n))
  for pos in np.linspace(0,1,39):
   dd=lambda x:(x-pos+.5)%1-.5
   ta=tent(n*dd(a)).sum();tb=tent(n*dd(bph)).sum();ck("true rank tension on individual triangular window",tb>=ta-r-1e-9);ck("true cap after applying interval deficit",min(24,tb)>=min(24,ta)-r-1e-9)
# Genuine rank-one matrix with many disjoint-cell losses aggregating to >1: interlacing realized by cyclic shift U, W is a single coordinate phase kick.
n=32;a=2*np.pi*np.arange(n)/n;U=np.roll(np.eye(n,dtype=complex),1,axis=0);W=np.ones(n,dtype=complex);W[0]=-1;new=np.mod(np.angle(np.linalg.eigvals(W[:,None]*U)),2*np.pi)
near("cyclic rank-one interlace",np.sort(new),np.arange(n)*2*np.pi/n+np.pi/n)
ck("disconnected-rank bound genuinely contradicted",n>1 and all(np.min(abs((new-xx+np.pi)%(2*np.pi)-np.pi))>.04 for xx in a))
# Worst-case selected-label inequality after TWO costs and nonzero initial shift, and envelope at the boundary of the closed scan.
for av in np.r_[np.linspace(0,4,91),.125,.25]:
 for bv in np.linspace(0,2,33):
  for sign in (-1,1):
   u=sign*float(b)+av+bv
   ck("deduct motion including nonzero base and absolute displacements",tent(u)+1e-12>=1-(av*av/(4*float(epsilon))+bv)/float(A))
   wit("omitting old shift would overstate the floor",tent(u)+1e-6<1-(av*av/(4*.25)+bv)/float(A))
grid=np.linspace(0,float(P),34001);windows=np.arange(-4,4,.07)
for s in np.r_[0.,float(P),rng.random(40)*float(P)]:
 e=grid[round(s*34000/float(P))]
 ck("pointwise union envelope incl both endpoints",np.all(tent(windows)<=tent(windows+s-e,float(top+tol))+1e-12),len(windows))
wit("removing square integral reserve kills claimed margin",(2*(top+tol)+A)+dt*F('3.56')/(2*(1-dt/3))+F('10.44')/(K*dt)>min(los)-F('.1'))
# Generating-function step checked (not assumed independence of cells) on actual finite cyclic Fourier projection DPP via marginal determinant expression.
for n in (17,31,53):
 x=np.arange(n);e=np.exp(2j*np.pi*x[:,None]*np.arange(n//3)[None,:]/n)/np.sqrt(n);dpp=e@e.conj().T
 for t in (.04,.3,.9):
  a=rng.random(n);b=np.expm1(t*a);base=math.exp(sum(b)*((n//3)/n));exact=np.linalg.det(np.eye(e.shape[1])+e.conj().T@(b[:,None]*e)).real
  ck("correlated determinantal mgf dominated by positive Poisson cap",1<=exact<=base+1e-8)
  for size in (2,3,4):
   for j in range(80):
    id=rng.choice(n,size,False);z=np.linalg.det(dpp[np.ix_(id,id)]).real;ck("factorial Gram determinant independent of dot product correlation",0<=z+1e-14 and z<=((n//3)/n)**size+1e-12)
for k in ["omitting old shift would overstate the floor","removing square integral reserve kills claimed margin"]:ck("required adverse "+k,adv[k]>0)
print(json.dumps({"total":sum(cnt.values()),"checks":dict(cnt),"negative_controls":dict(adv),"rational_lower":str(min(los)),"rational_upper":str(up),"strict_margin":float(min(los)-up),"scope":"Literal finite guards and region counts, independent generic genuine low-rank perturbations and finite determinantal examples; the native unfolded physical transport numbers come from the specified d458 and db199602 sources, not a dense N=41^33 diagonalization."},indent=2,sort_keys=True))
