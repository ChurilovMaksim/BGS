"""Actual native pole residues, high-precision asymptotics, exact quadratic-integer projective guards."""
import math,itertools,collections,json
import mpmath as mp
import numpy as np
from scipy.special import gammaln,logsumexp
mp.mp.dps=250;la=3+2*mp.sqrt(2);cnt=collections.Counter()
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def vsum(x):x=list(x);return (sum(y[0] for y in x),sum(y[1] for y in x))
def scale(a,x):return (a*x[0],a*x[1])
def powers(z,n):
 pp=[(1,0)]
 for i in range(n):pp.append(mul(pp[-1],z))
 return pp
root=(3,-2);pp=powers(root,399)
def multi(p,h):
 if p==1:yield (h,);return
 for a in range(h+1):
  for b in multi(p-1,h-a):yield (a,)+b
for ids in ((0,1,2),(0,1,7),(4,7,9),(0,15,37),(1,125,230)):
 t=[pp[i] for i in ids];assert all(x[0]**2-2*x[1]**2==1 for x in t)
 for h in range(1,46):
  sums=[vsum(scale(c,x) for c,x in zip(a,t)) for a in multi(3,h)]
  assert len(set(sums))==len(sums);cnt['exact_three_threshold_homogeneous_growths']+=len(sums)
for H,p in [(2,8),(4,8),(7,7),(10,6),(15,5)]:
 gap=1
 while la**gap<=H+1:gap+=1
 t=[pp[gap*i] for i in range(p)]
 for h in range(H+1):
  sums=[vsum(scale(c,x) for c,x in zip(a,t)) for a in multi(p,h)]
  assert len(set(sums))==len(sums);cnt['exact_separated_high_dimensional_growths']+=len(sums)
# Four equally spaced cosequences DO collide in leading growth at degree 8; not a counterexample to true rank.
assert vsum([scale(-1,pp[0]),scale(7,pp[1]),scale(-7,pp[2]),pp[3]])==(0,0)
assert vsum([pp[0],scale(-6,pp[1]),pp[2]])==(0,0) and 1-6+1!=0
errmax=mp.mpf(0)
for th in (mp.mpf('.15'),mp.mpf('.41'),mp.mpf('.77')):
 A=[(-1)**a*(1-la**(-2*a-1))*la**((2*a+1)*th)/((2*a+1)*mp.factorial(2*a+1)) for a in range(86)]
 rho=[la**(-2*a-1) for a in range(len(A))]
 def ann(v):
  z=la**(th-v)
  return mp.si(z)-mp.si(z/la)
 h={v:ann(v) for v in range(-130,165)}
 for n in range(16):
  assert abs(h[n]-sum(c*q**n for c,q in zip(A,rho)))<mp.mpf('1e-153');cnt['actual_sine_annulus_Taylor_checks']+=1
 B=[]
 for a in range(7):
  z=1/rho[a]
  finite=sum(h[v]*z**v for v in range(-130,0))+sum(A[i]/(1-z*rho[i]) for i in range(len(A)) if i!=a)
  B.append(2*A[a]*finite)
 for j in (7,11,15,19,23,29):
  actual=sum(h[v]*h[j-v] for v in range(-130,j+131))
  for a in range(4):
   approx=sum(rho[i]**j*((j+1)*A[i]**2+B[i]) for i in range(a+1))
   res=abs(actual-approx)/(j+1)/rho[a+1]**j;errmax=max(errmax,res)
   assert res<20 and abs(actual)>mp.mpf('1e-37');cnt['actual_bilateral_double_pole_checks']+=1
# Positive entire F growth at large real arguments directly by factorial logsumexp; includes constant lambda^theta.
errF=0.
for th in (.15,.41,.77):
 for q in (0,1,2,7):
  for ss in (17.,80.,361.,1024.):
   s=ss; z=(s/(float(la)**th))**4;kv=np.arange(1,math.ceil(2*s+90),2,dtype=float)
   terms=2*kv*math.log(s)-2*gammaln(kv+1)-2*np.log(kv)+2*np.log1p(-float(la)**(-kv))-.5*math.log(z)-q*math.log(float(la))
   lf=logsumexp(terms);res=abs(lf-2*s)/math.log(s+1);errF=max(errF,res)
   assert res<10;cnt['positive_entire_growth_checks']+=1
print(json.dumps(dict(**cnt,max_next_pole_normalized_error=float(errmax),max_entire_growth_log_error=errF,
 degree_eight_four_slot_growth_collision=True,three_slot_linear_not_affine_collision=True),sort_keys=True,indent=2))
