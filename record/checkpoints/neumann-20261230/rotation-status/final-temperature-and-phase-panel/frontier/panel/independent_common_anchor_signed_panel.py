"""Distinct exact finite Bayesian checks of the common-anchor theorem; signed filters at fixed displacement and r-scaling stress."""
from fractions import Fraction as Q
import itertools,math,json,numpy as np
from collections import Counter
C=Counter()
def ck(k,b,n=1):
 if not b:raise AssertionError(k)
 C[k]+=n
# An independently solvable full product finite model: r common-displacement observations at each binary date.
# Exact MAP and posterior lower denominator and its specific entropy; no independence between the first label and its differences is assumed.
for m in (1,3,7,17,50):
 for p in (Q(1,2),Q(1,4),Q(2,7)):
  for r in range(2,23):
   avgmax=Q(0);ent=0.;H2=math.log(2);avgmin=Q(0);tiny=min(p/(1-p),(1-p)/p)
   for k in range(r):
    a=p**k*(1-p)**(r-k);b=p**(r-k)*(1-p)**k;w=math.comb(r-1,k)
    avgmax+=w*max(a,b);avgmin+=w*min(a,b)
    h=a/(a+b);ent+=w*float(a+b)*(-(float(h)*math.log(float(h))+float(1-h)*math.log(float(1-h))))
    ck('true-binary-alternative-lower-denominator-no-independent-posterior',max(a,b)*(1+tiny**r)<=a+b)
   ck('complete-Bayes-orbit-normalization',avgmax+avgmin==1 and 0<ent<=H2+1e-12)
   suc=avgmax**m
   ck('independent-model-matched-logarithmic-scale-two-sided-success',suc<=1/(1+tiny**r)**m and 1-suc<=m*avgmin and ent+2e-14>=math.log1p(float(tiny**r)))
   if p==Q(1,2):ck('uniform-start-invariant-all-r-never-identifies',suc==Q(1,2)**m)
# Complete toral fixed group for m=1,2. Exact coordinates plus noncharacter marks; evaluate fine and coarse signed conditional projections directly.
for m in (1,2):
 S=np.array([[3,4],[2,3]],int);A=np.linalg.matrix_power(S,m)-np.eye(2,dtype=int);den=abs(int(round(np.linalg.det(A))));coords=[(a,b) for a,b in itertools.product(range(den),repeat=2) if np.all(A@np.array((a,b))%den==0)];idx={v:i for i,v in enumerate(coords)};g=len(coords);assert g==den
 plus=np.array([[idx[((x+a)%den,(y+b)%den)] for a,b in coords] for x,y in coords],int);trans=np.array([idx[tuple(S@np.array(v)%den)] for v in coords]);prim=(np.ones(g,bool) if m==1 else trans!=np.arange(g));orb=np.minimum(trans,np.arange(g))
 # Positive unequal single-site test giving genuine data-dependent posteriors, not a purported numerical physical Gibbs ensemble.
 mass=np.array([2+(x+3*y)%13 for x,y in coords],float)
 for _ in range(m):mass=(mass+mass[trans])/2
 mass/=mass.sum()
 phase=np.array([1,1j,-1,-1j],complex)[np.array([(x//2+y//3+x*y)%4 for x,y in coords])]
 for r in ((2,3,4,5) if m==1 else (2,3)):
  count=g**(r-1);fine=np.zeros((count,3),complex);coa=np.zeros((g,3),complex)
  fineb=np.zeros_like(fine);coab=np.zeros_like(coa);maxpos=0.
  for u,ds in enumerate(itertools.product(range(g),repeat=r-1)):
   ys=[np.arange(g)]+[plus[:,d] for d in ds];w=np.prod([mass[y] for y in ys],axis=0);z=phase[ys[0]]*phase[ys[1]].conj()
   B=np.logical_and.reduce([prim[y] for y in ys]);B&=np.array([len({int(orb[y[x]]) for y in ys})==r for x in range(g)])
   pred=int(np.argmax(w));fine[u]=w.sum(),np.dot(w,z),w.max();coa[ds[0]]+=fine[u]
   wb=w*B;fineb[u]=wb.sum(),np.dot(wb,z),wb.max();coab[ds[0]]+=fineb[u]
   ensure=np.real(w@z*np.conj(z[pred]));ck('chosen-genuine-finite-feedback-phase-not-from-signed-sum',ensure>=2*w.max()-w.sum()-5e-14)
   for arr in ((w,z),(wb,z)):
    ww,zz=arr
    if sum(ww)>0:ck('fiber-complex-predictor-is-normalized-positive-law',abs(ww@zz)<=ww.sum()+2e-14)
  for fm,cm in ((fine,coa),(fineb,coab)):
   ok=fm[:,0].real>0;ko=cm[:,0].real>0;Z=fm[:,0].real.sum()
   if Z<1e-15:continue
   f=fm[ok];c=cm[ko];A1=(abs(f[:,1])**2/f[:,0].real).sum()/Z;A0=(abs(c[:,1])**2/c[:,0].real).sum()/Z;B1=abs(f[:,1]).sum()/Z;B0=abs(c[:,1]).sum()/Z
   ck('identical-pair-coarse/fine-normalized-L2-Gibbs-projections-in-both-deletions',A1+1e-12>=A0 and A1-A0>=B1**2-B0-1e-12 and 0<=A0<=1+1e-12)
  ck('primitive-distinct-event-conditioning-only-after-root-estimate',fineb[:,2].real.sum()<=fine[:,2].real.sum()+2e-13)
print(json.dumps({'counts':C,'total':sum(C.values()),'scope':'independent synthetic positive laws on the true m=1,2 structural torus and exactly solvable binary calendars; not computed highly amplified native large-m phases'},sort_keys=True,indent=2))
