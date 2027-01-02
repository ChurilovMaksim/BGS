if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import comb
from collections import defaultdict, Counter
from itertools import product
import json

def require(x,lab):
 if not x: raise RuntimeError(lab)
def add(P,k,v):
 if v:
  P[k]+=v
  if not P[k]:del P[k]
def comps(s,k):
 if k==1:yield (s,);return
 for i in range(s+1):
  for x in comps(s-i,k-1):yield(i,*x)
def ways(n,p,d):
 return comb(p-n*d+n-1,n-1) if n>0 and p>=n*d else int(n==0 and p==0)
def raw(k,r,d,cap):
 # graph mask size / multiplicity and signed Gram entry, direct from projected vectors
 V=[(F((k-r)**2,k*k)*comb(k,r),r,0,0,k-r), (F((r+1)**2,k*k)*comb(k,r+1),r+1,0,0,k-r-1),
    (-F(k-r,k)*comb(k,r),r,0,1,k-r-1),(-F(k-r,k)*comb(k,r),r,1,0,k-r-1)]
 if r>0 and k-r>0:V.append((F(r*(k-r),k*k)*comb(k,r),r-1,1,1,k-r-1))
 if r+1>0 and k-r-1>0:V.append((F((r+1)*(k-r-1),k*k)*comb(k,r+1),r,1,1,k-r-2))
 P=defaultdict(F)
 for w,n11,n10,n01,n00 in V:
  for p in range(k*d,cap+1):
   for e in comps(p-k*d,4):
    a11=e[0]+n11*d;a10=e[1]+n10*d;a01=e[2]+n01*d;a00=e[3]+n00*d
    W=ways(n11,a11,d)*ways(n10,a10,d)*ways(n01,a01,d)*ways(n00,a00,d)
    add(P,(p,a11+a10,a11+a01),w*W)
 return P

def mulR(P,cap):
 Q=defaultdict(F)
 for (p,a,b),w in P.items():
  add(Q,(p,a,b),w)
  for m in range(1,cap-p+1):
   for j in range(m):
    for u,v in product(range(2),repeat=2):add(Q,(p+m,a+j+u,b+j+v),w*(-1)**(u+v))
 return Q

def rects(k,r,d):
 l=k-r; z=F(comb(k-1,r),k)
 # scalar, p shift, j shift, A pole, B pole, increment h
 return [(z*l,k*d+1,r*d,l+1,r+1,1),(z*(r+1),k*d+1,(r+1)*d,l,r+2,1),
         (z*k,k*d,r*d,l,r+1,d),(-z*k,k*d+1,r*d+1,l,r+1,d-1)]
def row_coeff(rec,cap):
 z,p0,j0,l,r,h=rec
 P=defaultdict(F)
 for p in range(p0,cap+1):
  for j in range(j0,j0+p-p0+1):
   w=z*comb(j-j0+r-1,r-1)*comb(p-p0-j+j0+l-1,l-1)
   for a,b in product(range(2),repeat=2):add(P,(p,j+h*a,j+h*b),w*(-1)**(a+b))
 return P

def exact_H(P,N,cap,shift):
 l0,u,v=shift
 Q=defaultdict(F)
 for (p,a,b),w in P.items():
  p+=l0;a+=u;b+=v
  if a+b<=N and p<=cap:add(Q,p,w*a*b)
  if a+b<N and p+N-a-b<=cap:add(Q,p+N-a-b,w*(N-a)*(N-b))
 return Q

def row_H(rec,N,cap,shift,wrong=False):
 z,p0,j0,l,r,h=rec; l0,u,v=shift;Q=defaultdict(F)
 def f(t): return comb(t-(p0-j0)+l-1,l-1) if t>=p0-j0 else 0
 def g(j): return comb(j-j0+r-1,r-1) if j>=j0 else 0
 for m in range(cap+1):
  for j in range(0,N+1):
   for a,b in product(range(2),repeat=2):
    s=2*j+u+v+h*(a+b)
    val=g(j) if s<=N else g(N-j-h*(a+b)-(0 if wrong else u+v))
    add(Q,m,z*f(m-l0-j)*(-1)**(a+b)*(j+u+h*a)*(j+v+h*b)*val)
 return Q

counts=Counter();adv=Counter()
for k in range(2,7):
 for r in range(k):
  for d in (1,2,3):
   cap=min(23,k*d+10)
   P=mulR(raw(k,r,d,cap),cap);Q=defaultdict(F)
   for rec in rects(k,r,d):
    for i,w in row_coeff(rec,cap).items():add(Q,i,w)
   require(P==Q,('discrete',k,r,d));counts['exact_duration_coefficients']+=len(P);counts['exact_duration_cases']+=1
   for N in (7,11,15,20):
    for shift in ((0,0,0),(2,1,0),(3,2,1),(4,1,2)):
     for rec in rects(k,r,d):
      P0=row_coeff(rec,cap);a=exact_H(P0,N,cap,shift);b=row_H(rec,N,cap,shift)
      require(a==b,('row',k,r,d,N,shift,rec,a,b));counts['exact_row_cases']+=1;counts['exact_row_outputs']+=len(a)
      if shift[1]+shift[2]>0 and b!=row_H(rec,N,cap,shift,True):adv['wrong_shift_reflection']+=1
print(json.dumps({'counts':dict(counts),'adverse':dict(adv),'pass':True},sort_keys=True))
