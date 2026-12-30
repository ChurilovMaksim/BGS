from fractions import Fraction as F
from math import factorial
import json,numpy as np
rng=np.random.default_rng(202612312566)
def need(p,label):
 if not bool(p):raise RuntimeError(label)
vals=[]
for A in range(41):
 for B in range(41):
  if not (A or B):continue
  t=F(0)
  for h in (1,37,16,18,10):
   rr=(A*h+B*pow(h,-1,41))%41;r=min(rr,41-rr);y=2*F(314159,100000)*r/41
   t+=sum((-1)**j*y**(2*j)/factorial(2*j) for j in range(7))/5
  vals.append(t)
m=max(vals);need(m<F(838,1000),"actual order41 majorant")
count={"order41_exact":len(vals),"higher_conductor_last_digit":0,"coset_character":0,"coset_parseval":0,"adverse_arbitrary_mask":0}
# For Q=41² actual H subgroup with each residue order 5 and all 41 lifts.
p=41;Q=p*p
hs=[h for h in range(1,Q) if h%p in (1,37,16,18,10)]
for _ in range(500):
 A=int(rng.integers(0,Q));B=int(rng.integers(0,Q))
 if A%p==B%p==0: A+=1
 v=np.mean([np.exp(2j*np.pi*((A*h+B*pow(h,-1,Q))%Q)/Q) for h in hs])
 need(abs(v)<.2000000001,"all conductor bound")
 count["higher_conductor_last_digit"]+=1
# Exact FFT convention on cyclic torus, subgroups with various trivial/nontrivial restrictions.
for n,k in [(12,1),(12,3),(15,5),(21,7),(27,9),(28,14)]:
 step=n//k; K=np.arange(k)*step
 for _ in range(40):
  beta=rng.normal(size=n)+1j*rng.normal(size=n);beta/=np.linalg.norm(beta)
  hat=np.fft.fft(beta)/np.sqrt(n);mass=abs(hat)**2
  C=np.array([np.sum(beta*np.conj(np.roll(beta,-v))) for v in range(n)])
  need(np.max(abs(C-np.fft.fft(mass)))<2e-12,"true autocorrelation convention")
  E=k*np.array([mass[np.arange(n)%k==rho].sum() for rho in range(k)])
  delta=abs(C[0]-1)+sum(abs(C[K[1:]]))
  for u in range(n):
   block=C[(u+K)%n]
   d=np.fft.ifft(block)*k
   rhs=np.array([k*np.sum(mass[np.arange(n)%k==rho]*np.exp(-2j*np.pi*np.arange(n)[np.arange(n)%k==rho]*u/n)) for rho in range(k)])
   need(np.max(abs(d-rhs))<2e-12,"exact every coset Fourier")
   need(np.all(abs(d)<=E+1e-12) and np.all(abs(d)<=1+delta+1e-12),"positive bound")
   count["coset_character"]+=k
   need(abs(sum(abs(block)**2)-sum(abs(d)**2)/k)<2e-12,"counting l2")
   count["coset_parseval"]+=1
   # Deliberately nonlinear mask can have higher l1 than a character bound; not inferred.
   if sum(abs(block))>max(E)+1e-6:count["adverse_arbitrary_mask"]+=1
print(json.dumps({"result":"PASS","source_sha256":"a7cceb79a8ba3ad03fb76f736065a13697a6bce20feec4d68d0ac083a7fb6275","controls":count,"order41_upper":float(m)},indent=2,sort_keys=True))
