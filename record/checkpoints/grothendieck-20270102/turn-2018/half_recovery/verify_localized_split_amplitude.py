import math, random, json
rng=random.Random(3101)
errs={'relative_cut_decay':0.,'external_freeze_amplitude':0.,'contact_plateau_split':0.};checks=0
# Contracting scalar cyclic model for actual seam-reset mechanism (not actual BGS maps).
kappa=.19
for M in [80,128,160]:
 m=M//2; X=[rng.uniform(-1,1) for t in range(M)]
 def step(x,z): return kappa*z+.1*math.sin(x)+.01*math.sin(x+z)
 def auxiliary(seq):
  z=0.
  for _ in range(80):
   for x in seq:z=step(x,z)
  out=[]
  for x in seq:out.append(z); z=step(x,z)
  return out
 def sections(seq):return auxiliary(seq),auxiliary(seq[:m])+auxiliary(seq[m:])
 def ratio(seq):
  a,b=sections(seq)
  return sum(math.sin(x+v)-math.sin(x+w) for x,v,w in zip(seq,b,a))
 z,w=sections(X); base=ratio(X)
 for t in range(M):
  d=min(t% m,(t-m)%m); errs['relative_cut_decay']=max(errs['relative_cut_decay'],abs(z[t]-w[t])/(.21**d));checks+=1
 for R in [2,4,8,12]:
  freeze=X.copy()
  for t in range(M):
   d=min(t,abs(t-m),M-t)
   if d>R: freeze[t]=0.
  errs['external_freeze_amplitude']=max(errs['external_freeze_amplitude'],abs(base-ratio(freeze))/(.25**R));checks+=1
# real plateau vs complementary Gaussian envelope algebraic model.
for N in [100,1000,10000]:
 L=N**.98; r=.12
 for j in range(100):
  x=rng.uniform(-.5,.5); g=1. if abs(x)<=r else max(0.,2-abs(x)/r); e=abs(1-g)*math.exp(-L*x*x)
  bound=math.exp(-L*r*r)
  errs['contact_plateau_split']=max(errs['contact_plateau_split'],max(0.,e-bound)); checks+=1
assert errs['relative_cut_decay']<1 and errs['external_freeze_amplitude']<10 and errs['contact_plateau_split']<1e-14
print(json.dumps({'scope':'finite nonlinear scalar cyclic contraction reset/exterior-localization and real plateau split models only','checks':checks,'max_errors':errs},indent=2))
