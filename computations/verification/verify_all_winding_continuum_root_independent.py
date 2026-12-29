#!/usr/bin/env python3
"""Independent exact winding-character phases, twisted affine gluing, and actual finite all-character Parseval."""
from fractions import Fraction as F
from itertools import product
from random import Random
import numpy as np
from verify_stationary_defect_islands_independent import F0,d1,d2,mm,mv
def need(k,m):
 if not k:raise RuntimeError(m)
def inv(M):
 a,b=M[0];c,d=M[1];t=a*d-b*c;return [[F(d,t),F(-b,t)],[F(-c,t),F(a,t)]]
def powm(A,m):
 B=[[1,0],[0,1]]
 for _ in range(m):B=mm(A,B)
 return B
def minusI(A):return [[A[i][j]-int(i==j) for j in range(2)] for i in range(2)]
def mod(x):return x%1
def wind():
 L=[[3,-4],[-2,3]];T=[[3,2],[4,3]];r=Random(42);c=0;z=0
 for m in range(3,24):
  IL=inv(minusI(powm(L,m)));IT=inv(minusI(powm(T,m)))
  for _ in range(40):
   X=mv(IL,[r.randrange(-1000,1001),r.randrange(-1000,1001)]);theta=[mod(t) for t in mv(IT,[r.randrange(-300,301),r.randrange(-300,301)])]
   xs=[X];tt=[theta]
   for i in range(m):
    xs.append(mv(L,xs[-1]));tt.append([mod(t) for t in mv(T,tt[-1])])
   n=[a-b for a,b in zip(xs[-1],X)];need(all(x.denominator==1 for x in n) and tt[-1]==theta,'cyclic root and characteristic')
   nq,np0=n;Q=[x[0] for x in xs[:-1]];ell=[F(0)]*m;ell[-1]=-3*nq
   k=[d1(Q[i],Q[i-1]+ell[i-1])+d2(Q[(i+1)%m],Q[i]+ell[i]) for i in range(m)]
   need(k[0]==np0 and k[-1]==2*nq and all(not x for x in k[1:-1]),'exact winding defects')
   u=sum(k[i]*tt[i][1]-ell[i]*tt[i][0] for i in range(m))
   v=theta[0]*nq+theta[1]*np0
   need((u-v).denominator==1,'wrong actual full-character winding twist')
   b=sum(F0(Q[(i+1)%m],Q[i]+ell[i])-k[i]*Q[i] for i in range(m))
   s=sum(F0(xs[i+1][0],xs[i][0]) for i in range(m))-np0*(Q[0]+nq/2)
   need((b-s-nq*np0/2).denominator==1,'odd-winding scalar parity error');c+=1
   for i in range(m):
    need((tt[(i+1)%m][0]-3*tt[i][0]-2*tt[i][1]).denominator==1,'chart representative twist')
    need((tt[(i+1)%m][1]-4*tt[i][0]-3*tt[i][1]).denominator==1,'image alias compatibility')
    z+=2
 return c,z
def fd_group():
 L=[[3,-4],[-2,3]];T=[[3,2],[4,3]];r=np.random.default_rng(16);outs=[]
 for m in (2,3,4):
  A=minusI(powm(L,m));B=minusI(powm(T,m));Id=inv(A);Jd=inv(B);det=int(abs(A[0][0]*A[1][1]-A[0][1]*A[1][0]))
  def enum(I):
   e=[(F(0),F(0))];rep={(F(0),F(0)):(0,0)}
   for q in e:
    n=rep[q]
    for k in (0,1):
     v=tuple(mod(q[t]+I[t][k]) for t in range(2))
     if v not in rep:rep[v]=(n[0]+int(k==0),n[1]+int(k==1));e.append(v)
   return rep
  reps=enum(Id);chi=list(enum(Jd))
  need(len(chi)==len(reps)==det,'actual compatible full winding count')
  ff=np.exp(2j*np.pi*np.array(list(chi),float)@np.array(list(reps.values()),float).T);y=r.standard_normal(det)+1j*r.standard_normal(det)
  need(np.max(abs(ff@ff.conj().T-det*np.eye(det)))<3e-7*det and abs(np.linalg.norm(ff@y)**2/det-np.linalg.norm(y)**2)<1e-8*det,'actual full-character normalized Parseval');outs.append(det)
 return outs
if __name__=='__main__':print('PASS exact winding chart phases and deck/alias compatibilities',wind(),'; actual full finite character group/Parseval cardinalities',fd_group())
