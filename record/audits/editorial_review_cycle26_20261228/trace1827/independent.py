from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
R=Random(261827)
C={}
def req(n,x):
 if not x:raise RuntimeError(n)
 C[n]=C.get(n,0)+1
# Exact phase profiles from arbitrary weighted permutation cycles with no
# adjacent P vertices (A=0). Dark cycles remain in V,W but not Y.
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def count(spec,a,l,r,left):
 fn=ceil if left else floor
 return sum(fn(L*r-E*a-theta)-fn(L*l-E*a-theta) for L,E,theta in spec)
def direct(spec,a,l,r,left):
 return sum(int(0<=((E*a+theta+j)/L-l)%1<r-l) if left else int(0<((E*a+theta+j)/L-l)%1<=r-l)
            for L,E,theta in spec for j in range(L))
def profile_cycles(cycles,P):
 V=[];W=[];Y=[];dark=0
 for cyc,theta in cycles:
  L=len(cyc); d=sum(x in P for x in cyc)
  V.append((L,L,theta))
  if L-d: W.append((L-d,L,theta))
  if d: Y.append((d,L,theta))
  else:dark+=L
 return V,W,Y,dark
wrong_corner=wrong_end=wrong_far=wrong_dark=0
for trial in range(22):
 cycles=[];P=set();start=0
 # always include dark + touched cycle; arbitrary rational holonomy in each
 lengths=[R.randint(2,7),R.randint(3,8),R.randint(2,8),R.randint(2,6)]
 for ci,L in enumerate(lengths):
  cyc=list(range(start,start+L));start+=L
  theta=sum((F(R.randint(-8,8),R.choice((7,9,11))) for _ in cyc),F(0))%1
  cycles.append((cyc,theta))
  if ci==0:continue
  inds=list(range(L));R.shuffle(inds);chosen=set()
  for i in inds:
   if R.randrange(2) and (i-1)%L not in chosen and (i+1)%L not in chosen:chosen.add(i)
  if ci==1 and not chosen:chosen.add(0)
  P.update(cyc[i] for i in chosen)
 V,W,Y,dark=profile_cycles(cycles,P);d=len(P)
 req('nontrivial and dark ports',d>0 and dark>0 and sum(L for L,_,_ in Y)==d)
 req('both complementary dimensions',sum(L for L,_,_ in V)==start and sum(L for L,_,_ in W)==start-d)
 for t in (F(1,13),F(1,7),F(2,9),F(3,8)):
  cuts={F(0),F(1)}
  # All boundary crossing atoms of the two counts and two far-endpoint dual counts.
  for spec,shift,endpoints in ((V,0,(0,t,-t)),(W,0,(0,t,-t)),(Y,-t,(-t,0)),(Y,t,(0,t))):
   for L,E,theta in spec:
    for u in endpoints:
     for j in range(E):
      cuts.add(((L*u-theta+j)/E-shift)%1)
  arr=sorted(cuts);mids=[(u+v)/2 for u,v in zip(arr,arr[1:])]
  avgp=avgm=F(0)
  for k,a in enumerate(mids):
   dp=count(V,a,0,t,False)-count(W,a,0,t,False)
   dm=count(V,a,-t,0,True)-count(W,a,-t,0,True)
   avgp+=(arr[k+1]-arr[k])*dp;avgm+=(arr[k+1]-arr[k])*dm
  req('exact Haar discrepancy integral',avgp==avgm==d*t)
  for a in arr[:-1]+mids:
   dp=count(V,a,0,t,False)-count(W,a,0,t,False)
   dm=count(V,a,-t,0,True)-count(W,a,-t,0,True)
   yp=count(Y,a-t,-t,0,False);ym=count(Y,a+t,0,t,True)
   req('arbitrary weighted cycles positive identity',dp==yp and 0<=dp<=d)
   req('arbitrary weighted cycles negative identity',dm==ym and 0<=dm<=d)
   req('central atom cancellation',sum(int((E*a+theta)%1==0) for L,E,theta in V)==sum(int((E*a+theta)%1==0) for L,E,theta in W))
   if a in cuts:
    req('exact literal positive endpoint evaluation',dp==direct(V,a,0,t,False)-direct(W,a,0,t,False))
    req('exact literal negative endpoint evaluation',dm==direct(V,a,-t,0,True)-direct(W,a,-t,0,True))
   wrong_end+=int(dp!=count(Y,a-t,-t,0,True))
   wrong_far+=int(dp!=count(Y,a+t,-t,0,False))
   wrong_corner+=int(dp!=count(Y,a,-t,0,False))
   Wbad=[x for x in W if not (x[0]==x[1])] # deliberately omit all dark cycles
   wrong_dark+=int(dp!=count(V,a,0,t,False)-count(Wbad,a,0,t,False))
req('negative wrong half-open endpoint',wrong_end>0)
req('negative wrong endpoint shift',wrong_far>0)
req('negative initial instead of far carrier',wrong_corner>0)
req('negative dark cancellation omission',wrong_dark>0)
# GF(p^2) arithmetic for non-prime q=9,25,49. Build an irreducible determinant-one
# companion of order q+1 in GL2 over actual finite field, no floating point.
for p in (3,5,7):
 q=p*p;delta=next(a for a in range(2,p) if pow(a,(p-1)//2,p)==p-1)
 els=list(product(range(p),repeat=2));O=(0,0);I=(1,0)
 def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
 def neg(a):return (-a[0]%p,-a[1]%p)
 def sub(a,b):return add(a,neg(b))
 def mul(a,b):return ((a[0]*b[0]+delta*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
 def power(a,k):
  z=I
  while k:
   if k&1:z=mul(z,a)
   a=mul(a,a);k//=2
  return z
 def act(v,tr):return (neg(v[1]),add(v[0],mul(tr,v[1])))
 start=(I,O)
 T=q+1
 for tr in els:
  disc=sub(mul(tr,tr),(4%p,0))
  if power(disc,(q-1)//2)!=neg(I):continue
  x=act(start,tr);length=1
  while x!=start and length<=q+1:x=act(x,tr);length+=1
  if x==start and length==T:break
 else:raise RuntimeError('no finite field companion')
 pts=list(product(els,repeat=2));nonzero=set(pts)-{(O,O)};line={(O,b) for b in els if b!=O}
 perm={v:act(v,tr) for v in nonzero};todo=set(nonzero);cyc=[]
 while todo:
  first=min(todo);orbit=[];x=first
  while x in todo:
   todo.remove(x);orbit.append(x);x=perm[x]
  req('nonprime exact full cycles',x==first and len(orbit)==T)
  hits=[i for i,v in enumerate(orbit) if v in line]
  req('nonprime line opposite hits',len(hits)==0 or (len(hits)==2 and hits[1]-hits[0]==T//2))
  cyc.append((orbit,F(0)))
 V,W,Y,dark=profile_cycles(cyc,line)
 req('nonprime touched count',len(Y)==(q-1)//2 and dark==T*(q-1)//2)
 cur=list(line)
 for h in range(1,T):
  cur=[perm[v] for v in cur]
  req('nonprime linear-clock flatness',all((v in line)==(h%(T//2)==0) for v in cur))
 # Check Weyl product exact phase exponents using first-coordinate additive character.
 half=pow(2,-1,p),0
 for _ in range(1800):
  v=R.choice(pts);w=R.choice(pts);x=R.choice(els)
  a,b=v;c,e=w
  gv=act(v,tr);gw=act(w,tr)
  omega=sub(mul(a,e),mul(b,c))
  req('nonprime preserves symplectic area',omega==sub(mul(gv[0],gw[1]),mul(gv[1],gw[0])))
  exponent=add(mul(b,add(x,mul(a,half))),mul(e,add(add(x,a),mul(c,half))))
  productexp=add(mul(omega,half),mul(add(b,e),add(x,mul(add(a,c),half))))
  req('nonprime Weyl product exponent',exponent==productexp)
 # exact exceptional cell probability/mean with arbitrary precision rational turns
 t=F(1,q);cuts=[F(0),F(1,q*T),F(q-1,q*T),F(1,T)]
 mass=mean=F(0)
 for i in range(3):
  left,right=cuts[i:i+2];a=(left+right)/2
  dp=count(V,a,0,t,False)-count(W,a,0,t,False)
  req('nonprime sharp count',dp in (0,(q-1)//2))
  mass+=(right-left)*T*int(dp!=0);mean+=(right-left)*T*dp
 req('nonprime exact extremal Haar law',mass==F(2,q) and mean==F(q-1,q))
 req('nonprime literal pinned obstruction',count(V,0,0,t,False)-count(W,0,0,t,False)==(q-1)//2)
 for a in cuts:
  req('nonprime exact endpoint atom orientation',count(V,a,0,t,False)-count(W,a,0,t,False)==count(Y,a-t,-t,0,False))
print('PASS independent exact phase/cycle/field controls',sum(C.values()),C)
print('negative controls detected endpoint/far/corner/dark',wrong_end,wrong_far,wrong_corner,wrong_dark)
