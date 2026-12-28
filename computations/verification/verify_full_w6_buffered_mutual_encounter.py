#!/usr/bin/env python3
'''Finite buffer geometry, exact factorized inclusion-exclusion and full-period reroot checks. No asymptotic inference by numerics.'''
if not __debug__: raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from fractions import Fraction as Q
from itertools import product,combinations
import json,math
import numpy as np

def ck(ok,why):
 if not ok: raise ArithmeticError(why)
def metric(x,y):return np.max(abs((np.asarray(x)-np.asarray(y)+.5)%1-.5),axis=-1)
def geom():
 rng=np.random.default_rng(411872);ct=0;worst=0
 for delta in (.06,.085):
  r=delta/100;P=math.ceil(1/r);grid=lambda x:((np.rint(np.asarray(x)*P).astype(int))%P)/P
  for _ in range(100):
   x=(.1+rng.uniform(-.035,.035,(17,2)))%1;y=(.55+rng.uniform(-.035,.035,(13,2)))%1;S=np.unique(grid(x),axis=0);ds=lambda a:np.min(metric(a[:,None,:],S[None,:,:]),axis=1)
   d0=float(np.min(metric(x[:,None,:],y[None,:,:])));ck(d0>=delta and max(ds(x))<r and min(ds(y))>=delta-r,'actual finite nearest-grid coverage of every far shore point');ct+=1
   # On the two buffered support exteriors, each cutoff has an actual margin; not just disjoint apparent colors.
   z=rng.uniform(size=2);v=(z+rng.uniform(-r,r,2))%1
   for _ in range(20):
    S=grid(rng.uniform(size=(15,2)));d1=float(ds(z[None,:])[0]);d2=float(ds(v[None,:])[0]);ck(abs(d1-d2)<=metric(z,v)+1e-14,'distance-to-fixed-set exactly 1-Lipschitz')
    ck(d1>4.25*r or d2<5.75*r,'one shore has fixed exterior margin at a close encounter');ck(d2>4.25*r or d1<5.75*r,'same margin for both orientations');ct+=2
  # Adversarial support boundaries and torus seam.
  S=np.array([[0.,0.]]);x=np.array([4.25*r,0]);y=np.array([5.75*r,0]);ck(metric(x,y)>r and abs(metric(x,S[0])-4.25*r)<1e-14,'strict remaining gap at the buffer equalities')
 return ct

def exact_union():
 rng=np.random.default_rng(411873);ct=0
 # Gaussian-rational pair arithmetic via exact Fraction real/imag two-vector.
 mul=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]);add=lambda a,b:(a[0]+b[0],a[1]+b[1]);con=lambda a:(a[0],-a[1]);scl=lambda a,s:(a[0]*s,a[1]*s);zero=(Q(0),Q(0))
 def total(xs):
  s=zero
  for v in xs:s=add(s,v)
  return s
 for n,k in ((3,2),(4,5),(7,6)):
  for _ in range(20):
   beta=[(Q(int(a),11),Q(int(b),13))for a,b in rng.integers(-10,11,(n,2))];a=[[Q(int(x),17)for x in rng.integers(0,18,n)]for _ in range(k)];b=[[Q(int(x),19)for x in rng.integers(0,20,n)]for _ in range(k)]
   G=lambda i,x,y:a[i][x]*b[i][y]
   M=lambda x,y:1-math.prod(1-G(i,x,y)for i in range(k))
   lhs=total(scl(mul(beta[x],con(beta[y])),M(x,y))for x in range(n)for y in range(n));rhs=zero
   for r in range(1,k+1):
    for J in combinations(range(k),r):
     A=total(scl(beta[x],math.prod(a[i][x]for i in J))for x in range(n));B=total(scl(beta[y],math.prod(b[i][y]for i in J))for y in range(n));rhs=add(rhs,scl(mul(A,con(B)),(-1)**(r+1)));ct+=1
   ck(lhs==rhs,'all factorized signed inclusion-exclusion terms sum to full union including diagonal')
   sym=lambda x,y:1-math.prod((1-G(i,x,y))*(1-G(i,y,x))for i in range(k));z=total(scl(mul(beta[x],con(beta[y])),sym(x,y))for x in range(n)for y in range(n));ck(z[1]==0,'two orientation exact real full signed union');ct+=1
 # Plateau error controls, including fixed hard replace and enormous raw mass scaling not obtained by merely polynomial error.
 E=Q(1,10**40)
 for m in (1,5,21):
  gs=[(1-E)**(2*m),Q(1,3),Q(1,7)];M=1-math.prod(1-x for x in gs);ck(1-M<=2*m*E,'one far witness pair covers complete union');ct+=1
  gs=[E,Q(1,3)*E,E**2,Q(0)];M=1-math.prod(1-x for x in gs);ck(0<=M<=len(gs)*E,'all close witnesses tiny before hard replacement');ct+=1
 return ct

def reroot():
 L=((3,-4),(-2,3));prod=lambda A,B:tuple(tuple(sum(A[i][k]*B[k][j]for k in range(2))for j in range(2))for i in range(2));mv=lambda A,x:tuple(sum(A[i][j]*x[j]for j in range(2))%1 for i in range(2));P=((1,0),(0,1));ct=0;rows=[]
 for m in (1,2,3):
  P=prod(P,L);a,b=P[0][0]-1,P[0][1];c,d=P[1][0],P[1][1]-1;det=a*d-b*c;inv=((Q(d,det),Q(-b,det)),(Q(-c,det),Q(a,det)));z=(Q(0),Q(0));gen=[tuple(inv[i][j]%1 for i in range(2))for j in range(2)];seen={z};roots=[z]
  for x in roots:
   for g in gen:
    y=tuple((u+v)%1 for u,v in zip(x,g))
    if y not in seen:seen.add(y);roots.append(y)
  ck(len(roots)==abs(det),'exact actual bare full-period root cardinal')
  tor=lambda a,b:max(min((x-y)%1,(y-x)%1)for x,y in zip(a,b));orbit={}
  for x in roots:
   a=[];y=x
   for _ in range(m):a.append(y);y=mv(L,y)
   ck(y==x,'mandatory proper repeats retained in full root list');orbit[x]=a
  # Arbitrary reroot-invariant exact Gaussian-rational amplitudes, independent of geometry.
  ids={x:min(orbit[x])for x in roots};uniq=sorted(set(ids.values()));base={x:(Q((i%5)-2,7),Q((i%7)-3,11))for i,x in enumerate(uniq)};beta={x:base[ids[x]]for x in roots}
  for delta in (Q(1,17),Q(2,11),Q(1,4)):
   s=[Q(0),Q(0)];a=[Q(0),Q(0)]
   for x in roots:
    for y in roots:
     ds=[tor(u,v)for u in orbit[x]for v in orbit[y]];d0=min(ds);n=sum(d<delta for d in ds);K=Q(0) if d0>=delta else(Q(1) if d0<=delta/3 else (delta-d0)/(delta-delta/3));x0,x1=beta[x];y0,y1=beta[y];term=(x0*y0+x1*y1,x1*y0-x0*y1)
     ck((n>0)==(d0<delta),'exact positive witness denominator at support')
     for i in (0,1):
      s[i]+=term[i]*K
      if tor(x,y)<delta:
       ck(n>0,'aligned witness necessarily positive');a[i]+=m*m*term[i]*K/n
     ct+=1
   ck(s==a and s[1]==0,'exact independently rerooted m²/n identity preserving repeats, symmetry, and signed phases')
  rows.append((m,len(roots),len(uniq)))
 return ct,rows
if __name__=='__main__':print(json.dumps({'status':'PASS','buffer_geometry':geom(),'exact_signed_union':exact_union(),'exact_full_period_reroot':reroot(),'scope':'finite checks only; equality uses actual analytic W6 cancellation; not sharp encounter or BGS limit'},sort_keys=True))
