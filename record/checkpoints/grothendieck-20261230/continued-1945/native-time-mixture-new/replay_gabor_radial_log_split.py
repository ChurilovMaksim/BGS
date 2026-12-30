from fractions import Fraction as Q
import random, math
rng=random.Random(30122026)
def mul(a,b,D):
 c=[Q(0)]*(D+1)
 for i,x in enumerate(a):
  for j,y in enumerate(b[:D+1-i]):c[i+j]+=x*y
 return c

def expseries(a,D):
 # assume a[0]=0, recurrence n f_n = sum_{j=1}^n j a_j f_{n-j}
 out=[Q(1)]
 for n in range(1,D+1):out.append(sum(j*a[j]*out[n-j] for j in range(1,min(n,len(a)-1)+1))/n)
 return out
checks=0
for _ in range(100):
 D=12;base=[Q(0)]+[Q(rng.randrange(-4,5),17) for j in range(D)];delta=[Q(0)]*(D+1);rest=base.copy();vertices=[]
 for d in [3,5,7]:
  # arbitrary time-origin-dependent rooted b_p, group by true geometric vertex using d^-1 sum
  groups=[]
  for v in range(3):
   bp=[Q(rng.randrange(-6,7),23) for j in range(d)];groups.append(bp)
  repeats=[Q(rng.randrange(-5,6),19) for j in range(d+1)]
  p_d=sum(sum(g) for g in groups)+sum(repeats)
  factor=Q(rng.randrange(1,5),7) # radial prefactor, any scalar
  replacement=factor*p_d/d
  delta[d]=replacement-base[d]
  rest[d]=factor*sum(repeats)/d
  for g in groups:
   vpoly=[Q(0)]*(D+1);vpoly[d]=factor*sum(g)/d;vertices.append(vpoly)
 lhs=mul(expseries(base,D),expseries(delta,D),D)
 rhs=expseries(rest,D)
 for vpoly in vertices:rhs=mul(rhs,expseries(vpoly,D),D)
 assert lhs==rhs;checks+=D+1
print({'physical_log_grouping_coefficient_checks':checks})
