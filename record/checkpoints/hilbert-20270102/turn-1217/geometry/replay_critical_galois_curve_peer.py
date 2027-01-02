"""Independent native torsion/phase tests, true finite masks, Galois subgroups, and exact weighted monomial tables."""
import math,collections,itertools,random,json
from fractions import Fraction as F
import numpy as np
from scipy.special import sici
r=random.Random(310927);cnt=collections.Counter()
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
I=(1,0,0,1);L=(3,-4,-2,3)
def power(m):
 a=L;b=I
 while m:
  if m&1:b=mm(b,a)
  a=mm(a,a);m//=2
 return b
def vp(x):
 if x==0:raise ValueError
 a=0
 while x%41==0:a+=1;x//=41
 return a
def ex(m):
 a,b,c,d=power(m);return a-1,b,c,d-1
for m in list(range(1,270))+[410,615,820,8405,2*8405]:
 a,b,c,d=ex(m);D=abs(a*d-b*c);g=math.gcd(a,b,c,d);expt=D//g
 v=0 if m%5 else 1+vp(m//5)
 assert vp(expt)==v and vp(D)==2*v
 n=1
 while 5*41**n<=m:n+=1
 if vp(D)>n:cnt['wrong_squared_group_order_adverse']+=1
 for z in range(13):
  i,j=(r.randrange(-19,20) for _ in range(2))
  x=F(d*i-b*j,a*d-b*c);y=F(-c*i+a*j,a*d-b*c);act=(F(i*j)+i*y-j*x)/2
  N=41**n;orig=(N*act)%1
  assert math.gcd(orig.denominator,41)==1
  for s in (1,3,7):
   assert (act*N*41**s)%1==(orig*pow(41,s,orig.denominator))%1
   cnt['native_actual_root_phase_frobenius_checks']+=1
# Exact geometric flight mask for all ordered proper-root-free distinctly orbiting pairs of G_m, m=2,3,4.
def grid(m):
 a,b,c,d=ex(m);D=abs(a*d-b*c);G=set([(0,0)]);q=list(G)
 while q:
  x,y=q.pop()
  for X,Y in ((x+d,y-c),(x-b,y+a)):
   u=(X%D,Y%D)
   if u not in G:G.add(u);q.append(u)
 arr=np.array(sorted(G),dtype=np.int64)
 return D,arr, (a,b,c,d)
def applied(z,D):return np.stack(((3*z[...,0]-4*z[...,1])%D,(-2*z[...,0]+3*z[...,1])%D),axis=-1)
for m in (2,3,4):
 D,G,(a,b,c,d)=grid(m);P=[G]
 for h in range(m):P.append(applied(P[-1],D))
 good=np.ones(D,dtype=bool)
 for h in range(1,m):good&=np.any(P[h]!=P[0],axis=1)
 ix=np.where(good)[0];t=m//2+m%2
 w1=(a*G[:,0]+b*G[:,1])//D;w2=(c*G[:,0]+d*G[:,1])//D
 phases=(w1*w2*D+w1*G[:,1]-w2*G[:,0])%(2*D)
 hist=np.zeros(2*D,dtype=np.int64)
 for i in ix:
  flag=np.zeros(D,dtype=bool);same=np.zeros(D,dtype=bool)
  for off in range(m):
   same|=np.all(P[off]==P[0][i],axis=1);done=[]
   for h in range(m):
    def centered(j):return (P[j%m][i]-P[(j+off)%m]+D//2)%D-D//2
    x=centered(h);y=centered(h+1)
    done.append((3*x[:,0]-4*x[:,1]==y[:,0])&(-2*x[:,0]+3*x[:,1]==y[:,1]))
   for h in range(m):
    mask=~done[(h-1)%m]
    for j in range(t):mask=mask&done[(h+j)%m]
    flag|=mask
  keep=flag&good&(~same);hist+=np.bincount((phases[i]-phases[keep])%(2*D),minlength=2*D)
  cnt['true_raw_distinct_primitive_mask_pairs_scanned']+=len(ix)-np.count_nonzero(same&good)
 for N in [41,1681]:
  den=2*D;ii=np.flatnonzero(hist)
  for j in (1,3):
   aM=pow(41,j,den)
   hM=np.zeros(den,dtype=np.int64);hN=np.zeros(den,dtype=np.int64)
   np.add.at(hM,(N*41**j*ii)%den,hist[ii]);np.add.at(hN,(N*ii)%den,hist[ii])
   perm=np.zeros(den,dtype=np.int64);np.add.at(perm,(aM*np.arange(den))%den,hN)
   assert np.array_equal(hM,perm);cnt['complete_true_geometric_mask_frequency_histograms']+=1
 cnt['true_joint_contributing_pairs']+=int(sum(hist))
# Every subgroup tested is literally fixed by the required allowed power when its quotient has bounded degree.
for q in (7,11,13,17,19,23,25,29,31,43,49,65,121,125):
 U={i for i in range(1,q) if math.gcd(i,q)==1}
 for u in U:
  H={1};v=u
  while v not in H:H.add(v);v=v*u%q
  d=len(U)//len(H);T=math.lcm(*range(1,d+1))
  assert pow(41,T,q) in H;cnt['actual_cyclotomic_quotient_power_checks']+=1
# Exact modular certificates of nonsingularity over Q (nonzero determinant modulo prime implies true nonzero).
p0=1000000007
def rank(A):
 B=[row.copy() for row in A];n=len(B);m=len(B[0]);r=0
 for c in range(m):
  y=next((x for x in range(r,n) if B[x][c]%p0),None)
  if y is None:continue
  B[y],B[r]=B[r],B[y];v=pow(B[r][c],-1,p0)
  for i in range(r+1,n):
   h=B[i][c]*v%p0
   B[i]=[(b-h*a)%p0 for a,b in zip(B[r],B[i])]
  r+=1
 return r
for H in range(1,8):
 mon=[(h-e,e) for h in reversed(range(H+1)) for e in range(h+1)]
 for gap in (1,3,5,11):
  rows=[];wrong=[]
  for i,(h1,h2) in enumerate(mon):
   radial=pow(41,-2*(1+i*gap),p0);x=radial;y=radial*(1+h2)%p0
   rows.append([pow(x,a,p0)*pow(y,b,p0)%p0 for a,b in mon]);wrong.append([pow(x,a+b,p0) for a,b in mon])
  assert rank(rows)==len(mon) and rank(wrong)<len(mon)
  cnt['true_modular_monomial_table_certificates']+=1
# Actual limiting kernel directions near the eventual asymptotic line need not be exactly that same line.
la=3+2*math.sqrt(2);th=.448
def Hlog(w):
 if w>16:return 0.
 z=la**w
 return z*(1-1/la) if w<-8 else float(sici(z)[0]-sici(z/la)[0])
def C(j):return sum(Hlog(th-v)*Hlog(th-j+v) for v in range(-19,j+21))
slope=[C(j+1)/C(j) for j in range(15,100)]
assert all(q>1/la for q in slope) and len(set(slope))==85
cnt['actual_distinct_asymptotic_kernel_directions']=len(slope)
print(json.dumps(dict(sorted(cnt.items())),indent=2,default=int))
