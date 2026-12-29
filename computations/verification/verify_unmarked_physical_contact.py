if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math,json

def mul(A,B,p):
 c={}
 for (i,j),u in A.items():
  for (k,l),v in B.items():c[i+k,j+l]=(c.get((i+k,j+l),0)+u*v)%p
 return {key:v for key,v in c.items()if v}
def det(a,p):
 a=[r[:] for r in a];d=1
 for j in range(len(a)):
  rows=[r for r in range(j,len(a))if a[r][j]%p]
  if not rows:return 0
  r=rows[0];
  if r!=j:a[j],a[r]=a[r],a[j];d=-d
  dd=a[j][j]%p;d=d*dd%p;inv=pow(dd,-1,p)
  for i in range(j+1,len(a)):
   k=a[i][j]*inv%p
   for l in range(j,len(a)):a[i][l]=(a[i][l]-k*a[j][l])%p
 return d

def calc():
 tests=nr=0;bad=0;checks=0
 for p in (1009,1031,1063):
  sq=next(j for j in range(p)if j*j%p==2)
  pts=[(-1,-1),(0,1),(2,0),(1,-2)];A={};B={}
  for (i,j),(k,l) in product(pts,repeat=2):
   x,y=i-k,j-l;A[x,y]=A.get((x,y),0)+1;B[2*x,2*y]=B.get((2*x,2*y),0)+1
  for d in (1,2,3):
   mons=[]
   for m in range(d+1):
    for i in range(m+1):
     f={(0,0):1}
     for _ in range(i):f=mul(f,A,p)
     for _ in range(m-i):f=mul(f,B,p)
     mons.append(f)
   dim=len(mons);assert dim==(d+1)*(d+2)//2
   for x,y in ((2,3),(3,4),(2,7),(4,9)):
    M=[[sum(c*pow(x,i,p)*pow(y,j,p)*pow((i+sq*j)%p,k,p) for(i,j),c in f.items())%p for f in mons]for k in range(dim)];z=det(M,p)
    tests+=1;nr+=z!=0;bad+=z==0
    # A nonzero modular determinant certifies an exactly nonzero algebraic jet at this synthetic torus specialization.
    if z:
     for t in (1,2,3):
      pts2=list(range(dim));V=[[pow(a,l,p) for l in range(dim)]for a in pts2];E=[[(sum(V[i][l]*pow(t,l,p)*M[l][j] for l in range(dim)))%p for j in range(dim)]for i in range(dim)];assert det(E,p)==det(V,p)*pow(t,dim*(dim-1)//2,p)*z%p;checks+=1
 assert nr>=32
 return tests,nr,bad,checks

def arcs():
 count=0;maxerr=0
 for x,y in product((-.6,-.3,0,.4,.7),repeat=2):
  dens=1/(math.pi**2*math.sqrt((1-x*x)*(1-y*y)))
  for a,b in ((1e-2,1e-3),(1e-3,1e-5),(1e-4,2e-6)):
   prob=(math.acos(x-a)-math.acos(x+a))*(math.acos(y-b)-math.acos(y+b))/math.pi**2;err=abs(prob/(4*a*b*dens)-1);assert err<.0002;maxerr=max(err,maxerr);count+=1
 return count,maxerr
print(json.dumps(dict(exact_multimonomial_unmarked_model_wronskians=calc(),regular_value_rectangles=arcs(),scope='Finite kernels of physical Wronskian and conditional positive density; neither these specializations nor these smooth densities are the literal irregular dimension law.'),sort_keys=True))
