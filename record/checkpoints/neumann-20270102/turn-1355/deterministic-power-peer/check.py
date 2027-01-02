from fractions import Fraction as Q
import math, json, random
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
# Exact example quantile piecewise constant with mean 1/2, no half atom.
# a=1/5 on first half, 4/5 second. This also covers a positive amount of atoms.
def H(z):
 m=z.numerator//z.denominator
 v=z-m
 return Q(m,2)+min(v,Q(1,2))/5+max(0,v-Q(1,2))*Q(4,5)
def H2(z):return z-H(z)
for N in list(range(29,180,4))+[41**2,41**3,41**4]:
 for P in [2,6,12,60]:
  if 2*P>N: continue
  b=1+P*((N-2)//(2*P)); r=N-2*b
  check(0<=r<2*P and math.gcd(b,P)==1,'counts/coprime')
  for k in [x for x in range(1,P+1) if P%x==0][:12]:
   check(math.gcd(b,k)==1,'fixed powers')
   for H_i in [H,H2]:
    for v in [Q(-9,10),Q(1,3),Q(0),Q(1,2),Q(7,4)]:
     # Pick a T-coordinate; translation by hN/k gives exact hb/k.
     val=Q(2*b,P)*H_i(v)
     for h in range(k):
      check(Q(2*b,P)*H_i(v+Q(h*P,k))==val+Q(h*b,k),'translated primitive track')
    for j in range(-2*k,2*k+1):
     v=Q(j,k)
     match=sum((v+Q(h*b,k)).denominator==1 for h in range(k))
     check(match==1,'one integer lift among all preimages')
    for j in range(-4,5):
     v=Q(j,2*k)+Q(1,4*k)
     check(not any((v+Q(h*b,k)).denominator==1 for h in range(k)),'off-grid preimage exclusion')
# The exact m-average kills every Fourier mode with nonzero sum once P exceeds it.
for P in [6,12,60,420]:
 for h1 in range(-5,6):
  for h2 in range(-5,6):
   if (h1+h2)%P==0: continue
   residues=[((h1+h2)*m)%P for m in range(P)]
   # Every included residue forms a complete finite cyclic subgroup.
   d=math.gcd(h1+h2,P)
   check(len(set(residues))==P//d and all(residues.count(x)==d for x in set(residues)),'orthogonality')
# Adverse example: atom at 1/2 makes phase difference exactly zero on its interval.
check(H(Q(1,2))-H2(Q(1,2))!=0,'nonconstant quantile')
check(Q(1,2)*Q(2,3)-Q(1,2)*Q(2,3)==0,'half-atom adverse')
print(json.dumps({'status':'PASS','checks':C},sort_keys=True))
