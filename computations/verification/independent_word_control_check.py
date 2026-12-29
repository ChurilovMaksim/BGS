#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize: raise SystemExit('refuses optimized Python')
import math, json, itertools as it
import numpy as np
import scipy.linalg as la
from collections import Counter
from fractions import Fraction as Q
out=Counter()
def ck(b,k):
 if not b: raise RuntimeError(k)
 out[k]+=1
# No combinatorial stack reducer: evaluate words in integral SL2. Distinct
# images rigorously suffice for each finite noncentralizer and Gram case.
I=(1,0,0,1); u=(1,4,0,1); v=(1,0,4,1)
def inv(x):a,b,c,d=x;return (d,-b,-c,a)
def mul(x,y):a,b,c,d=x;e,f,g,h=y;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def pr(h):return (1,4*h,0,1)
def words(n):
 yield (),I
 last=[((),I)];mp={1:u,-1:inv(u),2:v,-2:inv(v)}
 for l in range(1,n+1):
  last=[(w+(k,),mul(x,mp[k])) for w,x in last for k in mp if not w or w[-1]!=-k]
  yield from last
for w,x in words(5):
 for d in (-4,-1,1,6):
  Y=mul(mul(inv(x),pr(d)),x); orb={mul(mul(pr(h),Y),pr(-h)) for h in range(-4,6)}
  ck(len(orb)==(10 if any(abs(s)==2 for s in w) else 1),'integer SL2 conjugate orbit vs axial exception')
# Direct finite joint-state evolution under state-dependent noncommuting Pauli
# schedules, including repeated physical phases, with two principal physical
# blocks or every individual vector chosen adversarially within a double cell.
I2=np.eye(2); sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
word_err=0;badorder=badtime=0
for n in [3,5,7]:
 ts=np.arange(n)*2*np.pi/n;ts[1]=ts[0];U=np.diag(np.exp(1j*ts));G=np.kron(U,I2); eye=np.eye(2*n); nT=31
 f=np.array([[np.exp(2j*np.pi*a*b/n)/n**.5 for b in range(n)] for a in range(n)]); X=f@np.diag(np.cos(2*np.pi*(np.arange(n)+.31)/n))@f.conj().T
 for aa in [0,1,2]:
  if aa==0: e0=np.eye(n,dtype=complex)[:,0]
  elif aa==1:e0=(np.eye(n)[:,0]+1j*np.eye(n)[:,1])/2**.5
  else:e0=np.eye(n,dtype=complex)[:,2]
  lam=U[0,0] if aa<2 else U[2,2];ket=np.kron(e0,np.array([2,1j])/5**.5);nX=la.norm(X,2)
  for L in [2,3,5]:
   h=la.norm(X@e0)**2/L+2*sum((1-d/L)*abs(np.vdot(X@e0,np.linalg.matrix_power(U,d)@X@e0))/L for d in range(1,L))
   for start in [-2,1]:
    for bits in it.product([-1,1],repeat=L):
     row=np.zeros(2*n,complex)
     for j in range(L):
      D=bits[j]*sig[(aa+j+int(bits[j]>0))%3]; hlock=start+j+1
      row+=np.kron(np.linalg.matrix_power(U,-hlock)@X@e0*(lam**hlock),D@np.array([2,1j])/5**.5)/L
     ck(la.norm(row)**2<=h+1e-12,'exhaustive sign-program statewise joint row bound')
   P=E=bad=bo=good=eye.copy(); T=3*L+1;D0=2.;gn=np.linalg.matrix_power
   for j in range(T):
    # While iterating, pick the next signed Pauli from the actual past echo.
    echo=gn(G,-j)@P; num=(np.vdot(ket,echo@ket)*np.exp(.71j*j)).real
    A0=sig[(j+aa)%3]*(1 if num>=0 else -1); Tst=sig[(2*j+aa+1)%3];H=np.kron(np.eye(n),A0)+np.kron(X,Tst);H0=np.kron(np.eye(n),A0)
    W=la.expm(1j*H/nT); Q0=la.expm(1j*H0/nT); P=W@G@P
    Tj=gn(G,-j-1)@W@gn(G,j+1);E=Tj@E;bad=bad@Tj;bo=(gn(G,-j)@W@gn(G,j))@bo;good=Q0@good
    lhs=la.norm((E-good)@ket);br=(j+1)//L
    up=br*(L/nT*h**.5+math.exp(D0*L/nT)*(D0*L/nT)**2)+2*D0*((j+1)%L)/nT
    ck(lhs<up+3e-13,'noncommuting statewise every prefix, incomplete block')
    actual=gn(G,-j-1)@P
    err=la.norm(actual-E,2);word_err=max(err,word_err);ck(err<2e-13,'independent lab vs interaction on adaptive Pauli program')
    badorder+=la.norm(bad-actual,2)>.0005; badtime+=la.norm(bo-actual,2)>.0005
ck(badorder>100 and badtime>190,'both reversed chronology and dropped +1 offset fail')
# scalar exponents exactly with small and physical tower dimensions.
for n in [3,5,41,1681,68921]:
 for c in [Q(-5,7),Q(-1,103),Q(0),Q(13,11)]:
  tau=Q(1,10**80);ck(n*(tau+c/n**2)==n*tau+c/n,'physical schedule strength exact including negative dates')
print(json.dumps({'tests':dict(out),'scope':'finite independent support, not a BGS law','largest_interaction_residual_bound':'3e-13','reversed_order_witnesses':int(badorder),'wrong_offset_witnesses':int(badtime)},sort_keys=True))
