#!/usr/bin/env python3
"""Independent exact constituents of TRACE1883–1884; no native full W6 numerical replay."""
from fractions import Fraction as Q
from math import factorial,prod,comb
from collections import Counter
from random import Random
import json
import numpy as np

def ck(x,m):
 if not x:raise ArithmeticError(m)
rng=Random(411883)
# Exact cyclic residue polynomial convolution; no floating Fourier identities.
def cv(a,b):
 n=len(a);v=[0]*n
 for i,x in enumerate(a):
  for j,y in enumerate(b):v[(i+j)%n]+=x*y
 return v
def conj(a):return [a[(-j)%len(a)] for j in range(len(a))]
def vec(n,k,x=1):v=[0]*n;v[k%n]=x;return v
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,t):return [t*x for x in a]
def pows(n,labels,m):
 p=[0]*n
 for a,w in labels:p[(m*a)%n]+=w
 return p

def fejer():
 count=0;neg=0
 for n in (5,7,11,17):
  for _ in range(20):
   lab=[(j,rng.randrange(0,6))for j in range(n)];N=sum(w for _,w in lab)
   if not N:continue
   for H in (1,3,7):
    for b in (-3,0,4):
     lhs=[0]*n
     for m in range(b-H,b+H+1):
      p=pows(n,lab,m);lhs=add(lhs,scale(cv(p,conj(p)),H+1-abs(m-b)))
     rhs=[0]*n
     for j,a in lab:
      for k,c in lab:
       for t in range(-H,H+1):rhs=add(rhs,vec(n,(b+t)*(j-k),a*c*(H+1-abs(t))))
     ck(lhs==rhs,'translated Fejer exact residue coefficient identity');count+=1
   # Sparse-grid quadrature: polynomial support [-J,J], moments <=Q0, exact root orthogonality.
   J=3;Q0=2;M=2*(J+Q0)+1
   coeff={j:rng.randrange(-4,5)for j in range(-J,J+1)}
   for m in range(-Q0+1,Q0):
    w=[0]*M
    for t,c in coeff.items():
     for j in range(M):w[(t+m)*j%M]+=c
    # Full root sum equals M times constant coefficient; remaining coefficients uniform.
    target=vec(M,0,M*coeff.get(-m,0));diff=[a-b for a,b in zip(w,target)]
    ck(len(set(diff))==1,'prime-grid quadrature exact alias-free polynomial');count+=1
  ck(n%n==0 and vec(n,n)==vec(n,0),'alias equality trap');neg+=1
 return count,neg
# Gaussian rational algebra for independent geometric primitive cutoff.
def zadd(a,b):return (a[0]+b[0],a[1]+b[1])
def zmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zconj(a):return (a[0],-a[1])
def zscale(a,s):return (a[0]*s,a[1]*s)
z0=(Q(0),Q(0));z1=(Q(1),Q(0))
def zp(a,k):
 r=z1
 for _ in range(k):r=zmul(r,a)
 return r
def sumz(seq):
 r=z0
 for a in seq:r=zadd(r,a)
 return r

def w6():
 cases=0;cuts=0;der=0
 for d in range(1,8):
  for q in (Q(1,5),Q(2,5),Q(5,12)):
   # all signed phase arrangements checked as exact rational imaginary-axis algebra
   for j in range(-20,21):
    y=q*j;ck(y**4/(1+y*y)<=y*y*min(1,y*y),'large-field remainder derivative squared');der+=1
    for t in (Q(0),Q(1,5),Q(1)):
     ck(0<1/(1+t*y*y)<=1 and 0<=1-1/(1+t*y*y)<=min(1,y*y),'positive soft filter');der+=1
 for case in range(6):
  raw=[(d,(Q(rng.randrange(-2,3),11),Q(rng.randrange(-2,3),13)),(Q(1,101),Q(-1,127)))for d in (1,1,2,3,4,5,7)]
  M=15;A=[z0]+[(Q(rng.randrange(-4,5),17),Q(rng.randrange(-4,5),19)) for _ in range(M)]
  def b(g,m):d,p,t=g;return zscale(zadd(zp(p,m//d),zp(t,m//d)),d)if m%d==0 else z0
  rows=[[b(g,m) for m in range(M+1)] for g in raw]
  for D in (0,1,2,4,7,15):
   ix=[i for i,g in enumerate(raw)if g[0]<=D]
   lhs=sum((2*sumz(zmul(A[m],rows[i][m]) for m in range(1,M+1))[0])**2 for i in ix)
   rhs=Q(0)
   for m in range(1,M+1):
    for n in range(1,M+1):
     op=sumz(zmul(rows[i][m],zconj(rows[i][n]))for i in ix);ss=sumz(zmul(rows[i][m],rows[i][n]) for i in ix)
     rhs+=2*zadd(zmul(zmul(A[m],zconj(A[n])),op),zmul(zmul(A[m],A[n]),ss))[0]
     if m==n and m<=D:ck(op==sumz(zmul(rows[i][m],zconj(rows[i][m]))for i in range(len(raw))),'complete same clock after geometric cutoff');cuts+=1
     if m==n and m>D:ck(all(raw[i][0]<m for i in ix if rows[i][m]!=z0),'proper-repeat-only after cutoff');cuts+=1
   ck(lhs==rhs,'signed real geometric-period quadratic expansion');cases+=1
 ck(zadd(zmul(z1,z1),zmul((Q(0),Q(1)),(Q(0),Q(1))))==z0,'complete same-sign cancellation');ck(zmul(z1,z1)!=z0,'arbitrary primitive subset truncates cancellation')
 return cases,cuts,der
# Hilbert Gram determinant via monic shifted Legendre norms (independent of row elimination/Cauchy product).
def H(k):return prod(Q(1,(2*j+1)*comb(2*j,j)**2)for j in range(k))
def rank():
 cases=[(0,7,'.936','3.667','.3055','.1351','.00575','.1293',4,'.28'),(1,6,'.866','3.051','.3265','.0905','.00593','.0845',4,'.16'),(2,5,'.783','2.412','.3560','.0495','.00570','.0437',3,'.06'),(3,5,'.964','2.356','.2980','.01417','.00317','.0109',2,'.01')];margins=[]
 for p,k,rr,bb,xx,pl,qu,tv,l,kl in cases:
  r,b,x,P,U,T,K=map(Q,(rr,bb,xx,pl,qu,tv,kl));s=Q(233,1000);e=Q(807,50000);D=Q(41,5);m=9-k-p
  ck(r*x*x>s*x+e and r>0 and b>2*r and b<D and m>0,'rank table geometry')
  lo=(b-2*r)*(1/D-x*x/m);up=Q(44,7)**(k*(k-1))*b**(k*k)*H(k)**2/prod(factorial(j)**2 for j in range(1,k));ent=P*l*Q('.69')-(2**l-1)*U
  ck(lo>P and up<U and P-U>T and ent>K,'independent rank table and entropy')
  margins.append([str(lo-P),str(U-up),str(P-U-T),str(ent-K)])
 return margins
# Exact closed resonant hierarchy law, independently checked by unit half-step common-origin enumeration.
def resonant():
 cases=0;sample=0
 for n in range(1,61):
  for j in range(n):
   ell=Q(41**(j+1),5);f=8*sum(41**k for k in range(j+1));ck(f==ell-Q(1,5),'resonant deterministic fine count');l=n-j-1
   d={}
   for h in range(l):d[8*h]=Q(40,41**(h+1))
   d[8*l]=Q(4,5*41**l);d[8*l+1]=Q(1,5*41**l)
   ck(sum(d.values())==1 and sum(k*v for k,v in d.items())==Q(1,5),'exact coarse profile mean')
   ck(sum(abs(k-Q(1,5))*v for k,v in d.items())==(Q(16,41) if l else Q(8,25)),'resonant residual L1')
   cases+=1
 for n in (1,2,3):
  # Scale by 5; count at a half-integer origin with a direct prefix array.
  N=41**n;M=5*N;arr=np.zeros(M,dtype=np.int64);arr[0]=1
  for r in range(n):arr[::41**(r+1)]+=8
  ck(int(arr.sum())==N,'exact independent bare mass');p=np.r_[0,np.cumsum(np.tile(arr,2),dtype=np.int64)]
  for j in range(n):
   L=41**(j+1);got=Counter((p[np.arange(1,M+1)+L]-p[np.arange(1,M+1)]).tolist());l=n-j-1;fine=(L-1)//5
   target={fine+8*h:Q(40,41**(h+1)) for h in range(l)};target[fine+8*l]=Q(4,5*41**l);target[fine+8*l+1]=Q(1,5*41**l)
   ck({k:Q(v,M)for k,v in got.items()}==target,'direct half-origin enumeration');sample+=M
 return cases,sample
# N=41 exact cyclotomic array multiplication + independent five-dimensional cyclic-basis matrix powers.
def clark():
 p=41;alpha=15;beta=31;E=np.fromfunction(lambda x,y:(alpha*x*x+beta*x*y+alpha*y*y)%p,(p,p),dtype=int).astype(int);Z=np.zeros((p,p,p),dtype=np.int64)
 for x in range(p):
  for y in range(p):Z[x,y,E[x,y]]=1
 gauss=np.zeros(p,dtype=np.int64)
 for x in range(p):gauss[x*x%p]+=1
 def eq(a,b):d=np.asarray(a,dtype=np.int64)-np.asarray(b,dtype=np.int64);return bool(np.all(d==d[0]))
 ck(eq(np.array(cv(gauss.tolist(),gauss.tolist())),vec(p,0,p)),'exact cyclotomic Gaussian square')
 T=Z.copy();sgn=[1,-1,-1,1]
 for m in range(1,6):
  if m<5:
   tr=sum(T[i,i]for i in range(p));expected=np.array(vec(p,0,p**(m//2))) if m%2==0 else p**(m//2)*gauss
   ck(eq(tr,expected),'independent exact bare trace')
   expected=np.array(vec(p,0,sgn[m-1]*p**((m-1)//2)))if m%2 else sgn[m-1]*p**((m-2)//2)*gauss
   ck(eq(T[0,0],expected),'independent exact bare port return')
  else:
   for i in range(p):
    for j in range(p):ck(eq(T[i,j],p**2*gauss if i==j else np.zeros(p,dtype=np.int64)),'independent exact M^5 identity')
  if m<5:
   U=np.zeros_like(T)
   for k in range(p):
    for j in range(p):U[:,j,:]+=np.roll(T[:,k,:],int(E[k,j]),axis=1)
   ck(int(U.max())<=p**m,'integer coefficient range');T=U
 # cyclic basis e,M e,...; all five spectral weights positive since 4/sqrt(41)<1.
 ck(16<p,'cyclic support weights positive')
 def aa(x,y):return x[0]+y[0],x[1]+y[1]
 def mm(x,y):return x[0]*y[0]+p*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
 def nn(x):return -x[0],-x[1]
 def addpoly(a,b):
  r=a.copy()
  for i,x in b.items():r[i]=aa(r.get(i,(0,0)),x)
  return {k:v for k,v in r.items()if v!=(0,0)}
 def mulmark(a,c,k=0):return {j+k:mm(v,c)for j,v in a.items()}
 T=[[({0:(1,0)}if i==j else {})for j in range(5)]for i in range(5)]
 avg=[Q(0),Q(0)];phys=Q(0);checked=0
 for m in range(1,72):
  U=[[{} for j in range(5)]for i in range(5)]
  for k in range(5):
   nxt=(k+1)%5;co=(p,0)if nxt==0 else (0,sgn[nxt-1])
   for j in range(5):
    pol=T[k][j];U[nxt][j]=addpoly(U[nxt][j],mulmark(pol,(p,0)))
    U[0][j]=addpoly(U[0][j],mulmark(pol,co,1));U[0][j]=addpoly(U[0][j],mulmark(pol,nn(co)))
  T=U;out={}
  for i in range(5):out=addpoly(out,T[i][i])
  den=p**m;out=addpoly(out,{0:((1+35*int(m%5==0))*den,0)})
  at=(sum(x for x,y in out.values()),sum(y for x,y in out.values()));ck(at==((1+40*int(m%5==0))*den,0),'independent full power trace at physical bare pin');checked+=1
  w=16*max(Q(0),1-4*abs(Q(m,p)-Q(3,2)))**2
  if w:
   s=(sum(mm(v,v)[0]for v in out.values()),sum(mm(v,v)[1]for v in out.values()))
   for i in range(2):avg[i]+=w*Q(s[i],den*den*p*p)
   phys+=w*Q(at[0]**2,den*den*p*p)
 def sign(x,y):
  if x>=0 and y>=0:return 1 if x or y else 0
  if x<=0 and y<=0:return -1
  a=x*x-p*y*y;return (1 if a>0 else -1)*(1 if x>0 else -1)
 ck(sign(avg[0]-Q('16.7250803169733'),avg[1])>0 and sign(Q('16.7250803169734')-avg[0],-avg[1])>0,'independent cyclic matrix Haar energy')
 ck(phys==Q(60072000,2825761),'independent physical bare rational')
 return {'matrix_power_trace_controls':checked,'cyclotomic_M5_entries':p*p,'bare_pin':str(phys)}
# Exact common-uniform floor covariance, including signed negative and integer H.
def floorq(x):return x.numerator//x.denominator
def frac(x):return x-floorq(x)
def floors():
 cases=0;covs=0;vars=0
 vals=[Q(i,7)for i in range(-14,15)]
 for _ in range(112):
  xx=[rng.choice(vals)for _ in range(6)];a=[frac(x)for x in xx];cuts=sorted(set([Q(0),Q(1)]+[1-x for x in a]));rows=[]
  for l,u in zip(cuts,cuts[1:]):
   v=(l+u)/2;r=[Q(floorq(x+v))-x for x in xx]
   ck(all(z==int(v>=1-q)-q and abs(z)<=1 for z,q in zip(r,a)),'signed floor discrepancy');rows.append((u-l,r));cases+=1
  for j in range(len(a)):
   ck(sum(w*r[j]for w,r in rows)==0,'zero conditional mean')
   for k in range(len(a)):
    J=min(a[j],a[k])-a[j]*a[k];ck(sum(w*r[j]*r[k]for w,r in rows)==J and 0<=J<=Q(1,4),'exact floor covariance');covs+=1
  c=[Q(rng.randrange(-4,5),3)for _ in a];f=sum(w*sum(x*y for x,y in zip(c,r))**2 for w,r in rows);g=sum(c[j]*c[k]*(min(a[j],a[k])-a[j]*a[k])for j in range(len(a))for k in range(len(a)));ck(f==g>=0 and f<=sum(abs(x)for x in c)**2/4,'positive integrated covariance not pointwise signed test');vars+=1
 return cases,covs,vars

def dense_patch():
 z=0
 for K in range(2,1002):
  N=K**4;L=N//K**2;m=K*L
  ck(Q(m,N)==Q(1,K) and Q(K*K*L,N)==1 and Q(K*K,N)==Q(1,K*K),'dense patch exact scaling')
  ck(Q((L-1)*(K-1)**2,N)<=1 and Q((L-1)*(K-1)**2,N)>=1-Q(3,K),'local rare-tail separation');z+=1
 return z

# Independent small exact circle tests for the same matching/interval/rank logic.
def rank_circle():
 N=41;T=5;h=8;D=Q(N,T);r=Q(1);b=Q(3);tests=0;events=0
 def count(arr,t):return sum(0<((x-t)%N)<=b for x in arr)
 def points(arr):return set([Q(0),Q(N)]+[x%N for x in arr]+[(x-b)%N for x in arr])
 def interlace(arr):
  a=sorted(arr);return [(x+(a[(i+1)%N]+(N if i+1==N else 0)))/2%N for i,x in enumerate(a)]
 for _ in range(12):
  ref=[D*j for j in range(T)for _ in range(h)]+[Q(0)];first=[Q(rng.randrange(0,9),20)for _ in ref];second=[Q(rng.randrange(0,9),20)for _ in ref]
  for i in rng.sample(range(N),4):second[i]+=Q(1)
  actual=[(x+a+bb)%N for x,a,bb in zip(ref,first,second)];bad=[a+bb>r for a,bb in zip(first,second)];q=Q(sum(bad),N);e=sum(second)/N;s2=sum(a*a for a in first)/N
  if r*q>e:ck((r*q-e)**2<=s2*q,'subset Cauchy squared exact')
  for p in range(4):
   k=7-p;w=actual[:]
   for _ in range(p):w=interlace(w)
   pts=sorted(points(actual)|points(w));evt=Q(0)
   for l,u in zip(pts,pts[1:]):
    t=(l+u)/2;c=count(actual,t);d=count(w,t);ck(abs(c-d)<=p,'exact circular interlacing count budget');events+=1
    if d>=k:evt+=(u-l)/N
   good=sum(sum(not v for v in bad[j*h:(j+1)*h])>=k+p for j in range(T))
   ck(good>=T-N*q/(h+1-k-p) and evt>=good*(b-2*r)/N,'good-teeth count event lower');tests+=1
 return tests,events

if __name__=='__main__':
 a,b=fejer();c,d,e=w6();r=rank();f,g=resonant();h=clark();s,t,u=floors();v=dense_patch();w,z=rank_circle();print(json.dumps({'exact_translated_Fejer_and_grid_checks':a,'alias_traps':b,'geometric_cutoff_cases':c,'exact_geometric_clock_controls':d,'large_field_derivative_soft_filter_controls':e,'rank_margin_exact':r,'closed_resonant_cases':f,'direct_resonant_origin_cells':g,'N41_independent':h,'signed_floor_tests':s,'shared_uniform_covariance_tests':t,'integrated_positive_variance_tests':u,'dense_patch_scale_controls':v,'rank_toy_event_lower_controls':w,'circular_interlacing_count_controls':z},sort_keys=True,indent=2))
