from fractions import Fraction as F
from collections import Counter
from math import factorial
from itertools import product
import json
def need(p,label):
 if not p:raise RuntimeError(label)
R={0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2}
a={}
for x in range(-10,11):
 rr=(2000 if abs(x)==7 else 0)+100*R.get(x,0)-(400 if x==0 else 0)
 ii=5*(R.get(x+1,0)-R.get(x-1,0))
 if rr or ii:a[(x,0)]=2*(abs(rr)+abs(ii))
 for y in (-1,1):
  rr=-3*R.get(x,0);ii=-4*y*R.get(x,0)
  if rr or ii:a[(x,y)]=2*(abs(rr)+abs(ii))
need(len(a)==32,"raw table")
def T(x):return(3*x[0]+2*x[1],4*x[0]+3*x[1])
def tp(x,h):
 for _ in range(h):x=T(x)
 return x
def plus(x,y):return(x[0]+y[0],x[1]+y[1])
def minus(x):return(-x[0],-x[1])
B=[F(sum(w*a.get(minus(tp(x,h)),0) for x,w in a.items()),(2 if h==0 else 1)) for h in range(5)]
need(B==[13258056,1568,0,0,0],"pair exact")
P=sum(F(1,2)*(1+i+j)*B[i]*B[j] for i,j in product(range(5),repeat=2))
# Build lookup by final partial displacement of ordered first two and last two; use independent meet-in-middle.
W=F(0);count=0;shapes=0
for h,j,l in product(range(6),repeat=3):
 dates=(0,h,h+j,h+j+l);D=1
 for v in Counter(dates).values():D*=factorial(v)
 left=[]
 for p,q in product(a,repeat=2):
  z=plus(tp(p,h),q)
  if z==(0,0) and j>0:continue
  left.append((tp(z,j),a[p]*a[q]))
 right={}
 right_count={}
 for r,u in product(a,repeat=2):
  # Want T^l (x+r) = -u. Since T invertible integral, solve backward.
  v=minus(u)
  for _ in range(l):v=(3*v[0]-2*v[1],-4*v[0]+3*v[1])
  v=plus(v,minus(r))
  right[v]=right.get(v,0)+a[r]*a[u]
  right_count[v]=right_count.get(v,0)+1
 z=sum(w*right.get(v,0) for v,w in left);c=sum(right_count.get(v,0) for v,w in left)
 W+=F(z,D);count+=c;shapes+=int(c>0)
need(P==87929605401120,"intersecting pairs")
need(W==F(159057267802136,3) and count==12910 and shapes==15,"connected quartic exact")
bound=(P+W)/4000**4
need(bound<F(551,1000),"connected bound")
print(json.dumps({"result":"PASS","source_sha256":"ec3cbfd8a54f68f952f6e1e1cb18b62f92ae32ac2779f275085a7877ec95a21e","pair_weights":[int(v) for v in B],"intersecting_budget":str(P),"quartic_budget":str(W),"nonempty_gap_shapes":shapes,"complete_completions":count,"combined":str(bound)},indent=2,sort_keys=True))
