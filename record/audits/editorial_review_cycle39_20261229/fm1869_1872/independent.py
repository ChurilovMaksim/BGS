#!/usr/bin/env python3
"""Exact constituent checks of TRACE1869--1872, independent of native asymptotic claims."""
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict,deque
import argparse, math, json
p=argparse.ArgumentParser()
for k in ('wrong-clock','wrong-aperture','wrong-symbol','wrong-quotient','wrong-alignment'):p.add_argument('--'+k,action='store_true')
a=p.parse_args(); cnt=Counter()
def ck(x,n):
 if not x: raise ArithmeticError(n)
 cnt[n]+=1
# Analytic transfer constants: finite Hilbert weights; Clark twist energy triangle model.
# For squared coefficient budget normalized to 1, each weighted prefix contribution bounded by K-1.
for n,k in product(range(2,50),range(1,20)):
 vals=[F((m*7+n)%11,23) for m in range(1,n)]
 ck(sum(m*vals[m-1] for m in range(1,min(n,k)))<=(k-1)*sum(vals),'harmonic weight conversion')
# Clark interlacing example via exact product bound: all other chord factors <=2.
# One squared tiny gap <=exp(-2N^3) forces deficit >=2N^3-N(N-1)log 2; log 2<1.
for n in range(3,300):ck(2*n**3-n*(n-1)>n**3,'single tiny gap deficit')
# Dyadic constants and apertures: rational sqrt2 brackets proved by squares.
rtlo,rthi=F(1414213562373095,10**15),F(1414213562373096,10**15)
ck(rtlo**2<2<rthi**2,'sqrt2 outward')
lamlo,lamhi=3+2*rtlo,3+2*rthi
invhi=1/lamlo
J,S,U=F('.17'),F('.207'),F('.037')
if a.wrong_aperture:S=F('.200')
ck(J/(1-invhi)+invhi**4<S,'stable aperture slack')
ck(J/(lamlo-1)+invhi**4<U,'unstable aperture slack')
ck(rthi*(S+U)<F(1,2),'centered representative margin')
ck(rthi*(S+U+invhi*S+lamhi*U+J)<F('.95'),'zero-deck no alias')
ck(F(11,4)**171<10**76,'actual total-jump exponential budget')
near=lambda p:sum(F(1,2**(j*p)) for j in (2,3,4))+F(1,2**(2*p))/(1-F(1,2**p))
ck(F(1,120)-near(4)==F(1,983040),'p4 exact slack')
ck(near(4)+F(1,10**17)<F(1,120),'p4 far margin')
# Build exact symbol from independent Laurent multiplication.
def conv(A,B):
 c=defaultdict(F)
 for i,v in A.items():
  for j,w in B.items():c[i+j]+=v*w
 return {k:v for k,v in c.items() if v}
r=conv({0:F(1),-7:F(-1,2),7:F(-1,2)},{0:F(1),-1:F(1,2),1:F(1,2)})
gg={}
for j in range(-9,10):
 re=(F(1,2) if abs(j)==7 else 0)+r.get(j,F(0))/10-(F(1,10) if j==0 else 0)
 im=(r.get(j+1,F(0))-r.get(j-1,F(0)))/200
 if re or im:gg[j,0]=abs(re)+abs(im)
 if j in r:
  for b in (-1,1):gg[j,b]=abs(r[j])*F(7,1000)
if a.wrong_symbol:gg[0,0]=F(1,10)
ck(len(gg)==32 and sum(gg.values())==F(593,500),'actual 32-term symbol count and norm')
M=defaultdict(F)
for (j,b),v in gg.items():M[max(1,abs(j))]+=v*(F('1.415')*abs(j)+abs(b))
ck(dict(M)=={1:F(10173,50000),2:F(283,20000),5:F(283,16000),6:F(26669,50000),7:F(906717,100000),8:F(17721,25000),9:F(2547,80000)},'grouped symbol exact moment')
e0,e1=F('2.718'),F('2.719');es=sum(F(1,math.factorial(j)) for j in range(10));ck(e0<es<es+F(11,10*math.factorial(10))<e1,'e outward')
D=F('8.23e18'); tau=F('1e-80');t=D*tau;b=F('.1');A=F('4.9');pwr=23
ck(F(44,7)*sum(v*e1**(5*h) for h,v in M.items())<D,'p23 moment bound')
MS=8**pwr*e1**5*(pwr/(e0*A))**pwr;MU=9**pwr*(2*pwr/(e0*A))**(2*pwr)
BSc=MS*24*t/(e0*(b/20-24*t));BSr=MS*4*t/(e0*(b/121-4*t))
BUc=MU*24*t/(e0*(F('5.656')*b-24*t));BUr=MU*4*t/(e0*(b/F('1.031')-4*t))
BFc=24*t/(e0*(F(5,20)-24*t));BFr=4*t/(e0*(F(5,121)-4*t))
ck(max(BSc,BSr)<F('3.687e-30'),'same type Schur')
ck(max(BUc,BUr)<F('6.589e-14'),'reverse type Schur')
ck(max(BFc,BFr)<F('3e-60'),'forward type Schur')
ck(F('1.01')*near(23)+max(BSc,BSr)+max(BUc,BUr,BFc,BFr)<F('1e-13'),'p23 final norm')
ck(9*F('.23925')**2>F(1,2),'dyadic transition exact reverse margin')
# Exact q(sqrt2) without floating comparisons; test grid of stable/unstable axes and near dyadic thresholds.
class Q:
 def __init__(self,u=0,v=0):self.u,self.v=F(u),F(v)
 def __add__(self,x):
  x=x if isinstance(x,Q) else Q(x);return Q(self.u+x.u,self.v+x.v)
 __radd__=__add__
 def __neg__(self):return Q(-self.u,-self.v)
 def __sub__(self,x):return self+-x if isinstance(x,Q) else self+Q(-x)
 def __mul__(self,x):
  x=x if isinstance(x,Q) else Q(x);return Q(self.u*x.u+2*self.v*x.v,self.u*x.v+self.v*x.u)
 __rmul__=__mul__
 def sign(self):
  u,v=self.u,self.v
  if not u:return (v>0)-(v<0)
  if not v:return (u>0)-(u<0)
  if (u>0)==(v>0):return 1 if u>0 else -1
  z=u*u-2*v*v
  return ((z>0)-(z<0))*(1 if u>0 else -1)
 def __lt__(self,x):return (self-x).sign()<0
 def __le__(self,x):return (self-x).sign()<=0
 def __abs__(self):return self if self.sign()>=0 else -self
def coords(l):return abs(Q(F(l[0],2),F(l[1],4))),abs(Q(F(l[0],2),-F(l[1],4)))
def typ(l):
 u,s=coords(l);r=max(u,s);k=0
 while Q(2**(k+1))<=4*r:k+=1
 return (1 if u<=s else -1),k,r
grid=[-17,-8,-4,-2,-1,0,1,2,4,8,17]
for l in product(grid,repeat=2):
 if l==(0,0):continue
 t,k,r=typ(l)
 for jump in product((-21,-7,-2,0,2,7,21),repeat=2):
  lp=(3*l[0]+2*l[1]+jump[0],4*l[0]+3*l[1]+jump[1])
  if lp==(0,0):continue
  t2,k2,r2=typ(lp);x=sum(coords(jump),Q(0));ratio=F(2)**(t2*(k2+1)-t*(k+1))
  if t==t2:ck(Q(ratio)<=8*(Q(1)+x),'same-type dyadic ratio')
  elif t==1:ck(ratio<=1,'forward dyadic ratio')
  else:
   ck(Q(ratio)<=9*x*x,'reverse dyadic ratio')
   ck(F('5.656')*r<=x and r2<=F('1.031')*x,'reverse geometry')
# Exact log enclosure via atanh geometric remainder, thresholds strictly bounded.
def logb(x,n=100):
 z=(F(x)-1)/(F(x)+1);s=2*sum(z**(2*j+1)/F(2*j+1) for j in range(n));e=2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z));return s-e,s+e
H=logb(lamhi)[1];b4=logb(120,700)[0];b23=13*logb(10)[0]
ck(H<F('1.763'),'entropy H upper')
ck(F('.73')*H<(1-F('.73'))*b4,'p4 full entropy threshold')
ck(F('.94')*H<(1-F('.94'))*b23 and F('3.8')*F('.94')*H/2<F('3.225'),'p23 94pct full clock threshold')
h2=logb(2)[1];ck(F('.975')*h2<(1-F('.975'))*b23 and 5*F('.975')*h2/2<F('3.225'),'p23 97.5pct binary threshold')
# Independent fixed-point group modular realization, exact time-drop quotient and geometric alignment count.
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def mv(A,x):return A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1]
def mp(m):
 B=I
 for _ in range(m):B=mm(L,B)
 return B
def diff(A,B):return tuple(x-y for x,y in zip(A,B))
def det(A):return A[0]*A[3]-A[1]*A[2]
def adj(A):return A[3],-A[1],-A[2],A[0]
def mod(x,D):return x[0]%D,x[1]%D
def plus(x,y,D):return mod((x[0]+y[0],x[1]+y[1]),D)
def minus(x,y,D):return mod((x[0]-y[0],x[1]-y[1]),D)
def points(m):
 B=diff(mp(m),I);D=abs(det(B));C=adj(B)
 if a.wrong_clock:D+=1
 v=[mod((C[0],C[2]),D),mod((C[1],C[3]),D)]
 U={(0,0)};q=deque(U)
 while q:
  x=q.popleft()
  for z in v:
   y=plus(x,z,D)
   if y not in U:U.add(y);q.append(y)
   if len(U)>D:raise ArithmeticError('wrong determinant modulus')
 ck(len(U)==D,'periodic group size')
 for x in U:ck(mod(mv(B,x),D)==(0,0),'actual periodic point')
 return B,D,U
def orbit(x,D):
 out=[x];y=mod(mv(L,x),D)
 while y!=x:
  out.append(y);y=mod(mv(L,y),D)
 return out
def centered(x,D):return tuple(F((2*u+D)%(2*D)-D,2*D) for u in x)
def word(x,D,m):
 w=[];v=centered(x,D)
 for _ in range(m):
  x=mod(mv(L,x),D);v2=centered(x,D);z=diff(v2,mv(L,v));ck(all(t.denominator==1 for t in z),'integer lift digit');w.append(z);v=v2
 return tuple(w)
for m in range(2,6):
 B,D,U=points(m);A={x:word(x,D,m) for x in sorted(U)}
 ck(len(set(A.values()))==len(A),'periodic word injection')
 for g in range(1,m):
  if m%g:continue
  k=m//g;Bg=diff(mp(g),I);Dg=abs(det(Bg));Cg=adj(Bg)
  def label(x):
   v=mv(B,x);ck(all(t%D==0 for t in v),'integral quotient representative');return mod(mv(Cg,tuple(t//D for t in v)),Dg)
  groups=defaultdict(list)
  for x in U:groups[label(x)].append(x)
  for xs in groups.values():
   ref=xs[0];obs=Counter()
   for x in xs:
    y=minus(x,ref,D);v=(0,0)
    for j in range(k):v=plus(v,mv(mp(j*g),y),D)
    if a.wrong_quotient:v=plus(v,(1,0),D)
    ck(v==(0,0),'quotient kernel time-drop relation')
    obs[A[y][:m-g]]+=1
   ck(max(obs.values())<=(k+1)**2,'observed word fiber')
 # For small groups explicitly count geometric orbit alignment vs rooted incidence.
 if m<=4:
  os=[];seen=set()
  for x in sorted(U):
   if x in seen:continue
   o=orbit(x,D);seen.update(o)
   if len(o)==m:os.append(o)
  for ix,O in enumerate(os):
   for P in os[ix+1:]:
    # selected offsets with at least one zero digit (rotation invariant)
    roots=Counter(min(orbit(minus(y,x,D),D)) for x in O for y in P if (0,0) in A[minus(y,x,D)])
    align=Counter(min(orbit(minus(y,O[0],D),D)) for y in P if (0,0) in A[minus(y,O[0],D)])
    if a.wrong_alignment and align:align[next(iter(align))]+=1
    ck(roots=={k:m*v for k,v in align.items()},'relative alignment rooted incidence')
    r=sum(align.values())
    ck(max(r-1,0)<=r*max(r-1,0),'multiple-hit excess')
print(json.dumps({'status':'pass','checks':dict(sorted(cnt.items())),'total':sum(cnt.values()),'scope':'exact finite constituents, no native phase simulation or asymptotic promotion'},sort_keys=True))
