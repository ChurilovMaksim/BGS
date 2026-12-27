if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product,combinations
from math import gcd,exp
from fractions import Fraction as F
# Tested equality partitions without untested coincidences.
n=0
for q in range(2,8):
 for mask in range(1<<(2*q)):
  t=mask.bit_count()
  if t==1 or t>q:continue
  # The selected equality graph is cycle minus failures.
  parent=list(range(2*q))
  def root(i):
   while parent[i]!=i:i=parent[i]
   return i
  for i in range(2*q):
   if not mask>>i&1:parent[root(i)]=root((i+1)%(2*q))
  count={}
  for i in range(2*q):count[root(i)]=count.get(root(i),0)+1
  L=sum(s==1 for s in count.values());H=sum(max(s-2,0) for s in count.values());z=t==0;D=q-t
  assert len(count)==q-D+z and L-H==2*len(count)-2*q and 2*q*z<=L+2*D
  assert sum(s for s in count.values() if s!=2)<=4*L+6*D
  n+=1
print('859 exact single-row tested class counts',n)
# Static binary cycle entropy and seam formula independent enumeration.
n=0
for q in range(4,15,2):
 for one in combinations(range(q),q//2):
  w=tuple(int(i in one) for i in range(q))
  for a in range(1,q):
   if gcd(a,q)!=1:continue
   f=[(i+a*w[i])%q for i in range(q)]
   mult=[f.count(i) for i in range(q)]
   r=sum(x==0 for x in mult)
   assert r==sum(x==2 for x in mult)
   assert all(mult[(i+a)%q]>0 and mult[(i-a)%q]>0 for i in range(q) if not mult[i])
   c=sum(w[i]!=w[(i+1)%q] for i in range(q))
   seams=[f[i] for i in range(q) if f[(i+1)%q]==(f[i]+1)%q]
   # For a nongenerator degenerate q=2, different colors could still wrap together; q>=4.
   assert len(seams)==q-c
   Ps=len(set(seams));Rs=len(seams)-Ps;assert Rs<=r
   b=sum(mult[i]==0 and mult[(i-1)%q]>0 for i in range(q))
   Qs=2*q-r-b-2*Ps
   h=4
   assert F(q-r-Ps)-F(Qs,2)-F((h-1)*r,2)-F(b,2)==-F(h*r,2)
   n+=1
print('863 exact binary seam and cap exponent cases',n)
for q in range(2,15,2):
 for one in combinations(range(q),q//2):
  w=tuple(int(i in one) for i in range(q));r=sum(w[i]==0 and w[(i+1)%q]==1 for i in range(q))
  for t in range(1,q//(2*r)+1):
   assert sum(w[i]!=w[(i+t)%q] for i in range(q))>=t
print('863 generator stride lower exhaustive q<=14')
# Ward tag frequency and positive normalization check, no numerical physical simulation.
delta=F(1,10**30);C=200**2;d=F(4,7)
assert d*F(1,2)-F(2,10000)>F(1,4)
assert 2*delta*C**4*d**3<F(1,100)
assert F(1,16)-F(1,100)>F(1,20)
def f(t):
 return 4*t*max(1-4*abs(t-1.5),0)**2*exp(-t/2)*(1-exp(-t))**2
M=10000;a=1.25;b=1.75;step=(b-a)/M
area=step/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*step) for i in range(1,M)))
assert abs(area-.28452344)<1e-7
print('864 exact elementary constants and nonrigorous integral check',area)
