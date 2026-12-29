#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('requires assertions')
import math,json,itertools
from collections import Counter
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(632917);C=Counter();S={}
def ck(t,k):
 if not t: raise AssertionError(k)
 C[k]+=1
def maxv(k,x):S[k]=max(S.get(k,0.),float(x))
# Full rare-cloud construction, carrying bulk and all foreign pairs, not just
# an abstract Gram identity. Arbitrary simple tiny jitter, deterministic centers.
clouds=[[(0,1),(.71,2),(1.6,.5)],[(0,.5),(.417,1.5)]]
tests=[(.07,0),(.32,.43),(.51,.89),(.411,1.6),(.73,0),(.21,-1),(.81,1.18),(1.17,-.37)]
for m in (30,50,80,120):
 n=m*m;u=int(sum(m*a for ks in clouds for x,a in ks));d=n-u;bulk=n/d*(np.arange(d)+.2591)
 plant=[];gg=[]
 for li,ls in enumerate(clouds,1):
  g=np.concatenate([(n*li/3+x)+np.linspace(-1,1,int(m*a))/(11*m*m) for x,a in ls]);plant.extend(g);gg.append(g)
 p=np.array(plant);full=np.sort(np.r_[bulk,p]);ck(len(np.unique(full))==n,'arbitrary weighted two-cloud examples have exactly n simple angles')
 # Foreign bulk/plant mass via sorted neighborhood vs a deterministic local count cap.
 for h,b in tests:
  f=lambda x:np.maximum(1-abs(x-b)/h,0.);target=sum(a*aa*f(y-x) for li in clouds for x,a in li for y,aa in li);intra=sum(f(g[:,None]-g[None,:]).sum()/n for g in gg);foreign=sum(f(g[:,None]-j[None,:]).sum()/n for g in gg for j in gg if g is not j)
  bg=d/n*sum(f(l*n/d) for l in range(-5,6));bglimit=sum(f(l) for l in range(-5,6));rhs=target+bglimit
  r=abs(b)+h+2; ext=np.r_[full[-int(2*r+5):]-n,full,full[:int(2*r+5)]+n];total=sum(f(ext[np.searchsorted(ext,x+b-h,'left'):np.searchsorted(ext,x+b+h,'right')]-x).sum() for x in full)/n
  cross=total-bg-foreign-intra;bound=2*(math.ceil(2*h/(n/d))+1)*u/n
  ck(abs(intra-target)<=(sum(sum(a for _,a in ks)**2 for ks in clouds))*2/(11*h*m*m)+1e-10,'rounded integer cloud self-pairs reconstruct every prescribed motif displacement, including nonzero offsets')
  ck(foreign==0 and -1e-9<cross<=bound+1e-9,'all foreign and both bulk/cloud pair orientations directly controlled')
  ck(abs(total-rhs)<=abs(bg-bglimit)+abs(intra-target)+bound+1e-9,'complete occupied-circle raw pair measure near specific target plus cloud sum')
# Windowed count-weight identity independently on finite cyclic group, all
# pair separations, and tail split from exactly averaged origin chambers.
for n in (17,29,53,91):
 for tr in range(7):
  vals=rng.multinomial(n,rng.dirichlet(np.ones(n)*.37));pairs=np.array([vals@np.roll(vals,t) for t in range(n)])
  for ell in (3,5,8):
   X=np.array([np.roll(vals,-s)[:ell] for s in range(n)]);cnt=X.sum(1);J=np.arange(ell)
   for T in (0,2,4,8):
    xx=X[cnt>T]; yy=X[cnt<=T];H=xx.T@xx;L=yy.T@yy;ck(np.array_equal(H+L,pairs[(J[:,None]-J[None,:])%n]),'whole ordered-pair mask = rare Gram plus truncated target Gram')
    for t in range(ell):ck(np.diag(H+L,t).sum()==(ell-t)*pairs[t],'translated endpoint taper with multiple atoms')
# Independent graph separation: a nonnegative vector supporting no forbidden
# pair must live on one edge or vertex, so trace≥off sum if so decomposable.
for q in range(4,17):
 S0={0,1,q-1};
 for mask in range(1,1<<min(q,10)):
  V=[j for j in range(q) if mask>>j&1]
  if all((i-j)%q in S0 for i in V for j in V):
   ck(len(V)<=2,'triangle-free cycle on support of any nonnegative Cholesky column')
   for a in range(1,4):
    x=np.array([a if j==V[0] else 5-a if j in V else 0 for j in range(q)]);M=np.outer(x,x);ck(M.trace()>=M.sum()-M.trace(),'nonnegative clique column spends at least its offdiagonal mass on the diagonal')
 for b in (Q(1,5),Q(1,2),Q(11,20),Q(3,5)):
  c=np.zeros(q);c[0]=1;c[1]=c[-1]=float(b);D=np.array([np.roll(c,j) for j in range(q)]); eig=np.linalg.eigvalsh(D);psi=1-2*float(b)* (1.0 if q%2==0 else math.cos(math.pi/q));ck(abs(eig[0]-psi)<2e-14,'PSD threshold on every cycle vs stricter nonnegative-column threshold')
  if b<=Q(1,2):
   G=(1-2*float(b))*np.eye(q)
   for j in range(q):
    v=np.zeros(q);v[j]=v[(j+1)%q]=1;G+=float(b)*np.outer(v,v)
   ck(np.allclose(D,G),'constructive CP decomposition at and below sharp threshold')
  if q==5 and b==Q(3,5): ck(min(eig)>0 and D.trace()<D.sum()-D.trace(),'doubly positive witness cannot be a recession profile')
# Trace invisible reserve: no shape assumptions, fixed bound r*first count
# at every time or conditional phase even if all the edits coincide.
for n in (401,1681,6241):
 for r in (3,7,11,17):
  pts=rng.integers(0,n,r);bad=np.zeros(n,int);np.add.at(bad,pts,1)
  for ell in (1,3,7,15):
   hit=sum(np.roll(bad,j) for j in range(ell));ck(int(hit@hit)<=r*r*ell and hit.sum()==r*ell,'finite worst-case normalized square reserve bound after exact correcting labels')
# Frequency spike hidden at origin = inverse-space Lebesgue defect by long
# positive block clouds, discrete exact self-overlap and controlled testing.
for T,M in itertools.product((9,28,63),(4,9,16)):
 length=T*M;v=np.arange(-length+1,length)/M; coeff=(length-np.abs(np.arange(-length+1,length)))/(T*M*M)
 for h in (.2,.71,1.37,2.4):
  for b in (-2.01,-.4,0,.7,1.5):
   f=np.maximum(1-abs(v-b)/h,0);actual=coeff@f;ck(abs(actual-h)<=4/M + (abs(b)+h)/T*(h+4/M)+1e-12,'diffuse Lebesgue hidden mass from positive finite clouds, correct inverse of spectral DC atom')
print(json.dumps({'scope':'Finite interface controls; no genuine BGS or full asymptotic formalization.','counts':dict(C)},sort_keys=True,indent=2))
