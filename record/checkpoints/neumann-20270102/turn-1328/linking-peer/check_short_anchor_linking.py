"""Independent exact short-return lattice and deliberately complex marks. Synthetic weights test the transfer algebra; no W6 pressure is re-estimated numerically."""
import math,cmath,random,json,itertools
from collections import Counter
import numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=random.Random(9668193);C=Counter();adv=set();samples=[]
def ck(x,m):
 if not x:raise ArithmeticError(m)
 C[m]+=1
def mul(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def act(A,w):return (A[0]*w[0]+A[1]*w[1],A[2]*w[0]+A[3]*w[1])
def area(a,b):return a[0]*b[1]-a[1]*b[0]
I=(1,0,0,1);L=(3,-4,-2,3);A=I;u0=0;u=1
for t in range(1,18):
 A=mul(mul(A,L),L);E=(A[0]-1,A[1],A[2],A[3]-1);det=area((E[0],E[1]),(E[2],E[3]));adj=(E[3],-E[1],-E[2],E[0]);Q=8*u;G=Q*Q//2
 ck(det==-G,'native even clock group by determinant')
 ck(math.gcd(*E)==Q//2 and G//math.gcd(*E)==Q,'actual Smith invariants')
 def mult(x,y):return area(act(adj,x),y)%G
 for _ in range(205):
  x=tuple(rng.randint(-193,155) for i in range(2));y=tuple(rng.randint(-77,132) for i in range(2));z=tuple(rng.randint(-89,211) for i in range(2));v=act(E,z)
  ck((mult(x,y)-mult(y,x))%G==0,'topological linking is symmetric mod Z, not antisymmetric')
  ck((mult(tuple(a+b for a,b in zip(x,v)),y)-mult(x,y))%G==0,'first lift representative independent')
  ck((mult(x,tuple(a+b for a,b in zip(y,v)))-mult(x,y))%G==0,'other closed loop representative independent')
  ck((mult(x,tuple(a+b for a,b in zip(y,z)))-mult(x,y)-mult(x,z))%G==0,'real second additive torsion character')
  ck((mult(act(L,x),act(L,y))-mult(x,y))%G==0,'reroot acts isometrically on both anchor classes')
  NN=41**rng.randint(1,9);j=rng.randint(1,1550);e=math.gcd(Q,NN);q=Q//e
  ck(math.gcd(j*NN,Q)==e*math.gcd(j,q),'tame and wild gcd separated correctly')
  ck(math.gcd(j*NN,Q//2)*math.gcd(j*NN,Q)<=(e*math.gcd(j,q))**2,'full two-factor radical independent of twist')
  ck(e<=41*max(1,2*t/5),'actual fixed tower diagonal conductor polynomial in short time')
 for n in (1,3,7):
  N=41**n;e=math.gcd(N,Q);q=Q//e
  ck(math.gcd(N,Q//2)*e==e**2,'N-radical-square, possible even second factor kept')
  for K in (11,73,340,1501):
   s=sum(math.gcd(j,q)/j for j in range(1,K+1));divcount=1;rr=q;pp=2
   while pp*pp<=rr:
    w=0
    while rr%pp==0:w+=1;rr//=pp
    divcount*=w+1;pp=3 if pp==2 else pp+2
   if rr>1:divcount*=2
   ck(s<=divcount*(1+math.log(K))+1e-10,'harmonic divisor-bound including resonance multiples')
 if t<=2:
  pts=np.array([(2*a,b) for a,b in itertools.product(range(Q//2),range(Q))],dtype=np.int64)
  vals=pts@np.array([[E[0],E[2]],[E[1],E[3]]],dtype=np.int64)
  ck(np.max(abs(vals%Q))==0,'all actual embedded anchors close under L^(2t)')
  Y=vals//Q;P=(pts[:,0,None]*Y[None,:,1]-pts[:,1,None]*Y[None,:,0])%Q
  ck(np.max((P-P.T)%Q)==0,'complete short-anchor linking matrix symmetric')
  ck(len({tuple(z) for z in P.tolist()})==G,'perfect pairing on physical anchor label group')
  for N in (41,41**3):
   for j in (1,2,3,4,5,7,Q//2,Q,Q+1):
    r=math.gcd(j*N,Q)*math.gcd(j*N,Q//2);K=np.exp(2j*np.pi*((j*(N%Q)*P)%Q)/Q)
    for i in range(0,G,max(1,G//12)):
     gk=K@K[i].conj()
     x_diff=pts-pts[i];truth=np.array([all((j*N*int(v))%Q==0 for v in x) for x in x_diff])
     ck(np.sum(truth)==r and np.max(abs(gk-truth*G))<1e-9,'every inner kernel row on sampled full actual character grid')
    if t==1:ck(abs(np.linalg.svd(K,compute_uv=False)[0]-math.sqrt(G*r))<1e-10,'full singular norm equals true radical block size')
    if j==Q and math.sqrt(G*r)>math.sqrt(G):adv.add('ignore exact resonant jN radicals')
   alpha=np.array([(math.sqrt(2)*((i+1)%17)+math.pi*int(p[0])/(3+G))%1 for i,p in enumerate(pts)])
   beta=np.array([(math.sqrt(3)*((2*i+1)%19)-math.pi*int(p[1])/(7+G))%1 for i,p in enumerate(pts)])
   c=np.array([((i+3)**2%19+1)/(20*G**.5)*cmath.exp(2j*math.pi*((i*i+3*i)%41)/41) for i in range(G)])
   a=np.array([cmath.exp(2j*math.pi*((5*i)%13)/13) for i in range(G)])*c; b=np.array([cmath.exp(2j*math.pi*((7*i)%17)/17) for i in range(G)])*c.conj()
   phase=((N%Q)*P/Q+alpha[:,None]+beta[None,:])%1;var=sum(abs(a))*sum(abs(b));M2=sum(abs(c)**2);Lhs=[]
   for j in (1,2,3,5,11,15,32):
    v=abs(a@(np.exp(2j*np.pi*j*phase)@b));r=math.gcd(j*N,Q)*math.gcd(j*N,Q//2);Lhs.append(v)
    ck(v<=M2*math.sqrt(G*r)+1e-8,'complex separate rows, arbitrary irrational offsets, true L2 contraction')
   af=lambda a: [(1,np.maximum(a.real,0)),(-1,np.maximum(-a.real,0)),(1j,np.maximum(a.imag,0)),(-1j,np.maximum(-a.imag,0))]
   for left,right in ((.1,.4),(.7,.74),(.99,1.),(.5,.501)):
    mask=((phase>=left)&(phase<right));weights=(a[:,None]*b);direct=(weights*mask).sum()
    split=sum(co*co2*(f@(mask@g)) for co,f in af(a) for co2,g in af(b))
    ck(abs(split-direct)<1e-10,'exact hard-event complex signed decomposition into sixteen positive products')
   if t==1:
    # Nonnegative point masses with arbitrary real offsets; compare true interval/singleton discrepancy to ET majorant.
    vv=(abs(a)[:,None]*abs(b)).flatten();pp=phase.flatten();order=np.argsort(pp);vv=vv[order];pp=pp[order];cum=np.cumsum(vv);norm=cum[-1];delta=np.max(abs(cum-norm*pp))+np.max(abs((cum-vv)-norm*pp));K=91
    ET=norm/(K+1)+sum(abs(vv@np.exp(2j*np.pi*j*pp))/j for j in range(1,K+1));ck(delta<=6*ET,'direct weighted ECDF/singletons obey finite ET envelope at arbitrary non-grid phases')
    if norm>sum(Lhs):adv.add('dense nonconstant readout is not the zeroth mass')
   if max(abs(np.cumsum(a)))>0:adv.add('operator norm of complex character not entrywise absolute')
   samples.append([t,N,G,round(max(Lhs),6),round(var,6)])
 u0,u=u,6*u-u0
print(json.dumps(dict(total=sum(C.values()),cases=C,exact_native_group_examples=samples,negative=sorted(adv)),sort_keys=True,indent=2))
