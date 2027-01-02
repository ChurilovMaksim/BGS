"""New numerical adversarial peer of 1243d214. Physical four roots and two true off-axis period-two cycles; calibrated face transforms and chronological matrix."""
from fractions import Fraction as Q
import collections,math,cmath,json
import numpy as np
from scipy.special import sici
import mpmath as mp
mp.mp.dps=260;C=collections.Counter();neg=collections.Counter();peak={};rng=np.random.default_rng(10851)
def ck(s,t,n=1):
 if not t: raise ValueError(s)
 C[s]+=int(n)
def eq(s,a,b,e):
 ar,br=np.broadcast_arrays(a,b);z=float(np.max(abs(ar-br)));peak[s]=max(peak.get(s,0),z);ck(s,z<e,ar.size)
def no(s,t):
 if t:neg[s]+=1
pi=mp.pi;tau=mp.mpf('1e-80');L=mp.matrix([[3,-4],[-2,3]]);H=mp.log(3+2*mp.sqrt(2));ll=mp.exp(H);Q0=1/(1-1/ll);aU=float(Q0*mp.sqrt(mp.mpf(3)/2)/2);bS=float(Q0/mp.sqrt(3));l0=float(ll)
def high(z):
 t=z[0,0]+z[1,1]
 return (t+mp.sqrt(t*t-4))/2
def ztrue(x,p):
 # x = cos(2pi q), p = y in quarters; Hessian in units pi²/125, evaluated at this genuine kick endpoint.
 cc=[mp.mpf(1),0,-1,0][p];ss=[0,mp.mpf(1),0,-1][p]
 rr=49*x*(1+x)-(1-x)*x;RR=-49*x*(1-x)+(1+x)*x;c=500*(-49*x+mp.mpf(rr)/10)+RR*(-3*cc+4*ss)
 return mp.matrix([[1,0],[tau*pi*c/250,1]])*L,int(c)
def prox(k,a,b,prec='1e-196'):
 return abs(a-b)<mp.mpf(prec)*max(abs(a),abs(b),1)
# Differently rooted two-cycles, actual short monodromies and normalized (not arbitrary) one-step unstable gauges.
rootl=[];digits=[]
for x in [1,-1]:
 for p in (0,2):
  T,c=ztrue(x,p);u=high(T);rootl.append(u);digits.append(c);ck('exact physical one-step determinant',prox('det',mp.det(T),1))
 for p in (1,3):
  B,c=ztrue(x,3*p%4);D,cc=ztrue(x,p);P=D*B;R=high(P);v=mp.matrix([P[0,1],R-P[0,0]]);v/=mp.norm(v)
  f=B*v;rho=mp.norm(f);f/=rho;rr=mp.norm(D*f);ck('genuine residue-cyclic unit-unstable product',prox('d2 product',rho*rr,R))
  for t in range(1,36):
   q,i=divmod(t,2);T=(B if i else mp.eye(2))*P**q;u=mp.norm(T*v)
   ck('chronological true period-two remainder R_i, not pre-averaged',prox('d2',R**q*(rho if i else 1),u))
   no('replacing residual gauge by R_d^{i/d} misses true period-two multiplier',i and abs(rho/mp.sqrt(R)-1)>mp.mpf('1e-83'))
ck('four exact original Hessian order',digits==[-19606,-19594,24306,24894])
XY=np.array([[0,0],[0,.5],[.5,0],[.5,.5]]);lm=np.array([[3,-4],[-2,3]],int);D=(XY@(lm-np.eye(2)).T).astype(int);sigma=D[:,0]*XY[:,1]-D[:,1]*XY[:,0];bare=(D[:,0]*D[:,1]+sigma)/2%1
eq('original odd-comb lifted action residues',bare,[0,.5,.75,.75],1e-14)
# Reintegrate true bilinear face, including hard signed-interval positions, via exact analytic 2D divided-difference Ci/Si vs Gauss over each face.
qg,wg=np.polynomial.legendre.leggauss(72)
def ix(L,R):
 return ((R-L)*qg+R+L)/2,(R-L)*wg/2
def rects(j):
 return ([[-aU+j[0],-aU/l0+j[1]],[aU/l0+j[2],aU+j[3]]],
         [[-bS+j[4],-bS/l0+j[5]],[bS/l0+j[6],bS+j[7]]])
def calc(v,xy,rate,e=1):
 if v==0:return sum(r-l for l,r in xy[0])*sum(r-l for l,r in xy[1])
 k=2*np.pi*(1-1/rate)*v*e;Z=0j
 def P(a,b):
  si,ci=sici(k*a*b)
  return (ci+1j*si)/(1j*k)
 for x,X in xy[0]:
  for y,Y in xy[1]:Z+=P(X,Y)-P(X,y)-P(x,Y)+P(x,y)
 return Z
def gau(v,xy,rate,eps=0,l=0):
 z=0j;k=2*np.pi*v
 for a,b in xy[0]:
  u,uw=ix(a,b);u=u[:,None]
  for c,d in xy[1]:
   w,ww=ix(c,d);X=u*w;area=(1-1/rate)*X+eps*l*(1-rate**-2)*X**2/4
   amp=np.sqrt((1+eps*l*X/rate)*(1+eps*l*X))
   z+=np.sum(amp*np.exp(1j*k*area)*uw[:,None]*ww)
 return z
xy=rects([0]*8);j0=calc(0,xy,l0);ck('bare normalization in true fixed chart reference',1.41<j0<1.42)
for pp in range(13):
 rs=rects(rng.uniform(-.02,.02,8))
 for v in (.031,.123,.55,2.7,5.1,13.,31.,53.,92.4,197.,1e4,1e6):
  z=calc(v,rs,l0);ck('double hard edge high-frequency bound including asymmetric endpoints',abs(z)*v*v<60)
  if v<54:eq('bilinear Fourier integral 2D quadrature versus mixed primitive',z,gau(v,rs,l0),2e-11)
  if v>5:no('dropping hard boundary cancellation loses entire high-frequency branch',abs(z)<.03*j0)
  no('symmetric-only real face formula fails on generic true-shaped asymmetric stress',abs(z.imag)>1e-3)
 # Nonflat but exact chart covariance a(lw,b/r)=a(lw/r,b). Compare the true area and half-Jacobian before the asymptotic replacement.
 for N in (251,1051,2971):
  for t in range(max(1,math.ceil(math.log(N)/2/math.log(l0))),math.floor(2*math.log(N)/math.log(l0))+1):
   l=l0**-t;v=N*l
   if v>53:continue
   z=gau(v,rs,l0,.55,l);b0=calc(v,rs,l0);ck('nonflat period-one two-endpoint comparison with v*l correction',abs(z-b0)<3*(1+v)*l**.99);ck('actual-covariance hard-face gain tested before comparison',abs(z)<40*((1+v)**-1.99+N**-.99))
# A one-sided displacement on BOTH coordinates is needed to stress the tiny asymmetric imaginary cross term after two independent sign sums.
asym=rects([.075]*8)
for vv in (.8,1.3,1.9,2.4,4.1):
 zz=calc(vv,asym,l0);eq('separately displaced hard signs independent 2D face check',zz,gau(vv,asym,l0),2e-10)
 no('symmetric-only real face formula fails on generic true-shaped asymmetric stress',abs(zz.imag)>.001)
# Exact exponents of all claimed l1 errors and independently actual clock sums (vary d/residue on abstract genuine fixed-root factors).
for q in range(17,177):
 N=mp.mpf(41)**q
 rates=[rootl[0],rootl[3]]
 for period in (1,2,7):
  h0=mp.log(rates[q%2]);ells=[h0+mp.mpf('0.000002')*mp.sin(2*pi*j/period) for j in range(period)]
  lo=int(mp.ceil(mp.log(N)/(2*H)));hi=int(mp.floor(2*mp.log(N)/H));vals=[mp.exp(mp.log(N)-sum(ells)*(t//period)-sum(ells[:t%period])) for t in range(lo,hi+1)]
  u=float(max(mp.log(v)/mp.log(N) for v in vals));ck('v input true half-log entrance bound',u<.501)
  # retain unscaled sums as mp values to avoid overflow in growing calendars
  e=mp.mpf(0);W=mp.mpf(0)
  for v in vals:
   if v<=N**mp.mpf('.25'): e+=v*((1+v)*(v/N)**mp.mpf('.99')+(1+mp.log(N))/N)
   else:e+=v*((1+v)**mp.mpf('-1.99')+N**mp.mpf('-.99')+mp.log(N)/N)+1/v
   W+=min(v,1/v)
  ck('independent discrete two-sided geometric l1 error budget',e<45*N**mp.mpf('-.24') and W<4,len(vals))
ck('exact low/high powers strictly beat .24',Q(99,100)-Q(299,400)>Q(24,100) and Q(99,400)>Q(24,100) and Q(99,100)-Q(501,1000)>Q(24,100))
lo=Q(141,100)**2*(1-Q(96,100)**2/2)/(Q(584,100)**5);ck('strict m² lower with split signs',lo>Q(15,100000) and Q(25,16)*lo>Q(23,100000))
# Original exact sign locking (physical actions, not free phases) at realistic levels before asymptotic root selection.
for n in range(1,111):
 N=41**n
 with mp.workdps(420):
  phases=[mp.exp(-2*mp.j*mp.pi*(N%4)*mp.mpf(x)+mp.j*mp.mpf(N)*mp.mpf('1e-80')*val) for x,val in zip(bare,[mp.mpf('.9')]*2+[mp.mpf('-1.1')]*2)]
 ck('actual equilibrium deck and exact kick phases on two equal energy lines',prox('A00-A01',phases[0]*mp.conj(phases[1]),-1) and prox('A10-A11',phases[2]*mp.conj(phases[3]),1))
 no('discarding the deck turns destructive into constructive',mp.re(phases[0]*mp.conj(phases[1]))<-.999)
# Actual fixed-τ all 16 entries: interval bounds for off-calendar contributions do NOT require extracting e^{i41^n τ} at enormous n.
nvals=[10**k+i for k in (77,78,79,80,81,82,83,85,89,95) for i in (0,7,987)];bounds=[]
for n in nvals:
 kapp=[];other=[];puls=[]
 for X,rx in enumerate(rootl):
  t=int(mp.ceil(n*mp.log(41)/mp.log(rx)))+1;kv=mp.exp(n*mp.log(41)-t*mp.log(rx));kapp.append(float(kv));puls.append(float(kv)*calc(float(kv),xy,l0)/mp.sqrt(rx))
  # for others, an envelope |vJ| <= C min(v,v^-1) from both sides, with signs arbitrary. Work in logarithms, never approximate huge raw orbital phases.
  rest=sum(mp.exp(-abs(n*mp.log(41)-t*mp.log(ry))) for j,ry in enumerate(rootl) if j!=X)
  other.append(rest)
  if n>=10**83:ck('all four distinct real fixed-root calendars separate from every other actual root',rest<mp.mpf('1e-75'))
  if n>=10**85:ck('four-root separation to 700 decimal orders at full tiny-coupling onset',rest<mp.mpf('1e-700'))
 if n>=10**83:
  pos=mp.re(puls[2]*mp.conj(puls[3]));des=-mp.re(puls[0]*mp.conj(puls[1]));ck('prescribed physical opposite interference per level with all clock weights',des*mp.mpf(25)/16<mp.mpf('-.00023') and pos*mp.mpf(25)/16>mp.mpf('.00023'))
  no('root-splitting is necessary on faster selected fronts, v_abs replacing J fails',max(other)<mp.mpf('.001'))
 bounds.append([str(n),mp.nstr(max(other),6)])
# ℓ1 to entrywise product independent comparison on mixed nonreal d-root profile arrays; no unproved tie cancellation.
for t in range(11,104):
 W=rng.normal(size=t)+1j*rng.normal(size=t);W/=np.sum(abs(W));e=(rng.normal(size=t)+1j*rng.normal(size=t))*.002/t;A=W+e;B=A[:,None]*A.conj()[None,:];V=W[:,None]*W.conj()[None,:]
 ck('two-sided l1 matrix signed product transfer',np.sum(abs(B-V))<=np.sum(abs(e))*(np.sum(abs(A))+np.sum(abs(W)))+2e-14,t*t)
 no('complex transpose without conjugation cannot recover actual Gram',np.linalg.norm(V-W[:,None]*W[None,:])>.005)
for s in ('replacing residual gauge by R_d^{i/d} misses true period-two multiplier','dropping hard boundary cancellation loses entire high-frequency branch','symmetric-only real face formula fails on generic true-shaped asymmetric stress','discarding the deck turns destructive into constructive','root-splitting is necessary on faster selected fronts, v_abs replacing J fails','complex transpose without conjugation cannot recover actual Gram'):ck('required negative '+s,neg[s]>0)
print(json.dumps({'status':'PASS','kernels':C,'total':sum(C.values()),'maximum_errors':peak,'negative_mutation_witnesses':neg,'literal_levels_n_and_largest_other_root_envelope':bounds,'scope':'actual fixed-root and period-two coefficients, explicit calendar/high-frequency and finite kernel checks; no generality in d_N, no entire unmarked calculation'},sort_keys=True,indent=2))
