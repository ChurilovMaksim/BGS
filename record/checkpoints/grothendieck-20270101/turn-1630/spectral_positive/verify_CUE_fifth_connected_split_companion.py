#!/usr/bin/env python3
import json, math,itertools
from fractions import Fraction as Q
from pathlib import Path
parts=[]
for m in range(1,6):
 for labels in itertools.product(range(m),repeat=5):
  if len(set(labels))!=m:continue
  masks=tuple(sum(1<<i for i in range(5) if labels[i]<j) for j in range(1,m))
  parts.append((Q((-1)**(m-1),m),masks))
assert len(parts)==541

def cumul(v):
 sums=[Q(0)]*32
 for k in range(1,32):
  j=(k&-k).bit_length()-1;sums[k]=sums[k^(1<<j)]+v[j]
 return sum(c*max(Q(0),1-max([Q(0)]+[sums[m] for m in masks])+min([Q(0)]+[sums[m] for m in masks])) for c,masks in parts)

def intervals(v,L):
 ss=[(Q(0),Q(0))]*32
 for k in range(1,32):
  j=(k&-k).bit_length()-1;u=ss[k^(1<<j)];ss[k]=(u[0]+v[j][0],u[1]+v[j][1])
 breaks={Q(0),L}
 for a,b in itertools.product(ss,repeat=2):
  if a[1]==b[1]:continue
  for d in (-1,0,1):
   x=Q(d-a[0]+b[0],a[1]-b[1])
   if 0<x<L:breaks.add(x)
 breaks=sorted(breaks);out=[]
 def ev(x):return cumul([a+b*x for a,b in v])
 for l,r in zip(breaks,breaks[1:]):
  x1=(2*l+r)/3;x2=(l+2*r)/3;y1=ev(x1);y2=ev(x2);B=(y2-y1)/(x2-x1);A=y1-B*x1
  if out and out[-1][2:]==(A,B):out[-1]=(out[-1][0],r,A,B)
  else:out.append((l,r,A,B))
 return out,len(breaks)-1

def integ(pieces,L):
 s=0
 for l,r,A,B in pieces:
  a=A/L;b=B+a
  if a:
   assert l>0
   s+=float(a)*math.log(float(r/l))
  if b:
   assert r<L
   s-=float(b)*math.log(float((L-r)/(L-l)))
 return s

a=Q(87,200);t=4*a;b=a;L=3*a
short,cs=intervals([(0,1),(a,-1),(L,0),(-b,0),(-L,0)],a)
long,cl=intervals([(a,0),(0,1),(L,-1),(-b,0),(-L,0)],L)
expected_short=[(Q(0),Q(13,100),Q(0),Q(-1)),(Q(13,100),Q(61,200),Q(-13,100),Q(0)),(Q(61,200),a,-a,Q(1))]
expected_long=[(Q(0),Q(61,200),Q(0),Q(-1)),(Q(61,200),Q(113,200),Q(-61,100),Q(1)),(Q(113,200),Q(37,50),Q(-9,200),Q(0)),(Q(37,50),Q(1),Q(139,200),Q(-1)),(Q(1),L,-L,Q(1))]
assert short==expected_short and long==expected_long
assert Q(122,87)>Q(7,5)
I=integ(short,a);J=integ(long,L);fifth=(-I/L+J/a)/(a*L);fourth=-float((2*a+1-t)/(a*a*L*L));assert fifth<0 and fourth<0
# Exact rational finite Riemann evaluation via verified affine table.
def at(pieces,x):return next(A+B*x for l,r,A,B in pieces if l<=x<=r)
rows=[]
for N in (200,400,1000,2000):
 ai=int(a*N);li=int(L*N)
 si=sum(at(short,Q(i,N))/(Q(i,N)*(a-Q(i,N))) for i in range(1,ai))/N
 lj=sum(at(long,Q(i,N))/(Q(i,N)*(L-Q(i,N))) for i in range(1,li))/N
 val=(-si/L+lj/a)/(a*L)
 rows.append({'N':N,'N3_fifth_exact':float(val),'relative_error':abs(float(val)/fifth-1)})
out={'status':'PASS','ordered_partition_count':len(parts),'short_affine_cells':cs,'long_affine_cells':cl,'exact_short_table':[[str(x) for x in t] for t in short],'exact_long_table':[[str(x) for x in t] for t in long],'I_short':I,'I_long':J,'N3_fourth':fourth,'N3_fifth':fifth,'finite_Riemann':rows,'scope':'Haar reference fixed-order only, not native'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
