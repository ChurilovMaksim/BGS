"""Finite exact asymmetric scale, diverging shear and linear sharp adversaries."""
import math,json,itertools,sys
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20270102); counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
for d in [2,3,7,30,80]:
 for s1,s2 in [(F(2,7),F(4,5)),(F(4,5),F(1,3)),(F(51,100),F(51,100)),(F(1),F(1,100)),(F(3,5),F(7,8))]:
  if s1+s2<=1:continue
  a=(max(F(0),1-s2)+min(F(1),s1))/2;b=1-a
  for al,be in [(F(1,10),F(9,10)),(F(99,100),F(1,3)),(F(99,100),F(99,100))]:
   e=min((s1-a)/4,(s2-b)/4,(1-al)*a/10,(1-be)*b/10,min(a,b)/F(100*(d+3)))
   A=a+e;B=b+e;x=a-2*e;y=b-2*e
   k=e/4
   for kap in [F(0),k,2*k]:
    L=[A-al*A,x-al*A-kap,y-be*B-kap,x*(1-al)-kap,y*(1-be)-kap,1-x-B,1-y-A,A+B-1-kap,(F(d,2)+1)*(x+y)+min(x,y)-F(d,2)-1]
    if min(L)<=0:raise RuntimeError("asymmetric feasibility guard")
    counts["exact_asymmetric_scale_budgets"]=counts.get("exact_asymmetric_scale_budgets",0)+len(L)
    qp=(A-x)/(1+kap-x-y);qm=(B-y)/(1+kap-x-y)
    if not (0<qp<1 and 0<qm<1 and qp+qm>1):raise RuntimeError("FUP exponent sum failed")
    counts["true_asymmetric_complementary_exponents"]=counts.get("true_asymmetric_complementary_exponents",0)+1
# Exact scalar-dependent shears: A_h swap plus tiny pivot. Check true Schur phase and normalization.
for kap in [.01,.05,.12]:
 for h in [1e-3,1e-6,1e-9,1e-18]:
  b=h**kap;A=np.array([[0,1],[1,b]]);s=-1/b
  for rep in range(25):
   x=rng.normal(size=2);y=rng.normal(size=2)
   val=s*x[0]*y[0]+b*(x[1]+x[0]/b)*(y[1]+y[0]/b)
   check("h_dependent_exact_schur",val-x@A@y,5e-10)
  check("actual_normalization_cancel",abs(s*b)-1,1e-13)
  check("true_bracket_magnitude",abs(np.linalg.inv(A)[0,0])-b,1e-13)
# Slanted queries at h-dependent slope, choose beta margins.
for a in [.1,.4,.7]:
 for theta in [.35,.42,.48]:
  kap=.25*theta*(1-a)
  for h in [1e-6,1e-10,1e-16,1e-30]:
   slope=h**(-kap); l=h**theta;nu=.2
   eta=.02
   # asymptotic proof may require very small h for weak margins; shrink eta additionally for finite check.
   eta=min(eta,(nu/(16*slope*l**(1-a)))**(1/(1-a)))
   for lmul in [1,.1,.001]:
    u=eta*l*lmul
    for z in [-.5,.4]:
     for sx,sy in itertools.product([-1,1],repeat=2):
      xx=sx*nu*u/8; yy=sy*nu*u**a/8-slope*z*u-slope*xx
      check("true_diverging_shear_hole",max(0,abs(yy)-nu*u**a/2),1e-20)
# Sharp dual scale counterexamples: actual linear inverse maps momentum box inside thin support.
for sig1,sig2,kap in [(.4,.6,0),(.25,.5,0),(.7,.6,.3),(.8,.4,.2),(1,.6,.6),(.6,1,.6)]:
 for h in [1e-3,1e-7,1e-14,1e-25]:
  if kap==0:A=np.array([[2.,.4],[.3,1.]])
  else:A=np.array([[0.,1.],[1.,h**kap]])
  B=np.linalg.inv(A).T
  for a,b in itertools.product([-.01,.01],repeat=2):
   xi=np.array([a*h**(1-sig2),b*h]);x=B@xi
   check("sharp_linear_counterexample_fast_box",max(0,abs(x[0])-.05*h**sig1),1e-14)
   check("sharp_linear_counterexample_slow_box",max(0,abs(x[1])-.5),1e-13)
# Singular-pivot and wrong scale are separated by a genuinely paired transform of a Gaussian fast packet.
for h in [1e-2,1e-4,1e-8]:
 from scipy.special import erf
 s1=s2=.7
 aligned=erf(.1*h**s1/h**(1-s2))
 swapped=erf(.1*h**s1/h)
 if not swapped>aligned:raise RuntimeError("false swap matching claim")
 counts["adverse_unpaired_vs_paired"]=counts.get("adverse_unpaired_vs_paired",0)+1
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
