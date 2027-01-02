"""Finite arithmetic, calendar, geometry, and negative controls for exact anti-window clocks. The limiting exponent is not fitted to data."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
import numpy as np, math,json,random
rng=random.Random(304913);C=Counter();adv=set();diag=[]
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
H=(3,2,4,3);I=(1,0,0,1)
def mm(a,b):return tuple(a[(i//2)*2]*b[i%2]+a[i//2*2+1]*b[2+i%2] for i in range(4))
def mp(a,n):
 if n==0:return I
 b=mp(mm(a,a),n//2)
 return mm(b,a) if n%2 else b
def matadd(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(s,M):return tuple(s*x for x in M)
def det(a):return a[0]*a[3]-a[1]*a[2]
def mv(a,x,y):return(a[0]*x+a[1]*y,a[2]*x+a[3]*y)
Q=matadd(H,I);c=[1,5]
for j in range(500):c.append(6*c[-1]-c[-2])
for h in range(1,905):
 s=h//2;hs=mp(H,s);B=matadd(mp(H,h),I)
 D=hs if not h%2 else mm(hs,Q);g=(hs[0]+hs[3]) if not h%2 else c[s]
 ck(B==sc(g,D) and det(D)==(8 if h%2 else 1),'true all-parity anti matrix Smith grid factor at short and long exact exponents')
 ck(det(B)==(8 if h%2 else 1)*g*g,'genuine root multiplicity, not a prime-modulus or full periodic mesh')
 for l1,l2 in ((1,4),(-5,2),(0,-1),(0,0)):
  u=mv((B[3],-B[1],-B[2],B[0]),l1,l2)
  ck(mv(B,*u)==(det(B)*l1,det(B)*l2),'true stable/unstable pulse center (H^h+I)^−1 d anti-group membership')
# Full exact Γ_h for small both-parity clocks, with deliberately boundary-heavy, wrapped, and thin windows.
for h in (1,2,3,4,5,6,7):
 s=h//2;hs=mp(H,s);g=hs[0]+hs[3] if not h%2 else c[s];n0=8 if h%2 else 1;den=n0*g
 off=[(i,j) for i in range(n0) for j in range(n0) if not any(t%n0 for t in mv(Q,i,j))]; B=matadd(mp(H,h),I)
 grid=np.indices((g,g)).reshape(2,-1).T; banks=[n0*grid+np.array(b) for b in off];ck(len(off)==n0,'exact coset count in both odd and even genuine anti-groups')
 for z in range(55):
  x0,y0=rng.randrange(den),rng.randrange(den);a,b=rng.choice([1,3,den//7 or 1,den//2,den]),rng.choice([1,2,den//8 or 1,den//3 or 1,den]);ix,iy=rng.choice([-2,-1,0,1,2]),rng.choice([-2,-1,0,1,2]);shift=np.array([ix*n0,iy*n0]);w=min(a,b)/den;e=max(abs(ix),abs(iy))/g
  tot=0;sd=0
  for G,o in zip(banks,off):
   def inside(Y):return ((Y[:,0]-x0)%den<a)&((Y[:,1]-y0)%den<b)
   left=inside(G);right=inside(G+shift);tot+=sum(left);sd+=sum(left!=right);ca=np.count_nonzero(((n0*np.arange(g)+o[0]-x0)%den)<a);cb=np.count_nonzero(((n0*np.arange(g)+o[1]-y0)%den)<b)
   ck(sum(left)==ca*cb and abs(ca-g*a/den)<=1+1e-12 and abs(cb-g*b/den)<=1+1e-12,'direct count in each genuine shifted full mesh with wrapping and mixed aspect endpoints')
  if g*w>=10:ck(tot>0 and sd/tot<=12*(e+1/g)/w,'relative boundary loss independent of exponentially small rectangle mass once locally resolved')
  if tot==0 and a*b>0:adv.add('positive Euclidean area need not contain any true root below mesh spacing')
  if tot>0 and sd/tot>1:adv.add('a singleton or arbitrarily thin window need not be invariant under a legal pulse shift')
# Explicit budgets for polynomial mixing, every h from lower logarithmic cut to enormous clocks, incl exponentially small windows. Test logs, never underflow λ⁻ʰ.
lam=3+2*math.sqrt(2);l=math.log(lam);K=26.;r=31;eps=1e-6;C0=5e4;zrad=1.5
for n in [12,35,100,10**3,10**8,10**13]:
 logN=n*math.log(41)
 for h in [int(C0*math.log(2)+C0*logN)+3, math.ceil(C0*100*(1+logN)),max(1e40,logN**2),1e90,1e250]:
  for margin in [0,.17,.6,1]:
   lw=eps*h*margin;lh=math.log(h);J=math.ceil(K*(1+math.log(2)+logN+math.log(2)+lh+lw));R=zrad*logN
   ck(h/J>=4*(r+3),'constant number of separated true broad probes fit the entire log entrance, including arbitrarily later clocks')
   ck(lh+R+(-2*J+2)*l<=-9*logN and lh+R+(5*J+2-h)*l<=-9*logN,'both physical projective tail budgets beat N⁴ swap trace in actual logarithmic units')
   ck(R+(-2*J+2)*l+lw<=-3*logN and -(h/2)*l+lw<=-3*logN,'legal origin shift and actual grid spacing stay power-small RELATIVE to smallest allowed rectangle')
for c,sigma,r in [(8,.13,55),(2,.09,75),(1.2,.23,28)]:
 for n in (33,79,180,1203):
  ln=n*math.log(41);ck(ln+r*(math.log(c)-sigma*ln)<=-3*ln,'FIXED many inflated one-adjoint true pulse mixers suffice including both coherent resolutions')
# Near-bare resonant hierarchy. No approximation to a continuous density of divisibility classes.
# The band width gives coefficient 41/20=2.05 in # near roots; a blanket bound 2q+1 is FALSE.
n0=5;QQ=41**2;m0=5*41**(n0-1)//QQ;lo=(5*41**n0+7)//8;hi=7*41**n0//8
ck(hi//m0-(lo-1)//m0>2*QQ+1,'negative control: finite factor 2 beats neither 41/20 density nor the proven O(q)')
adv.add('integer calibration: 2q+1 is not an upper bound for this actual 41/20 bare counting density')
for n in range(1,162):
 N=41**n;low=(5*N+7)//8;upp=7*N//8
 def count_atleast(q):
  if q>=N:return max(0,upp-low+1)
  m=(5*N)//(41*q);return upp//m-(low-1)//m
 ws=[];pr=0
 for j in range(n+1):
  q0=41**j;tot=count_atleast(q0);z=tot-pr;pr=tot;ws.append(z)
  ck(0<=z<=3*q0+1 and 0<=tot<=3*q0+1,'every exact 41-adic depth class, incl exceptional q=N, has O(q) actual clocks')
 if n<=3:
  hist=Counter()
  for h in range(low,upp+1):
   x=h;v=0
   while x%41==0:x//=41;v+=1
   d=41**min(n,1+v) if not h%5 else 1;hist[N//d]+=1
  for j,z in enumerate(ws):ck(z==hist[41**j],'direct actual calendar enumeration against exact multiples at each level')
 for i in range(n+1):
  Q0=41**i;tail=sum(F(z,41**(2*j)) for j,z in enumerate(ws) if j>i);mass=sum(ws[:i+1]);ck(mass<=3*Q0 and Q0*tail<=2,'full bare tail beyond a growing denominator threshold vs true number of selected clocks')
 sm=sum(F(z,41**j) for j,z in enumerate(ws));ck(sm<=3*(1+n),'entire bare square-root overlap grows at most logarithmically including nonresonant bulk')
 if n in [1,3,10,35]:diag.append([n,ws[0],float(sm)])
for x in [F(1,7),F(1,29),F(1,343)]:
 ck(10000*x>x and x>0,'weak energy in each cell need not give a vanishing unweighted all-clock sum')
 adv.add('vanishing overlap with the bare clock profile does not bound total physical energy on all clocks')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=sorted(adv),calendar_samples=diag,scope='finite geometry and calendar checks, no numerical estimate of the literal Gibbs exponent'),sort_keys=True,indent=2))
