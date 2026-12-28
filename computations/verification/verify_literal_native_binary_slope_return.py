#!/usr/bin/env python3
"""Exact BGS 41-power guards plus finite physical-model transfer and DPP/Slater checks.
No large matrix diagonalization is substituted for the theorem at huge native levels.
"""
from fractions import Fraction as Q
from itertools import combinations
import math,json
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import sqrtm

def need(ok,msg):
 if not ok: raise ArithmeticError(msg)

def guards():
 p=41;pi=Q(314159,100000);nu=Q(9,10);amp=Q(1151,1000);memo=[];count=0
 exp116=sum(Q(116**k,math.factorial(k)) for k in range(260)); need(exp116>5*41**30,'rigorous logarithm guard')
 need(Q(361,100)**2*pi*pi>128,'mixture constant');wf=Q(34,100000);need(wf**2*41**5>Q(361,100)**2,'fast clock fair-mask error')
 arg=[]
 for n in range(5,32):
  N=41**n; T=5*N//41;s=Q(N,10**80)
  for L,eps,b0,beta0,e0,mem,limit in [(31,Q(1,640),292,Q(7,10**6),Q(284,10**7),4,Q(65,1000)),(30,Q(1,10000),3412,Q(136,10**10),Q(86,10**9),5,Q(5,1000))]:
   if n>L:continue
   w=(1/eps+2*117/(1-eps))/3;beta=s*s*N*Q(1325,1000)*w*w/(2*nu*nu)
   need(T<exp116 and s*amp<Q(1,2) and (amp*s)**3*T/(3*eps)<1-nu,'native actual-gauge and cubic guards');need(w<b0 and beta<beta0,'number of actual bad barriers')
   # Use the actual finite rank profile, with both a geometric and direct finite guard.
   e=Q(40,41)*sum(min(beta,Q(1,41**j)) for j in range(n))+Q(1,N)
   eall=Q(40,41)*(mem*beta0+Q(1,41**mem)/(1-Q(1,41)))+Q(1,41**5)
   need(e<=eall and eall<e0,'genuine complete multiplicity on bad barriers')
   room=limit-wf-2*Q(41,5)*eps;need(room>0 and room**2>4*Q(361,100)**2*eall,'complete fair-mask error, both dropped sides');count+=1
 H=Q(41**5,5);R=1024
 ln2lower=sum(2*Q(1,3)**(2*j+1)/(2*j+1) for j in range(6));need(ln2lower>Q(69,100),'ln 2 lower bound');need(2*(1-ln2lower)/(3*pi**6)<Q(15,1000)**2,'sine far-field variance constant')
 b=Q(553,100000);tv=Q(213,10000);need(b**3>((1+4/pi)**3*Q(15,1000)/R**2),'local bit truncation error');need(tv**2>32*R/(pi*(H-4*R)),'spatial block trace norm and TV')
 upper=(Q(1,2)+b)**2+2*b+tv;need(upper<Q(29,100),'complete reference upper bound')
 return count,str(upper)

def arcs(x,p):
 # Supports may coincide; aggregate exactly, including rational partial intertwiners.
 u,inv=np.unique(x%(2*np.pi),return_inverse=True);w=np.zeros(len(u));np.add.at(w,inv,p);ans=[]
 for j,lo in enumerate(u):
  hi=u[(j+1)%len(u)]+(2*np.pi if j==len(u)-1 else 0);off=min(1e-12,(hi-lo)*1e-7)
  ans.append([brentq(lambda t:float(w@(1/np.tan((t-u)/2)))-s,lo+off,hi-off,xtol=5e-15,rtol=1.5e-15) for s in (1,-1)])
 return np.array(ans)

def symmetry(A,B):
 cut=sorted(np.r_[0.,2*np.pi,A.ravel()%(2*np.pi),B.ravel()%(2*np.pi)]);h=np.diff(cut);mid=.5*(cut[1:]+np.array(cut[:-1]));
 def loc(C):return np.any([((mid-a)%(2*np.pi))<b-a for a,b in C],axis=0)
 return float(h@(loc(A)^loc(B)))/(2*np.pi)

def transfer():
 rng=np.random.default_rng(4110091);nd=nm=0
 for n in (3,5,8,11,19):
  for rep in range(10):
   x=np.sort(rng.uniform(0,2*np.pi,n));
   if rep%3==0:x[1:3]=x[0]
   delta=rng.uniform(-.07,.07,n);A=arcs(x,np.ones(n)/n);B=arcs(x+delta,np.ones(n)/n)
   need(symmetry(A,B)<=np.sum(abs(delta))/np.pi+1.e-10,'two true crossing lists spectral transport at dark collision');nd+=1
   z=np.sort(rng.uniform(0,2*np.pi,n));p=rng.dirichlet(np.ones(n));s=rng.dirichlet(np.ones(n));
   for e in (.0003,.007,.08):
    AA=arcs(x,p);BB=arcs(np.r_[x,z],np.r_[(1-e)*p,e*s]);need(symmetry(AA,BB)<=8*math.sqrt(2*e)/np.pi+1.e-10,'actual changed-observer color error');nm+=1
 return nd,nm

def slater():
 rng=np.random.default_rng(770991);qnum=pp=0
 for n in (3,4,5,7):
  for trial in range(7):
   Q0=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];r=rng.uniform(.09,.9,n);K=Q0@np.diag(r)@Q0.conj().T
   # Local block deletion then small shrinkage, so marginals exactly retained.
   k=n//2;L=K.copy();L[:k,k:]=0;L[k:,:k]=0
   def one(M):
    e,U=np.linalg.eigh(M);V=np.r_[U@np.diag(np.sqrt(e))@U.conj().T,U@np.diag(np.sqrt(1-e))@U.conj().T];prob=np.zeros(2**n)
    for sub in combinations(range(2*n),n):
     mask=sum(1<<j for j in sub if j<n);prob[mask]+=abs(np.linalg.det(V[list(sub),:]))**2
    return V,prob
   V,a=one(K);W,b=one(L);need(abs(a.sum()-1)<2e-13 and abs(b.sum()-1)<2e-13,'purified Slater probability')
   tv=.5*sum(abs(a-b));fid=abs(np.linalg.det(V.conj().T@W))**2;tr=np.linalg.norm(K-L,ord='nuc');proj=np.linalg.norm(V@V.conj().T-W@W.conj().T,ord='fro')**2/2
   need(tv**2<=1-fid+1e-12 and 1-fid<=proj+1e-12 and proj<=4*tr+1e-12,'independent exact configuration vs rank-two pure density bound');qnum+=1
   p=(a.reshape(2**(n-k),2**k));prod=p.sum(axis=1)[:,None]*p.sum(axis=0)[None,:];need(np.max(np.abs(prod.ravel()-b))<2e-13,'actual block null marginals factor')
   pp+=2**n
 return qnum,pp
if __name__=='__main__':
 n,s=guards();d,m=transfer();a,b=slater();print(json.dumps(dict(exact_literal_guard_cases=n,reference_rational_upper=s,Clark_transport_cases=d,contamination_cases=m,independent_Slater_DPP_pairs=a,explicit_sample_events=b,scope='native bounds from exact previously proved barriers; no full tower limit'),sort_keys=True))
