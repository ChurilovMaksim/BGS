#!/usr/bin/env python3
"""Finite adversarial checks for ab159e0c: exact quadratic seam, genuine periodic
bare carries; positive schedule and Gibbs bounds; a nonflat Laplace comparator.
No finite example is an evaluation of the nonlinear native activation energy."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product,combinations
from decimal import Decimal as D, localcontext
from math import floor
import json

def ck(p,s):
 if not p:raise ValueError(s)
class Surd:
 def __init__(self,a,b=0):self.a=F(a);self.b=F(b)
 def __add__(x,y):
  if not isinstance(y,Surd):y=Surd(y)
  return Surd(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return Surd(-x.a,-x.b)
 def __sub__(x,y):return x+(-y)
 def __rsub__(x,y):return -x+y
 def __mul__(x,y):
  if not isinstance(y,Surd):y=Surd(y)
  return Surd(x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a)
 __rmul__=__mul__
 def __pow__(x,n):
  a=Surd(1);b=x
  while n:
   if n%2:a=a*b
   b=b*b;n//=2
  return a
 def sign(x):
  if not x.b:return (x.a>0)-(x.a<0)
  if not x.a:return (x.b>0)-(x.b<0)
  if x.a*x.b>0:return (x.a>0)-(x.a<0)
  amt=x.a*x.a-2*x.b*x.b
  return ((amt>0)-(amt<0))*((x.a>0)-(x.a<0))
 def fl(x):
  n=0
  while (x-n).sign()<0:n-=1
  while (x-(n+1)).sign()>=0:n+=1
  return n
 def rat(x):ck(x.b==0,"integer-valued canonical carry has no irrational part");return x.a

L=((3,-4),(-2,3));I=((1,0),(0,1));th=(F(3,5),F(29,50))
def mv(A,x):return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def mm(A,B):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*B)) for row in A)
def canon(a,k):return a-(a+1-k).fl()
def shape(c):
 # Exact P_s = [[1/2, sqrt2/2],[sqrt2/4,1/2]] and contraction 3-2 sqrt2.
 s=(Surd(F(c[0],2),F(c[1],2)),Surd(F(c[1],2),F(c[0],4)))
 lam=Surd(3,-2);z={}
 for t in range(-9,11):
  y=tuple((s[j]*lam**(t-1) if t>=1 else (s[j]-c[j])*lam**(1-t)) for j in (0,1))
  z[t]=tuple(canon(v,k) for v,k in zip(y,th))
  for j in (0,1):
   ck((z[t][j]+1-th[j]-F(1,100)).sign()>0 and (th[j]-z[t][j]-F(1,100)).sign()>0,"fixed finite-type seam margin")
 w=[]
 for t in range(-8,9):
  P=mv(L,z[t]);a=tuple((v-u).rat() for v,u in zip(z[t+1],P))
  ck(all(b.denominator==1 for b in a),"canonical integral letters")
  if any(a):w.append((t,tuple(map(int,a))))
 ck(w and min(t for t,a in w)>-6 and max(t for t,a in w)<7,"carry support in tested window, both tails contract")
 anchor=w[0][0]
 return tuple((t-anchor,a) for t,a in w)
def initial(m,inputs,pw):
 A=pw[m];C=((1-A[0][0],-A[0][1]),(-A[1][0],1-A[1][1]))
 det=C[0][0]*C[1][1]-C[0][1]*C[1][0]
 u=v=0
 for t,c in inputs.items():
  g,h=mv(pw[m-1-t],c);u+=g;v+=h
 a=C[1][1]*u-C[0][1]*v;b=-C[1][0]*u+C[0][0]*v
 if det<0:return -a,-b,-det
 return a,b,det
def exact_shapes():
 shapes=[shape(c) for c in [(1,0),(-1,0),(0,1),(0,-1)]]
 ck(len(set(shapes))==4,"true distinct anchored displacement types")
 pw=[I]
 for j in range(50):pw.append(mm(L,pw[-1]))
 cnt=dates=0
 for m in (12,13,18,19,24,25,30,31,34,35):
  grid=list(range(0,(m//6)*6,6));seen=set()
  for lab in product(range(5),repeat=len(grid)):
   w={}
   for t,d in zip(grid,lab):
    if d:
     for off,c in shapes[d-1]:
      i=(t+off)%m;ck(i not in w,"distinct true supports");w[i]=c
   a,b,den=initial(m,w,pw);x,y=a,b
   for j in range(m):
    ck(-2*den<=5*x<3*den and -21*den<=50*y<29*den,"candidate is in actual shifted bare cell")
    nx,ny=mv(L,(x,y));u,v=w.get(j,(0,0));x,y=nx+u*den,ny+v*den
   ck((x,y)==(a,b),"closed true recurrence")
   key=(a%den,b%den);ck(key not in seen,"canonical cluster decoding injective");seen.add(key);cnt+=1;dates+=m
 # True centered q=1/2 seam of P_s e1. An arbitrarily remote impulse on either side moves it to opposite cells.
 half=Surd(F(1,2));ck((half-F(1,2)).sign()==0,"exact original seam contact")
 m=48
 def at1(c):
  a,b,s=initial(m,{0:(1,0),11:(c,0)},pw)
  x,_=mv(L,(a,b));return F(x+s,s)
 ck(at1(1)<F(1,2)<at1(-1),"centered seam stability fails even for very sparse exact toral schedules")
 ck(th[0]-1<at1(1)<at1(-1)<th[0],"auxiliary finite-type margin stable on both choices")
 return {"types":len(shapes),"periodic_schedules":cnt,"dates_recoded":dates,"unstable_centered_seam":True}
def products():
 nw=cs=marks=0
 for m in range(3,9):
  for R in (1,2):
   a=[[F(1+(2*t)%5,64*m),F(1+(3*t)%7,80*m)] for t in range(m)]
   for mask in (False,True):
    w=[[q*(F(2,3) if mask and t<m//2 and u==0 else 1) for u,q in enumerate(row)] for t,row in enumerate(a)]
    P=F(1)
    for row in w:P*=1+sum(row)
    brute=F(0);keep=F(0); first=F(0);marked=0
    for lab in product(range(3),repeat=m):
     z=F(1);inds=[]
     for t,x in enumerate(lab):
      if x:z*=w[t][x-1];inds.append(t)
     brute+=z
     if len(inds)==1:first+=z
     if all(min(b-a,m-b+a)>R for a,b in combinations(inds,2)):keep+=z
     marked+=sum(bool(x) for x in lab);nw+=1
    close=sum(sum(w[i])*sum(w[j]) for i,j in combinations(range(m),2) if min(j-i,m-j+i)<=R)
    ck(P==brute and F(0)<=P-keep<=P*close,"true positive close-pair surcharge, marked/nonflat")
    W=sum(map(sum,w));ck(first==W and 0<=P-1-first<=W*W*P/2,"exact first activity and two-date remainder")
    cs+=1;marks+=marked
 return {"enumerated_states":nw,"partitions":cs,"marked_occurrences":marks}
def gibbs():
 P=((F(4,5),F(1,5)),(F(1,3),F(2,3)));pi=(F(5,8),F(3,8));C=max(P[i][j]/pi[j] for i,j in product(range(2),repeat=2))
 def step(y):return [sum(y[i]*P[i][j] for i in range(2)) for j in range(2)]
 checked=0;not_iid=False
 for word in product(range(2),repeat=4):
  split=pi[word[0]]
  for a,b in zip(word,word[1:]):split*=P[a][b]
  for q in (F(17,16),F(3,2)):
   for n in range(1,9):
    for delay in (0,1,3):
     for start in range(2):
      y=[F(j==start) for j in range(2)]
      for k in range(n):
       hit=sum(y[i]*P[i][word[0]] for i in range(2))*split/pi[word[0]]
       for t in range(4):y=step(y)
       y[word[-1]]+=(q-1)*hit
       for t in range(delay):y=step(y)
      ck(sum(y)<=(1+C*(q-1)*split)**n,"full-prefix conditional small excess, no C^n tariff")
      if sum(y)>(1+(q-1)*split)**n:not_iid=True
      checked+=1
 ck(not_iid,"independence can underestimate an actual cylinder moment")
 return {"dependent_word_mgfs":checked,"uniform_ratio":str(C),"iid_negative":True}
def laplace():
 with localcontext() as c:
  c.prec=65;c.Emax=999999;c.Emin=-999999
  n=0;last=0
  for d in (4,8,16,32,64,100,200,400,800,1200):
   M=D(10)**d;lg=M.ln()
   def a(k):return (-k).exp()*(1-(-k).exp())/k
   lo,hi=lg/2,lg
   for _ in range(220):
    v=(lo+hi)/2
    if M*a(v)>1:lo=v
    else:hi=v
   k=(lo+hi)/2
   ck(abs(M*a(k)-1)<D('1e-57'),"actual implicit nonflat center")
   ck(lg-lg.ln()-1<k<lg-lg.ln()+2*lg.ln()/lg,"loglog center; negative correction cannot be discarded")
   for s in (D(-1),D(0),D(1),D(2)):
    ratio=M*a(k+s)*s.exp()
    ck(abs(ratio-1)<=D(3)/(k-1),"bounded critical shift ratio converges");n+=1
   nom=M*a(lg);ck(abs(nom*lg-(1-1/M))<D("1e-55") and (last==0 or nom<last),"nominal bare center degenerates for nonflat type")
   last=nom
  return {"shift_and_center_tests":n,"nonflat_example":"A(x)=1+x, x uniform on [0,1] (comparator only)"}
print(json.dumps({"proof_sha256":"ab159e0cdfd7dd0e2ce56dfa4c0b0d9590e98b256963a7f7d3f579be94c22f6d","canonical_bare":exact_shapes(),"finite_gas":products(),"gibbs_conditional":gibbs(),"laplace":laplace(),"status":"PASS"},sort_keys=True))
