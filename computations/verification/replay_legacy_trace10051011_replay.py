if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations, combinations, product
from math import factorial, comb
p=41
assert pow(5,20,p*p)==1+7*p
assert all(pow(5,j,p)!=1 for j in range(1,20))
# Character projection on finite wall subgroups, distinct nonzero binary chars.
n=0
for d in range(1,5):
    G=list(range(1<<d))
    for a in range(1,1<<d):
        for b in range(1,1<<d):
            assert sum((-1)**((g&(a^b)).bit_count()%2) for g in G)==((1<<d) if a==b else 0)
            n+=1
print("1005 orthogonality",n)
# B stencil, F rank and exact Pell moments via valuation frequencies.
B={j:F(j*(9-abs(j)),240) for j in range(-8,9)}
assert sum(map(abs,B.values()))==1 and sum(v*v for v in B.values())==F(41,600)
for n in range(1,31):
 T=5*p**(n-1); N=p**n
 assert F(1)+sum(F(p**j-p**(j-1),5*p**(j-1)) for j in range(1,n+1))==8*n+1
 assert (1-F(1,p))*(2*N*N-N)/T==16*N-8
print("1006 exact stencil and Pell/rank identities 30")
# raw Weyl phase compatibility and norm residues
def R(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
raw={}
for u,v in product(range(-1,2),range(-9,10)):
 z=(-3*R(v),-4*u*R(v)) if u else (2000*(abs(v)==7)+100*R(v)-400*(v==0),5*(R(v+1)-R(v-1)))
 if z!=(0,0):raw[u,v]=z
assert len(raw)==32 and sum(a*a+b*b for a,b in raw.values())==6603300
qs={u*u-2*v*v for u,v in raw}; assert len(qs)==len({q%p for q in qs})==12
def S(t):u,v=t;return (3*u+4*v,2*u+3*v)
aliases=[]
for u in raw:
 x=u
 for j in range(5):
  for v in raw:
   if all((a-b)%p==0 for a,b in zip(x,v)):aliases.append((u,v,j))
  x=S(x)
assert len(aliases)==36
assert sum(j==0 for u,v,j in aliases)==32
print("1007/1008 raw tags/aliases",len(raw),len(aliases))
# Direct cyclic prefix expansion from selected subsets not rotations test.
coeff={}
for q in range(7):
 for subset in combinations(range(6),q):
  tail=tuple(i for i in range(6) if i not in subset)
  for prefix in permutations(subset):
   w=prefix+tail; k=w.index(0); key=w[k:]+w[:k]
   coeff[key]=coeff.get(key,0)+F((-1)**q,factorial(q))
assert sum(abs(v) for v in coeff.values())==F(181,12)
assert coeff[(0,1,2,3,5,4)]==F(-270,720)
# sign strings and alternating masses
a=[]
for plus in combinations(range(6),3):
 sig=[1 if i in plus else -1 for i in range(6)]
 tail=[sum(sig[i:]) for i in range(1,6)]
 if min(tail)>=0 or max(tail)<=0:continue
 vals=[c for w,c in coeff.items() if all(sig[w[i]]!=sig[w[(i+1)%6]] for i in range(6))]
 assert len(vals)==12
 wgt=1440 if sorted(abs(x) for x in tail)==[0,1,1,1,2] else 480
 a.append((sum(vals)/wgt,sum(map(abs,vals))/wgt))
assert sum(x for x,y in a)==F(-11,720) and sum(y for x,y in a)==F(19,720)
for m in range(5,100):
 C5=(m-4)*comb(m-2,2)
 assert 3*comb(m,3)-C5==3*(m-2)**2
 assert sum(1 for i,j in combinations(range(m-1),2) if j>=i+2)==comb(m-2,2)
print("1009 95 dimer counts and 1010/1011 cyclic word masses",len(coeff),len(a))
# verify matrix rank with exact elimination.
A=[[24,18,23,19,40],[18,31,20,4,30],[23,20,11,37,11],[31,35,1,36,0],[20,1,35,18,34],[11,35,21,10,14]]
def rank(a):
 a=[r[:] for r in a]; i=0
 for j in range(len(a[0])):
  k=next((k for k in range(i,len(a)) if a[k][j]%p),None)
  if k is None:continue
  a[i],a[k]=a[k],a[i]; q=pow(a[i][j],-1,p); a[i]=[x*q%p for x in a[i]]
  for k in range(i+1,len(a)):
   q=a[k][j]; a[k]=[(x-q*y)%p for x,y in zip(a[k],a[i])]
  i+=1
 return i
assert (rank([r[:3] for r in A]),rank([r[3:] for r in A]),rank(A))==(3,2,4)
print("1010 rank 3,2,4")
# independent depth 11 cubic distribution.
hist=[0]*p
for plus in product(range(p),repeat=3):
 if len(set(plus))==1:continue
 for minus in set(permutations(plus)):
  z=[v for pair in zip(plus,minus) for v in pair]
  C=sum((-1)**(i+j)*(z[i]-z[j])**3 for i,j in combinations(range(6),2))
  hist[C%p]+=1
assert hist==[334560]+[1599]*40
print("1011 depth11 cubic distribution",sum(hist),hist[0]-hist[1])
