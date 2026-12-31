import numpy as np,json,itertools
rng=np.random.default_rng(411299)
ineq=0;worst=0
for _ in range(10000):
 a=.12;p=rng.random();d,b=rng.random(2);lhs=np.exp(a*p*d-b);rhs=1+2*a*p*d-(1-np.exp(-1))*b
 assert lhs<=rhs+1e-14;ineq+=1;worst=max(worst,lhs-rhs)
# Correlated finite law: all bit windows share a latent double-well global field.
# Exact bit edit has uniformly bounded RN cost; previous soft weights unchanged.
rank=0;expchecks=0;maxrat=0;wrong=0
for n in [3,5,7,9,11]:
 bits=np.array(list(itertools.product([0,1],repeat=n)));s=bits.sum(1)
 for beta in [.1,.5,1.3,2.1]:
  # mixture of two oppositely biased product laws creates common hidden correlation
  w=np.exp(beta*(2*s-n))+np.exp(-beta*(2*s-n));w/=sum(w)
  p=.5*np.exp(-2*beta);a=.12;W=np.ones(len(w))
  for j in range(n):
   # flip bit to reach good bit=1, including identity on already-good points
   d=np.ones(len(w));b=bits[:,j]
   mass=sum(w*W);hit=sum(w*W*b);assert hit+1e-14>=p*mass
   W2=W*np.exp(a*p*d-b);newmass=sum(w*W2);assert newmass<=mass+1e-14;maxrat=max(maxrat,newmass/mass);W=W2;rank+=1
  assert sum(w*W)<=1+1e-14;expchecks+=1
  # failure tail from exact moment estimate, weaker than actual finite value
  threshold=a*p*n/4
  fail=sum(w[s<=threshold]);assert fail<=np.exp(-a*p*n/4)+1e-14
  # naive unconditional success probability .5 doesn't survive conditioning on all-zero previous bits
  sel=(bits[:,:n-1].sum(1)==0);cond=sum(w[sel]*bits[sel,n-1])/sum(w[sel]);
  if cond<.49:wrong+=1
print(json.dumps(dict(pointwise_exponential_controls=ineq,max_excess=worst,weighted_steps=rank,whole_moment_controls=expchecks,max_step_ratio=maxrat,unconditional_half_as_conditional_wrong=wrong)))
