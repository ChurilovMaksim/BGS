"""Finite geometry, full weighted response, Sine input and actual arithmetic guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import permutations, product, combinations
from random import Random
from math import comb, pi, atan2, cos, sin, sqrt
from cmath import exp
import json

def dg(a,b):
 d=(a-b)%1;return min(d,1-d)
def match(t):
 remaining=set(range(len(t)));out=[]
 for d,i,j in sorted((dg(t[i],t[j]),i,j) for i,j in combinations(range(len(t)),2)):
  if i in remaining and j in remaining:out.append((d,i,j));remaining.remove(i);remaining.remove(j)
 return out

def occ(t,w):
 cuts=sorted({F(0),F(1)}|{x%1 for x in t}|{(x-w)%1 for x in t})
 return sum(b-a for a,b in zip(cuts,cuts[1:]) if sum((x-(a+b)/2)%1<w for x in t)>=2)

def geometry():
 R=Random(89231);cells=positive=0
 for n in (5,9,13,17):
  for trial in range(35):
   t=[F(R.randrange(1000),1000) for i in range(n)]
   if trial%3==0:t[1]=t[0]+F(1,100000)
   if trial%5==0:t[-2]=t[-1]+F(1,95000)
   t=[x%1 for x in t];a=match(t);assert len(a)==n//2
   for eta in map(F,('0.009','.07','.2','.62','.95')):
    k=sum(d<=eta/n for d,*_ in a);p=occ(t,eta/n); assert 0<=p<=2*k*eta/n; positive+=p>0;cells+=1
 return dict(exact_origin_intervals= cells,positive_doublet_events=positive)

def sing(A):
 n=len(A[0]);Q=[[sum(row[i]*row[j] for row in A) for j in range(n)] for i in range(n)]
 for _ in range(2500):
  v,i,j=max((abs(Q[i][j]),i,j) for i,j in combinations(range(n),2))
  if v<2e-15:break
  ang=.5*atan2(2*Q[i][j],Q[i][i]-Q[j][j]);c,s=cos(ang),sin(ang);a,b,v=Q[i][i],Q[j][j],Q[i][j];Q[i][i]=c*c*a+2*s*c*v+s*s*b;Q[j][j]=s*s*a-2*s*c*v+c*c*b;Q[i][j]=Q[j][i]=0
  for l in range(n):
   if l in (i,j):continue
   a,b=Q[l][i],Q[l][j];Q[l][i]=Q[i][l]=c*a+s*b;Q[l][j]=Q[j][l]=-s*a+c*b
 assert all(abs(Q[i][j])<1e-12 for i,j in combinations(range(n),2));return sorted(sqrt(max(0,Q[i][i])) for i in range(n))

def jac():
 R=Random(439); rows=checks=bands=0
 for n in (5,9,13,17,21):
  for trial in range(6):
   base=[F(R.randrange(9000),9000) for _ in range((n+1)//2)]; t=list(base)+[(v+F(1+R.randrange(6),10000*n))%1 for v in base[:-1]];r=n//2;a=match(t);dates=[m for m in range(2*n) if 5*n<4*m<7*n];assert len(dates)==r
   p=[sum(exp(2j*pi*m*float(x)) for x in t) for m in dates];assert min(abs(v) for v in p)>1e-8
   for mode in ('flat','actual-amplitude','lopsided'):
    bs=[1 if mode=='flat' else (abs(z)*(1-4*abs(m/n-1.5)) if mode=='actual-amplitude' else .5+R.random()**3) for m,z in zip(dates,p)];norm=sqrt(sum(b*b for b in bs));bs=[b/norm for b in bs];A=[]
    for b,m,z in zip(bs,dates,p):
     row=[]
     for width,i,j in a:
      va=exp(2j*pi*m*float(t[i]));vb=exp(2j*pi*m*float(t[j]));q=-b*(z.conjugate()/abs(z)*(va-vb)).imag; row.append(q)
      assert abs(q)<= b*m*2*pi*float(width)+2e-12
      eps=1e-7;zp=z+va*(exp(1j*m*eps)-1)+vb*(exp(-1j*m*eps)-1);zm=z+va*(exp(-1j*m*eps)-1)+vb*(exp(1j*m*eps)-1);df=(abs(zp)**2-abs(zm)**2)/(2*eps);assert abs(b*df/(2*m*abs(z))-q)<5e-8;rows+=1
     A.append(row)
    s=sing(A)
    for eta in map(F,('.00036','.001','.009','.077','.62')):
     p2=float(occ(t,eta/n)); Femp=sum(v<=7*pi/sqrt(2)*float(eta)+2e-9 for v in s)/r; assert p2<=4*r/n*float(eta)*Femp+1e-12;checks+=1
    bands+=1
 return dict(complete_angular_gradient_entries=rows,weighted_square_band_systems=bands,adversarial_weight_occupancy_singular_bounds=checks)

def native():
 T=10**80
 for n in range(1,25):
  N=41**n;r=(N-1)//2;lo=5*N//4+1;hi=(7*N-1)//4;assert hi-lo+1==r;assert (N-5*N//41)//2==18*N//41
  assert F(10*N*N,T)<F(26,1000); assert 7**2*2<100
 assert F(10*41**2,T)==F(1681,10**79)
 assert all(1.0*(k>=2)>=comb(k,2)-2*comb(k,3) for k in range(100))
 dets=0
 for h in (.009,.033,.08,.19):
  for x,y,z in product((0,.15,.49,.79,1), repeat=3):
   K=lambda a,b: 1 if a==b else sin(pi*h*(a-b))/(pi*h*(a-b))
   a,b,c=K(x,y),K(y,z),K(z,x);det=1+2*a*b*c-a*a-b*b-c*c;assert -1e-13<=det<=1-a*a+1e-13;dets+=1
 return dict(literal_tower_dimension_guards=24,endpoint_count_inequalities=100,sine_three_point_gram_bounds=dets)

def swap():
 ctr=0
 for delta in (.00013,.033,.76):
  n=5;theta=(.3,.3+delta,.97,2.1,4.2);dates=(51,53,60,74);w=(.21,.1,.39,.3);t=sum(a*b for a,b in zip(dates,w));T=0
  for masks in product((1,1j,-1,-1j),repeat=3):
   ss=0
   for s,weight in zip(dates,w):
    v=[exp(1j*(s-t)*a) for a in theta[:2]];p=sum(m*exp(1j*s*a) for a,m in zip(theta[2:],masks));x=abs(p+v[0]-v[1])**2;y=abs(p-v[0]+v[1])**2;ss+=weight*(x-y)**2/(16*(n-2))
   T+=ss/64;ctr+=1
  rhs=.5*sum(weight*abs(1-exp(1j*(s-t)*delta))**2 for s,weight in zip(dates,w)); assert abs(T-rhs)<1e-13;var=sum(weight*(s-t)**2 for s,weight in zip(dates,w));assert rhs<=.5*var*delta**2+1e-13
 return dict(phase_swap_weighted_clock_cases=ctr)
if __name__=='__main__':print(json.dumps(dict(geometry(),**jac(),**native(),**swap()),sort_keys=True))
