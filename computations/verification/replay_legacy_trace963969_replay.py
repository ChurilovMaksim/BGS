if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import permutations,product
from fractions import Fraction as F
# Exact Haar pairing partition inequality for all small permutations (without singletons)
def parts(p):
 seen=set();res=[]
 for i in range(len(p)):
  if i in seen:continue
  cur=[];j=i
  while j not in seen:seen.add(j);cur.append(j);j=p[j]
  res.append(cur)
 return res
def join(A,B,n):
 P=list(range(n))
 def root(i):
  while P[i]!=i:i=P[i]
  return i
 for group in A+B:
  for i in group[1:]:P[root(i)]=root(group[0])
 return len(set(root(i) for i in range(n)))
ncase=0
for k in (1,2,3):
 n=2*k;pa=[[2*i,2*i+1] for i in range(k)];pb=[[2*i,(2*i-1)%n] for i in range(k)]
 ps=[]
 for p in permutations(range(n)):
  if any(i==j for i,j in enumerate(p)):continue
  ps.append((p,parts(p)))
 for p,A in ps:
  b=join(A,pb,n)
  inv=[p.index(i) for i in range(n)]
  for q,B in ps:
   a=join(B,pa,n)
   dist=n-len(parts(tuple(inv[q[i]] for i in range(n))))
   assert a+b<=k+1+dist;ncase+=1
print('964 exact Haar incidence partition pairs',ncase)
# Canonical tent integrals by exact polynomial expansion on two pieces
def integ(coeff,a,b):return sum(c*(b**(j+1)-a**(j+1))/F(j+1) for j,c in enumerate(coeff))
w1=[400,-640,256];w2=[784,-896,256] # 16(4t−5)^2, 16(7−4t)^2
a,b,c=F(5,4),F(3,2),F(7,4)
I=integ(w1,a,b)+integ(w2,b,c);J=integ([0]+w1,a,b)+integ([0]+w2,b,c)
assert I==F(8,3) and J==4 and I-J==-F(4,3)
print('964/967 exact canonical constants',I,J,I-J)
# Exact directed saturation with rotation-equivalent label values and 1/2 symmetrization.
m=5;roots=list(product(range(7),range(m)))
C=[[(0,0),(1,2),(2,1)],[(0,3),(3,4)],[(4,1),(5,2),(6,3)]]
beta=[(1,2),(2,-1),(3,1),(-1,2),(1,-3),(2,2),(-1,-2)]
def pair(x,y):
 a,b=beta[x[0]];c,d=beta[y[0]];return a*c+b*d,a*d-b*c
D={}
for cube in C:
 for x,y,d in product(cube,cube,range(m)):
  z=(y[0],(y[1]+d)%m)
  assert (x,z) not in D;D[x,z]=1
full=tuple(sum(pair(x,y)[i]*F(D.get((x,y),0)+D.get((y,x),0),2) for x,y in product(roots,roots)) for i in range(2))
Q=sum(sum(sum(beta[x[0]][i] for x in cube)**2 for i in range(2)) for cube in C)
assert full==(m*Q,0)
print('967 directed saturation and half-symmetric normalization exact Gaussian integers')
