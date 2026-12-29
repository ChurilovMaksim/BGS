"""Finite exact native centered homoclinic returns; rational two-frequency zonotope rounding."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from math import cos,sin,pi,hypot,floor
from collections import Counter
import json
L=((3,-4),(-2,3));I=((1,0),(0,1))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))for j in range(2))for i in range(2))
def mv(a,v):return tuple(sum(x*y for x,y in zip(row,v))for row in a)
def md(v):return tuple(x%1 for x in v)
def ds(x,y):return max(min((u-v)%1,(v-u)%1) for u,v in zip(x,y))
def g(x):return cos(2*pi*float(x[0]))+.3*sin(2*pi*float(x[1]))
C=Counter();powers=[I]
for j in range(721):powers.append(mm(L,powers[-1]))
for x,d in [((Q(0),Q(0)),1),((Q(1,2),Q(1,2)),1),((Q(1,41),Q(3,41)),5)]:
 orb=[md(mv(powers[k],x)) for k in range(d)];assert len(set(orb))==d
 for w in [(1,0),(1,1)]:
  large=[]
  for D in (60,90,120,180,210,270,360,540,720):
   W=tuple(tuple(I[i][j]-powers[D][i][j] for j in range(2))for i in range(2));de=W[0][0]*W[1][1]-W[0][1]*W[1][0]
   v=mv(((Q(W[1][1],de),Q(-W[0][1],de)),(Q(-W[1][0],de),Q(W[0][0],de))),w)
   y=md(tuple(xx+yy for xx,yy in zip(x,v)));ys=[md(mv(powers[k],y))for k in range(D)];assert len(set(ys))==D and md(mv(L,ys[-1]))==ys[0]
   C['independent_exact_periodized_homoclinic_least_periods']+=1
   assert all(ds(ys[k],orb[k%d])<Q(1,1000)for k in range(9,D-9));C['exponential_interior_tracking_dates']+=D-18
   large.append(sum(g(ys[k])-g(orb[k%d])for k in range(D)))
  assert max(large)-min(large)<1e-10
  C['real_excursion_offsets_not_only_modulo_one']+=1
# Exact cube-face rounding in the complex plane; b-weights replaced by rational column vectors.
def cr(v,w):return v[0]*w[1]-v[1]*w[0]
def vec(cols,x):return tuple(sum(t*v[k] for v,t in zip(cols,x))for k in (0,1))
for m in range(3,18):
 for t in range(1,12):
  cols=[(Q(((i+1)*t)%7-3),Q(i*i%5-2))for i in range(m)]
  x=[Q((i*t+t)%15-7,8) for i in range(m)];u=vec(cols,x)
  while len(ids:=[i for i in range(m) if abs(x[i])<1])>2:
   i,j,k=ids[:3];vv=[cols[i],cols[j],cols[k]];d=[cr(vv[1],vv[2]),cr(vv[2],vv[0]),cr(vv[0],vv[1])]
   if not any(d):
    zero=next((l for l in range(3) if not any(vv[l])),None)
    if zero is not None:d=[int(l==zero) for l in range(3)]
    else:
     z=next(l for l in range(2) if vv[0][l]);d=[vv[1][z],-vv[0][z],0]
   step=min(((1-x[s])/v if v>0 else (-1-x[s])/v)for s,v in zip((i,j,k),d)if v)
   for s,v in zip((i,j,k),d):x[s]+=step*v
   assert vec(cols,x)==u and all(abs(v)<=1 for v in x)
   C['exact_two_constraint_face_pivots']+=1
  rounded=[1 if y>=0 else -1 for y in x];v=vec(cols,rounded)
  B=max(abs(a)+abs(b) for a,b in cols);assert max(abs(u[i]-v[i])for i in range(2))<=2*B;C['two_fractional_digits_bound']+=1
print(json.dumps(C,indent=2,sort_keys=True))
