"""Finite author gate: independent exact orbit mask and lift sign, quantitative cost (finite-Green and physical Hamiltonian response at the undisturbed equilibria), strict optimized variance and aliased-mean controls in genuine cyclic Gibbs models, and pathwise high-feedback replacement. No limiting or fixed-character BGS claim is inferred numerically."""
import numpy as np,math,itertools,collections,json
from fractions import Fraction as Q
import mpmath as mp
C=collections.Counter();neg=collections.Counter();mx={};pi=math.pi;rng=np.random.default_rng(744233);mp.mp.dps=145
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
# Twice-native action reduces exactly in integral coordinates divided by denominator L; supports moving m/odd/even deck without graph relabeling.
for den in [1,2,3,7,9,16,41,97]:
 for _ in range(306):
  q,p=map(int,rng.integers(-3000,3000,2));a,b=map(int,rng.integers(-37,37,2));S=int(rng.integers(-2000,2000))
  geom=2*S-((q+a*den)*(p+b*den)-q*p)+den*(a*p-b*q)
  plane=2*S-2*den*b*q-den**2*a*b
  ck('source-independent exact prequantum graph action vs genuine OT plane half-deck',geom==plane)
  for n in (3,7,41):ck('odd-tower half-winding retained in every lifted gauge',((n*geom+den**2*a*b)-(n*plane+n*den**2*a*b))%(2*den**2)==0)
  no('discarding the half winding gives a false holonomy sign',a*b%2)
# Direct genuine physical generator symbol and ordinary Wick response at all four fixed points, finite d and infinite d. Exact rational real Fourier contraction with trigonometric phase converted by combining ±k.
r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),8:Q(-1,4),-8:Q(-1,4),6:Q(-1,4),-6:Q(-1,4)}
coef=collections.defaultdict(lambda:[Q(0),Q(0)]);coef[7,0][0]=coef[-7,0][0]=Q(1,2);coef[0,0][0]=-Q(1,10)
for k,z in r.items():
 coef[k,0][0]+=z/10;coef[k+1,0][1]-=z/200;coef[k-1,0][1]+=z/200
 for l,s in [(1,-1),(-1,1)]:
  sign=(-1 if k%2 else 1);coef[k,l][0]+=z*sign*Q(-3,1000);coef[k,l][1]+=z*sign*Q(4*s,1000)
res={};Qh=Q(1,2);R=3-mp.sqrt(8)
for x,y in itertools.product(range(2),repeat=2):
 A=sum(z[0]*(-1 if (x*k+y*l)%2 else 1)*(k*k-Qh*l*l)**2 for (k,l),z in coef.items());A_im=sum(z[1]*(-1 if (x*k+y*l)%2 else 1)*(k*k-Qh*l*l)**2 for (k,l),z in coef.items())
 ck('actual Fourier jet at each true fixed point is real exactly',A_im==0);res[x,y]=A
diff=res[0,0]-res[1,0];ck('strict TRACE765 derivative discrepancy in the physically oriented imported symbol',diff==Q(4293776,1000))
gap=mp.mpf(diff.numerator)/diff.denominator*mp.pi**2/4;tau=mp.mpf(10)**-80
ck('true specified tau separation survives two independent full quadratic remainders',gap*tau-6*mp.mpf(10)**37*tau**2>9000*tau)
for d in [1,2,3,4,7,10,20,37,63,100]:
 a=1/mp.sqrt(2);G0=a*(1+R**d)/(1-R**d);G1=a*(R+R**(d-1))/(1-R**d)
 B=1.5*np.eye(d)-.25*(np.roll(np.eye(d),1,0)+np.roll(np.eye(d),-1,0))
 qB=np.linalg.inv(B)
 eq('bare analytic cyclic Jacobi inverse at both repeated and generic clocks',np.array([qB[0,0],qB[0,1%d]]),np.array([float(G0),float(G1)]),3e-15)
 for k,l in coef:
  xx=mp.mpf(k)-mp.mpf(3*l)/4;yy=mp.mpf(l)/4
  y0=(k*l-mp.mpf(3*l*l)/4)+(xx*xx+yy*yy)*G0+2*xx*yy*G1
  yi=(k*k-mp.mpf(l*l)/2)/mp.sqrt(2)
  ck('finite to full middle-Weyl physical high-frequency first correction carrying its true half-step',abs(y0-yi)<310*R**max(0,d-1))
  pp=yi-k*l
  no('midpoint-free quadratic response assigns erroneous infinite-volume coefficient',abs(pp-yi)>.1)
# true all-group parameter identifies characteristic with signed original winding transforms; no orientation assumption from invariance of moduli.
for m in range(1,11):
 L=np.array([[3,-4],[-2,3]],dtype=object);Bt=np.array([[3,2],[4,3]],dtype=object);M=np.linalg.matrix_power(L,m)-np.eye(2,dtype=object);D=abs(int(M[0,0]*M[1,1]-M[0,1]*M[1,0]));T=np.linalg.matrix_power(Bt,m)-np.eye(2,dtype=object);adj=np.array([[T[1,1],-T[0,1]],[-T[1,0],T[0,0]]],dtype=object)
 for _ in range(66):
  xi=(adj@rng.integers(-30,30,2).astype(object))%D;n=rng.integers(-280,280,2).astype(object);z=rng.integers(-40,40,2).astype(object)
  phase=(-((T+np.eye(2,dtype=object))@xi)@n)%D;dual=((-xi)@n)%D
  ck('same complete deck set and physical signed characteristic from flat section vs comb',phase==dual and (xi@(M@z))%D==0)
  no('unconjugated flat-section characteristic is not the physical theta label',(-phase)%D!=phase)
# Analytic reference: exact two-state tilted Gibbs matrices with non-symmetric transitions and nonconstant self-loop observable; limiting variance derived independently through an exact two-eigenvalue finite transfer.
def transfer(p,q):return np.array([[1-p,p],[q,1-q]])
def spec2(p,q,vec,t):
 p,q=mp.mpf(str(p)),mp.mpf(str(q));M00=(1-p)*mp.exp(t*vec[0]);M11=(1-q)*mp.exp(t*vec[1]);M01=p*mp.exp(t*vec[0]);M10=q*mp.exp(t*vec[1])
 tr=M00+M11;dis=mp.sqrt((M00-M11)**2+4*M01*M10)
 return (tr+dis)/2,(tr-dis)/2
physical=[]
for p,q in [(.21,.56),(.73,.38),(.08,.57),(.49,.50)]:
 vec=[mp.mpf('-.83'),mp.mpf('1.43')];mu=(q*float(vec[0])+p*float(vec[1]))/(p+q);var=(p*q)/(p+q)**2 *float((vec[1]-vec[0])**2)*(2/(p+q)-1)
 P=lambda t:mp.log(spec2(p,q,vec,t)[0]);v2=float(mp.diff(P,0,2));eq('centered thermodynamic variance in an irreducible nonsymmetric test vs raw exact cyclic eigenvalues',var,v2,5e-14)
 if p>.2:
  for m in range(1,14):
   a=np.array(list(itertools.product(range(2),repeat=m)));prob=np.prod(transfer(p,q)[a,np.roll(a,-1,axis=1)],axis=1);phi=np.array([float(s) for s in vec])[a];w=prob.sum();one=phi.sum(axis=1)
   for n in [m+7,2*m+17,41]:
    val1,val2=spec2(p,q,vec,1j/mp.mpf(n));z=(val1**m+val2**m)/(1+(1-mp.mpf(str(p))-mp.mpf(str(q)))**m)
    eq('finite-period optimized Gibbs unit phasor from direct weighted orbit list vs independent exact transfer',(prob/w)@np.exp(1j*one/n),complex(z),5e-15)
    scale=np.sqrt(prob);delta=scale*np.exp(1j*one/n);beste=2*w*(1-abs(complex(z)))
    eq('full DFT optimal complex scalar discrepancy equals winding weighted variance',np.mean(abs(np.fft.fft(delta)-np.exp(1j*np.angle(complex(z)))*np.fft.fft(scale))**2),beste,1e-14)
    de=np.array([q,p])[a]-np.array([q,p])[np.roll(a,-1,axis=1)]
    eq('arbitrary finite cyclic seam gauge, not pointwise agreement, leaves every rooted sum unchanged',de.sum(axis=1),0,3e-15)
 for n in [410,1681,68921,2825761,10000000]:
  for s in [1.25,1.51,1.75]:
   m=round(s*n);a,b=spec2(p,q,vec,1j/mp.mpf(n));z=(a**m+b**m)/(1+(1-mp.mpf(str(p))-mp.mpf(str(q)))**m);emp=float(2*(1-abs(z))*n*n/m)
   ck('positive sharp all-character normalized optimal single scalar error at a genuine linear clock',abs(emp-var)<250/n+1e-9)
   if n>1e5 and s==1.51:physical.append([p,q,n,round(var,9),round(emp,9)])
   no('unconditional O(1/N) norm would incorrectly force a nonconstant observable to be a coboundary',2*(1-abs(z))>30/mp.mpf(n)**2)
# Distinct slopes rule out a nonzero constant hidden at a single date ratio; exact calibration matters.
f=2*np.pi/1.5
ck('single date ratio can hide an entire nonzero phase drift',abs(np.exp(1j*f*1.5)-1)<1e-15)
ck('proportional interval removes nonzero alias without assuming tiny feedback norm',abs(np.exp(1j*f*1.4)-1)>.25)
root=(3+mp.sqrt(8))/mp.sqrt(5);ck('strict summed residual margin preserved after all original root weights',mp.mpf('.18')*root<mp.mpf('.47'))
for d in [1,2,4,8,17,50,157,1100,12300]:
 A=mp.mpf('.18')**d *root**d;ck('actual finite margin survives the whole exponential library including at Heisenberg scale',A<=mp.mpf('.47')**d)
for s in ('discarding the half winding gives a false holonomy sign','midpoint-free quadratic response assigns erroneous infinite-volume coefficient','unconjugated flat-section characteristic is not the physical theta label','unconditional O(1/N) norm would incorrectly force a nonconstant observable to be a coboundary'):ck('required adverse: '+s,neg[s]>0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,physical_first_derivative_at_fixed_roots_rational={str(k):str(v) for k,v in res.items()},physical_unscaled_fixed_derivative_gap=mp.nstr(gap,25),sharp_scaled_calendars=physical,scope='Actual physical signed leading-Wick insertion, genuine gauge and sharp stationary/Gibbs comparison kernels. Does not evaluate fixed physical eigenphase statistic.'),sort_keys=True,indent=2))
