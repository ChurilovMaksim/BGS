"""Finite equal-clock structural torus and independently normalized signed arrays, no finite Wishart/etc substitutions for W6."""
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit("finite verifier requires unoptimized Python")
import json,math
from collections import Counter
import numpy as np
from fractions import Fraction as Q
C=Counter();M={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def err(k,x,b):
 v=float(np.max(np.abs(x)));M[k]=max(M.get(k,0),v);ck(k,v<b)
S=(3,4,2,3);I=(1,0,0,1);rng=np.random.default_rng(6251962)
def mat(A,B):
 a,b,c,d=A;x,y,z,w=B
 return a*x+b*z,a*y+b*w,c*x+d*z,c*y+d*w
def period(m):
 T=I
 for k in range(m):T=mat(S,T)
 a,b,c,d=T;a-=1;d-=1;det=a*d-b*c
 return abs(det),(d,-b,-c,a)
def enumerateG(m):
 D,(a,b,c,d)=period(m);vs=[(0,0)];seen=set(vs)
 for x,y in vs:
  for s,t in [(a,c),(b,d)]:
   z=((x+s)%D,(y+t)%D)
   if z not in seen:seen.add(z);vs.append(z)
 ck('entire-exact-S-periodic-group',len(vs)==D)
 return D,np.array(vs),{v:i for i,v in enumerate(vs)}
def pulse(m):
 D,(a,b,c,d)=period(m);x,y=a%D,c%D;ls=[]
 for i in range(m):
  ls.append((x,y));x,y=(3*x+4*y)%D,(2*x+3*y)%D
 ck('periodic-Green-pulse-closes', (x,y)==ls[0]);return D,ls
for m in list(range(2,27))+[32,43,61,83,147,200]:
 D,ls=pulse(m);k=m//2;current={(0,0)}
 if k<=13:
  for v,w in ls[:k]:
   new={((x+v)%D,(y+w)%D) for x,y in current};ck('binary-homoclinic-DAG-disjoint',not current&new);current|=new
  ck('binary-homoclinic-full-cardinality',len(current)==2**k)
 else:
  import random
  rd=random.Random(632*m);found={}
  for j in range(250):
   n=rd.getrandbits(k);s=sum(x for i,(x,y) in enumerate(ls[:k]) if n>>i&1)%D;t=sum(y for i,(x,y) in enumerate(ls[:k]) if n>>i&1)%D
   ck('large-exact-cube-no-alias',(s,t) not in found or n==found[s,t]);found[s,t]=n
 lam=3+math.sqrt(8)
 for i,(x,y) in enumerate(ls):
  dd=max(min(x,D-x),min(y,D-y))/D
  ck('physical-structural-homoclinic-envelope',dd<=3*(lam**(i-m)+lam**(-i)))
# Genuine full finite source root tori, general nonconstant positive cyclic Gibbs test weights to make the tiny-pin effects resolvable.
# The torus and true displacement/primitivity conventions are physical; source weights/marks here are explicit comparator fixtures.
for m in [2,3,4]:
 D,G,idx=enumerateG(m);perm=np.array([idx[(int(3*x+4*y)%D,int(2*x+3*y)%D)]for x,y in G]);J=np.arange(D);lc=J.copy();cid=J.copy();periods=np.zeros(D,int);V=G.copy();A=np.zeros(D)
 for i in range(m):
  u=2*np.pi*V/D;A+=.53*np.cos(u[:,0])+.41*np.sin(u[:,1]+u[:,0])+.21*np.sin(2*u[:,0]-u[:,1]);V=V@np.array([[3,2],[4,3]])%D
  lc=perm[lc];cid=np.minimum(cid,lc);periods[(periods==0)&(lc==J)]=i+1
 ck('complete-all-primitive-and-imprimitive-classes',np.all(periods>0) and np.any(periods<m) and np.any(periods==m))
 p=np.exp(A);p/=p.sum();err('exact-positive-rerooting',p-p[perm],1e-14)
 if m<=3:
  add=np.array([[idx[((int(v[0])+int(w[0]))%D,(int(v[1])+int(w[1]))%D)]for w in G]for v in G])
  _,ls=pulse(m);v=[idx[q] for q in ls];K=max(np.max(np.log(p/p[add[x]])) for x in v)+1e-12
  for x in v:ck('all-root-translation-cost',np.min(p[add[x]]/p)>=np.exp(-K))
  for r in [2,3,5,8]:
   for _ in range(35):
    ds=[0,*list(rng.integers(D,size=r-1))];W=np.prod(p[add[ds]],axis=0);best=int(np.argmax(W))
    ck('true-finite-posterior-cube-upper',W[best]/W.sum()<=(1+np.exp(-K*r))**(-m//2)+1e-14)
    for h in range(1<<(m//2)):
     anchor=best
     for i in range(m//2):
      if h>>i&1:anchor=add[anchor,v[i]]
     ck('every-summed-product-likelihood-ratio',W[anchor]/W[best]+1e-12>=np.exp(-K*r*h.bit_count()))
 # Complex mark on the actual geometric cycles: no root-specific phases are introduced within one cycle.
 if m==2:
  cycle_phase=np.exp(2j*np.pi*rng.random(D));F=cycle_phase[cid]
  for beta in [.17,.98,2.1]:
   p=np.exp(beta*A);p/=sum(p);fine_norm=coarse_norm=s2_norm=tot=good=0.;sg=np.zeros(D,complex);pos=np.zeros(D);sg2=np.zeros(D,complex);pos2=np.zeros(D);phase_fb=0
   saved=[]
   for a in range(D):
    y=add[a];phase=F*np.conj(F[y]);W2=p*p[y]*((periods==m)&(periods[y]==m)&(cid!=cid[y]));sg2[a]=sum(W2*phase);pos2[a]=sum(W2)
    for b in range(D):
     z=add[b];W=W2*p[z]*((periods[z]==m)&(cid!=cid[z])&(cid[y]!=cid[z]));raw=sum(W*phase);mass=sum(W)
     if not mass:continue
     # A deliberately separate positive-only point estimator; no argument of the signed sum is consulted.
     pick=np.argmax(W);sg[a]+=raw;pos[a]+=mass;fine_norm+=abs(raw);tot+=mass;good+=W[pick]
     feedback=np.real(np.conj(phase[pick])*raw);phase_fb+=feedback
     ck('every-fine-cell-actual-two-sign-prediction',feedback+1e-16>=2*W[pick]-mass)
     ck('every-fine-cell-variation',abs(raw)<=mass+1e-15)
     saved.append((mass,raw,a))
   coarse_norm=sum(abs(sg))/tot;s2_norm=sum(abs(sg2))/sum(pos2);fn=fine_norm/tot
   ck('whole-signed-coherence-survives-positive-feedback',fn+1e-12>=phase_fb/tot>=2*good/tot-1-2e-13)
   ck('coarse-Haar-test-optimum-equals-signed-total-variation',abs(coarse_norm-sum(np.real(np.conj(sg[i]/abs(sg[i]))*sg[i]) for i in range(D) if sg[i])/tot)<2e-14)
   ck('fine-coarse-monotonicity-original-same-law',fn+2e-13>=coarse_norm)
   coarse_sq=sum(abs(sg[i])**2/pos[i] for i in range(D) if pos[i])/tot
   fine_sq=sum(abs(s)**2/w for w,s,i in saved)/tot
   delta=sum(w*abs(s/w-sg[i]/pos[i])**2 for w,s,i in saved)/tot
   err('exact-L2-conditional-projection-difference',fine_sq-coarse_sq-delta,1e-13)
   ck('true-primitive-event-ratio',abs(s2_norm-coarse_norm)<=2*(1-tot/sum(pos2))+2e-12)
# Independently sample all spectator dates jointly, with nonreal finite character anchors. No independent per-date random vectors.
for m in [3,4,5]:
 D,G,idx=enumerateG(m);A=np.array([[3,4],[2,3]]);perm=np.array([idx[tuple(x)] for x in G@A.T%D])
 pi=np.full(D,.16/D);pi[0]+=.49;sel=int(rng.integers(1,D));j=sel
 for i in range(m):pi[j]+=.35/m;j=perm[j]
 e=np.exp(2j*np.pi*G/D);v=pi@e
 ck('same-clock-character-anchors-nontrivial',min(abs(v))>.13)
 roots=rng.choice(D,size=65536,p=pi)
 for anchor in rng.integers(D,size=14):
  old=roots.copy();point=int(anchor);candidates=np.arange(D);preds=[]
  for i in range(m):
   ch=(e[old]*np.conj(e[point])).mean(axis=0)
   z=-np.angle(ch/v)/(2*np.pi)%1;preds.append(z)
   dif=(G[candidates]/D-z+.5)%1-.5; candidates=candidates[np.max(abs(dif),axis=1)<.01]
   true=(G[point]/D-z+.5)%1-.5;ck('complex-sign-and-true-date-readout',max(abs(true))<.01)
   candidates=perm[candidates];old=perm[old];point=perm[point]
  ck('global-structural-anchor-picked-on-all-real-dates',len(candidates)==1 and candidates[0]==anchor)
# Exact soluble binary-shift comparator. Gibbs bias and low information do not imply low phase coherence by themselves.
def symbol(r,p):
 l=Q(0);w=Q(0)
 for k in range(r):
  a=p**k*(1-p)**(r-k);b=p**(r-k)*(1-p)**k;mult=math.comb(r-1,k)
  l+=mult*max(a,b);w+=mult*(a+b)
 ck('full-displacement-ordered-profile-normalization',w==1)
 return l
for r in range(2,38):
 for p in (Q(1,2),Q(11,20),Q(4,5),Q(9,10)):
  s=symbol(r,p);ck('exact-per-date-binary-optimal-posterior',Q(1,2)<=s<1)
  if p==Q(1,2):ck('no-thermal-anchor-in-uniform-law',s==Q(1,2))
  else:
   if r>=3:ck('additional-positive-root-never-loses-information',s>=symbol(r-1,p))
for m in [100,1000,7000]:
 lo=2+int(.2*math.log(m));hi=math.ceil(18*math.log(m));p=Q(4,5)
 ck('high-log-vs-low-panel-order-sharp-comparator',float(symbol(lo,p))**m<1e-5 and float(symbol(hi,p))**m>.9999)
# Wrong inference counterexample: alternating binary phase depends only on observed displacement at r=2 even for flat weights.
for a in range(8):
 for b in range(8):
  phase=(-1)**a*(-1)**b;ck('low-origin-information-need-not-randomize-phase',phase==(-1)**(a^b))
print(json.dumps({'total':sum(C.values()),'cases':dict(sorted(C.items())),'worst_errors':dict(sorted(M.items())),'scope':'exact physical map S structural groups, binary homoclinic pulse orbit and primitive distinct geometry; explicit nonphysical weighted finite stress ensembles for posterior, action phases, growth. Genuine full W6 asymptotic dependence is from the cited physical inputs, not inferred from simulation.'},indent=2,sort_keys=True))
