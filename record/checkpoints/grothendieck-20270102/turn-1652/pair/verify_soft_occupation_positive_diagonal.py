import json, math
from fractions import Fraction as F
import numpy as np
from scipy.stats import binom

def require(c):
 if not c:raise RuntimeError('check failed')

# Exact joint Bernoulli law, covariance identities.
checks=0
for g1 in (F(0),F(1,5),F(1,2),F(4,5),F(1)):
 for g2 in (F(0),F(1,3),F(2,3),F(1)):
  for w in (F(1,4),F(1,2),F(3,4)):
   a=w*g1+(1-w)*g2; a2=w*g1*g1+(1-w)*g2*g2
   b=a-a2;var=a2-a*a
   require((b+var)**2-var*var==b*(b+2*var));require(b+var==a*(1-a));checks+=2

# i.i.d. environmental two-category toy: exact joint K,K' probability by conditioning K.
# The same positive coefficient comparator has the predicted variance cancellation.
out=[]
for g1,g2,w in ((.1,.1,.5),(.05,.4,.7),(.1,.8,.8),(.2,.6,.5)):
 a=w*g1+(1-w)*g2;a2=w*g1*g1+(1-w)*g2*g2;b=a-a2
 sig2=a2-a*a;vp=b+2*sig2
 alpha=a2/a;beta=b/(1-a)
 for k in (100,500,1500):
  m0=k/a;width=math.sqrt(m0*vp)/a
  lo=max(k,math.floor(m0-10*width));hi=math.ceil(m0+10*width)
  m=np.arange(lo,hi+1)
  # Bin(k,alpha)+Bin(m-k,beta)=k
  j=np.arange(k+1);pk=binom.pmf(j,k,alpha)
  joint=binom.pmf(k,m,a)*(binom.pmf(k-j[None,:],(m-k)[:,None],beta)*pk[None,:]).sum(axis=1)
  total=float(np.sum((k*k/m)*joint))
  expected=math.sqrt(k)/(2*math.sqrt(math.pi))*math.sqrt(a/b)
  ratio=total/expected
  require(abs(ratio-1)<.025)
  out.append([g1,g2,w,k,ratio])
print(json.dumps({'exact_covariance_checks':checks,'iid_joint_clock_sum_cases':out,'scope':'finite exact joint Bernoulli covariance and iid toy pressure comparator only'},sort_keys=True))
