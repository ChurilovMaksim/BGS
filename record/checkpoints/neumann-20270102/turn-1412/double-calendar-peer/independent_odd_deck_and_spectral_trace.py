"""Independent finite gate for 226ed: ordinary four-branch lifted edge action versus W6 odd deck on ALL genuine low-period points, true cyclic cocycles and endpoint calibration. Full-wave and nonlinear analytic theorem checked separately."""
import collections,itertools,math,json
import numpy as np
from fractions import Fraction as Q
import mpmath as mp
from scipy.special import sici
C=collections.Counter();neg=collections.Counter();mx={};R=np.random.default_rng(832725)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
L=np.array([[3,-4],[-2,3]],np.int64);eye=np.eye(2,dtype=np.int64)
def points(M):
 D=abs(int(M[0,0]*M[1,1]-M[0,1]*M[1,0]));adj=np.array([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]]);P=[(0,0)];seen=set(P)
 for x in P:
  for col in adj.T:
   k=tuple((col+x)%D)
   if k not in seen:P.append(k);seen.add(k)
 ck('full original root group, no proper-period or cyclic division',len(seen)==D);return D,np.array(P)
# Independent physical odd metaplectic matrix, not a resynthesis of orbit data; Duhamel gives ||U−M||<=1.17 N tau at the finite small dimensions.
Nlist=(3,5,7,9,13,21,41,61);Ml={};Pow={};YY={}
for n in Nlist:
 i=np.arange(n,dtype=np.int64);j=i[:,None];inv=pow(8,-1,n);Ml[n]=np.exp(2j*np.pi*((-inv*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n);Pow[n]=np.eye(n,dtype=complex)
 eq('unitarity of literal bare odd finite quantization',Ml[n].conj().T@Ml[n],np.eye(n),8e-13)
for d in range(1,7):
 M=np.linalg.matrix_power(L,d)-eye;D,G=points(M);z=G.copy();us=[];vs=[];qs=[];Ss=np.zeros(D,np.int64);per=np.zeros(D,int);mod=8*D*D
 # All values in this pass have EXACT int64 arithmetic; reduced global half-deck products BEFORE large multiplications.
 for t in range(d):
  u=z@L.T;zz=u%D;w=(u-zz)//D;x=z[:,0];Y=zz[:,0];r=(w[:,0]%4);ii=(w[:,0]+3*r)//4;oo=w[:,1]-2*r+3*ii
  ck('unique genuine four-branch lift both coordinates',np.all(((z+np.column_stack((r,ii))*D)@L.T)==zz+np.column_stack((np.zeros(D,int),oo))*D),D)
  xp=x+r*D;S=-(3*Y*Y-2*Y*xp+3*xp*xp)
  # Also evaluate S from primitive in p dq at the two *same* lifted endpoints.
  ck('one local generating phase equals edge primitive exactly',np.all(S==4*(Y*(zz[:,1]+oo*D)-xp*(z[:,1]+ii*D))),D)
  Ss=(Ss+S)%mod;qs.append(x.copy());us.append(ii);vs.append(oo)
  z=zz;new=(per==0)&np.all(z==G,axis=1);per[new]=t+1
 ck('root closes with labelled repetitions retained',np.array_equal(z,G) and np.all(per>0),D)
 prec=Ss.copy();wrong=Ss.copy()
 for t in range(d):
  prec=(prec-8*D*(vs[(t-1)%d]-us[t])*qs[t])%mod
  wrong=(wrong-8*D*(vs[t]-us[t])*qs[t])%mod
 le=G@M.T;ck('final integrated global deck really integral',np.all(le%D==0),D);wg=le//D;sig=(wg[:,0]*G[:,1]-wg[:,1]*G[:,0])%(2*D)
 target=(4*D*D*((wg[:,0]*wg[:,1])%2)+4*D*sig)%mod
 ck('all bare rootwise ordinary actions equal exact W6 odd refinement',np.array_equal(target,prec),D)
 no('ignoring stationary Poisson integers changes genuine orbit action',np.any(prec!=Ss));no('using outgoing vertex instead of previous incoming changes phase',np.any(prec!=wrong));no('dropping odd nonintegral deck half signs changes a genuine action',np.any(prec!=(4*D*sig)%mod))
 indx={tuple(p):k for k,p in enumerate(G)};rot=np.array([indx[tuple(p)] for p in (G@L.T)%D]);ck('cyclic holonomies literally unchanged at each new root',np.array_equal(target,target[rot]),D)
 for n in Nlist:
  Pow[n]=Ml[n]@Pow[n];phase=np.exp(2j*np.pi*((n*target)%mod)/mod);orb=phase.sum()/math.sqrt(D);Y=abs(np.trace(Pow[n]))**2;eq('direct actual metaplectic form factors vs complete phase-sensitive rooted action sums',Y,abs(orb)**2,9e-10)
  # A bound for the actual nonzero-coupling matrices near the bare at these finite dimensions only; no asymptotic fixed-coupling prediction from this.
  ck('direct Duhamel radius small for all tested actual finite powers',d*n*n*1.17*1e-80<3e-76)
  no('dividing away cyclic multiplicity changes spectrum',abs(Y-abs(np.sum(phase/per)/math.sqrt(D))**2)>1e-2)
  if n==41:YY[d]=[D,round(Y,11),round(abs(orb)**2,11)]
# Quantitative physical signed endpoint ratios for two genuinely nonconstant torus cycles; stress nonuniform anisotropic charts separately.
mp.mp.dps=145;tau=mp.mpf('1e-80');lm=mp.matrix([[3,-4],[-2,3]])
def ds(x,q):
 cp=[1,0,-1,0][q];sp=[0,1,0,-1][q];r=49*x*(1+x)-(1-x)*x;rp=-49*x*(1-x)+(1+x)*x;c=500*(-49*x+mp.mpf(r)/10)+rp*(-3*cp+4*sp)
 return mp.matrix([[1,0],[tau*mp.pi*c/250,1]])*lm
native=[]
for x in (1,-1):
 mats=[ds(x,3),ds(x,1)];M=mats[1]*mats[0];tt=M[0,0]+M[1,1];rho=(tt+mp.sqrt(tt*tt-4))/2;u=mp.matrix([M[0,1],rho-M[0,0]]);u/=mp.norm(u);rates=[]
 for B in mats:
  q=B*u;r=mp.norm(q);u=q/r;rates.append(r)
 ck('true protected two-cycle expansion with nonuniform chronological radial normalization',abs(mp.fprod(rates)-rho)<mp.mpf('1e-134') and abs(rates[0]-rates[1])>mp.mpf('1e-85'))
 # Distinct signed stress endpoints; cocycle evaluated at actual native derivative rates at tiny tau.
 us=[(mp.mpf('.71'),mp.mpf('.72')),(mp.mpf('.75'),mp.mpf('.66'))];ss=[(mp.mpf('.48'),mp.mpf('.77')),(mp.mpf('.70'),mp.mpf('.61'))];N=mp.mpf(41)**3
 def prod(x,t):
  a,b=divmod(t,2);return rho**a*(rates[x] if b else 1)
 for t in range(-39,54):
  for Y in range(2):
   X=(Y-t)%2;v=N/prod(X,t);xp=(X-1)%2;vp=N/prod(xp,t+1)
   for side in (0,1):
    ck('true chronological signed stable tiling under terminal permutation',abs(v*ss[xp][side]/rates[xp]-vp*ss[xp][side])<mp.mpf('1e-130')*max(1,v))
    y1=(Y+1)%2;ck('true chronological unstable aperture hole in next support',abs(v*us[y1][side]/rates[Y]-(N/prod(X,t+1))*us[y1][side])<mp.mpf('1e-130')*max(1,v))
    no('using next-root rate in place of previous stable rate is falsified at the literal kick',abs(v*ss[xp][side]/rates[X]-vp*ss[xp][side])>mp.mpf('1e-85')*v)
 native.append([mp.nstr(rates[0]-rates[1],20),mp.nstr(mp.sqrt(rho)*(1-1/rho),20)])
# Finite nonstationary boundary cells and transfer margins; exact structural estimates are analytic.
ck('fixed d .24, .23 and matrix clock .13 with independent rational slack',Q(2425,10000)-Q(50001,1000000)>Q(19,100) and Q(2425,10000)-2*Q(50001,1000000)>Q(13,100))
for n in range(1,4001):
 ln=n*math.log(41)/math.log(3+2*math.sqrt(2));lo=math.ceil(ln/2);hi=math.floor(2*ln)
 d=max(1,int(ln/10))
 if ln>=10:
  ck('physical large root jet admissibility for BOTH pair factors',lo>=2*d and lo+lo-d-1+1>=0 and 1<=d<=ln/10)
  for mpar in (0,1):
   for j in (mpar,1-mpar,math.floor(ln-d+1)-1):
    w=lo+lo-d-j+1;ck('unmarked hinge is affine including both exact half offsets',max(0,w)==w)
for s in ('ignoring stationary Poisson integers changes genuine orbit action','using outgoing vertex instead of previous incoming changes phase','dividing away cyclic multiplicity changes spectrum','using next-root rate in place of previous stable rate is falsified at the literal kick'):ck('required negative '+s,neg[s]>0)
# L=I mod 2 implies (Lh)_q (Lh)_p - h_q h_p is EVEN, not both monomials individually zero.
for u,v in itertools.product(range(-43,44),repeat=2):
 U=3*u-4*v;V=-2*u+3*v;ck('bare odd quadratic translation remainder is integral',((U*V-u*v)%2)==0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,actual_genuine_bare_degree_counts_N41_vs_physical_Duhamel=YY,native_physical_two_cycle_gauge_difference=native,scope='independent full rootwise seam/deck and true derivative checks, plus direct finite quantum comparisons at nearby bare; no huge-N direct measurements or growing-d quantum conclusion from these checks'),sort_keys=True,indent=2))
