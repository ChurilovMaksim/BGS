"""Independent exact grid and time-order checks, and localized Bott adverse profiles."""
if not __debug__: raise RuntimeError('Assertions must be enabled.')
from itertools import product, permutations
from collections import deque
from fractions import Fraction as F
import math, json, cmath
I=(1,0,0,1);L=(3,-4,-2,3); Li=(3,4,2,3)
def mul(a,b):return tuple(sum(a[2*i+j]*b[2*j+k] for j in range(2)) for i in range(2) for k in range(2))
def power(a,t):
 b=I
 while t: 
  if t&1:b=mul(a,b)
  t//=2;a=mul(a,a)
 return b
def av(a,v):return (a[0]*v[0]+a[1]*v[1],a[2]*v[0]+a[3]*v[1])
def det(a):return a[0]*a[3]-a[1]*a[2]
def inv(a):return (a[3],-a[1],-a[2],a[0])
gridchecks=stripchecks=0;worst=0.;translations=0
for h in range(1,63):
 p=tuple(x+y for x,y in zip(power(L,h),I));d=det(p);a=inv(p);e=power(L, h//2);g=math.gcd(*p);assert d//g**2 in (1,2)
 if h%2==0:q=e[0]+e[3];assert d==q*q
 else:q=math.isqrt(d//8);assert d==8*q*q
 # at base origin every shift L^-t (L^h+I)^-1 b is in that same group; use exact int distances modulo d.
 for t in range(1,h):
  H=mul(power(Li,t),a)
  for b in [(1,0),(-2,1),(3,-3),(1,4)]:
   x=av(H,b);assert all(z%d==0 for z in av(p,x));dr=max(min(z%d,d-z%d) for z in x)/d
   assert dr<=12*max(map(abs,b))*(3+math.sqrt(8))**(-min(t,h-t));translations+=1
 if h>5:continue
 # direct BFS in adjugate denominators (rather than presuming squares); enumerate all original roots.
 v1=(a[0],a[2]);v2=(a[1],a[3]);Q=deque([(0,0)]);S={(0,0)}
 while Q:
  x,y=Q.popleft()
  for u,v in [v1,v2]:
   z=((x+u)%d,(y+v)%d)
   if z not in S: S.add(z);Q.append(z)
 assert len(S)==d and sum(not any(z%d for z in av(p,a0)) for a0 in S)==d
 m=d//q;cs={(x%m,y%m) for x,y in S};assert len(cs)==(8 if h%2 else 1);assert all((x+i*m,y+j*m) in S for x,y in cs for i in range(q) for j in range(q));gridchecks+=1
 # choose short and long genuine displacements, also wrapped translated rectangles.
 for i in range(12):
  ax=(17*i*d//79)%d;ay=(23*i*d//91)%d;u=(23+i)*d//52;v=(35-i)*d//45
  T={(x,y) for x,y in S if (x-ax)%d<u and (y-ay)%d<v}
  if not T:
   assert q*min(u,v)<10*d;continue
  for dx,dy in [(m%d,0),((m//2)%d,(m//2)%d),next((c for c in sorted(cs) if c!=(0,0)),(0,0)),v1]:
   dx%=d;dy%=d
   if (dx,dy) not in S:continue
   Dt={((x+dx)%d,(y+dy)%d) for x,y in T};rho=F(max(min(dx,d-dx),min(dy,d-dy)),d);w=F(min(u,v),d);ratio=F(len(T^Dt),len(T))*w/(rho+F(1,q));assert ratio<=16;worst=max(worst,float(ratio));stripchecks+=1
# Exact 2-date, 2-leg return on the standard noncommutative S3 character. Tensor means expanded exactly, indicated wrong independences tested.
P=list(permutations(range(3)));ident=P[0];comp=lambda u,v:tuple(u[i] for i in v)
def prod(*w):
 y=ident
 for u in w:y=comp(y,u)
 return y
def char(w):return sum(i==j for i,j in enumerate(w))-1
# Apply permutation matrices to raw C^3 tensor, projected to standard⊗standard, trace with physical swap; entirely rational.
def std(u):return tuple(tuple(F(3*(i==u[j])-1,3) for j in range(3)) for i in range(3))
def swaptrace(A,B):return sum(A[i][j]*B[j][i] for i in range(3) for j in range(3))
labs=[0,1,2]; pair=[(P[1],P[2]),(P[3],P[4]),(P[0],P[5])];seams=wrongLegs=wrongDates=0
for f,g,k,l in product(range(3),repeat=4):
 A,B,C,D=P[f],P[g+1],P[k+2],P[l+3]; values={}
 for i,j in product(labs,repeat=2):
  x=prod(A,pair[j][0],B,pair[i][0]);y=prod(C,pair[j][1],D,pair[i][1]);val=char(comp(x,y));assert val==swaptrace(std(x),std(y));values[i,j]=val;seams+=1
 true=F(sum(values.values()),9);same=F(sum(values[i,i] for i in labs),3);detached=F(sum(char(prod(A,pair[j][0],B,pair[i][0],C,pair[s][1],D,pair[r][1])) for i,j,r,s in product(labs,repeat=4)),81);wrongDates+=true!=same;wrongLegs+=true!=detached
assert min(wrongLegs,wrongDates)>20
# Exact modulo-turn slopes. Two systems have charges ±a even under both-axis reversal, conjugating just the first reverses it. Cut piecewise ramps: many genuine errors at threshold t, yet arbitrarily many singular directions can be untouched.
profiles=0;worstr=0.
for n in (257,521,1031):
 for length in (79,122,149,208):
  for w in (-2,-1,1,2):
   M=abs(cmath.exp(2j*math.pi*w/length)-1)
   if M>.125:continue
   phase=[F(w*min(i,length),length) for i in range(n)];delta=[a-b for a,b in zip(phase,phase[-1:]+phase[:-1])];assert sum(z-round(z) for z in delta)==w
   for t in (.002,.01,.03,.065):
    # normalized scalar is allowed independently at each tolerance; evaluate every finite phase cell enumerated by the singular-value filter.
    aa=math.asin(t/2)/math.pi;pt=sorted({(float(v)+s*aa)%1 for v in set(phase) for s in (-1,1)});orig=[float(x)%1 for x in phase];ph=pt+[((x+y)/2)%1 for x,y in zip(pt,pt[1:]+[pt[0]+1])];coeff=[sum(2*abs(math.sin(math.pi*(x-y)))>t+2e-15 for x in orig) for y in ph];r=min(coeff);assert abs(w)<=8*(M+t)*r;worstr=max(worstr,abs(w)/((M+t)*r));profiles+=1
print(json.dumps(dict(genuine_small_root_groups=gridchecks,cyclic_time_translations=translations,conditional_wrapped_strips=stripchecks,largest_strip_ratio=worst,exact_ordered_two_date_seams=seams,wrong_independent_opposite_legs=wrongLegs,wrong_shared_date_labels=wrongDates,phase_optimized_bott_profiles=profiles,max_B_over_M_plus_t_times_rank=worstr),sort_keys=True,indent=2))
