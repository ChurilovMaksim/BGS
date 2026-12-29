if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product,combinations
from math import gcd
import json
from functools import reduce

def plane():
 p=41; count=0
 for n in range(1,151):
  e=40*p**(n-1); ee=max(1,e//p)
  H=[2,3,4,5,6,7,8,9]+[p**i+j+1 for i in range(1,n) for j in range(8,16)]
  assert all(0<h<e and h%p for h in H);assert len(set(H))==8*n
  if n>1: assert all((h*ee)%e!=0 for h in H)
  assert all(Q(h,e)!=Q(j,e) for h,j in combinations(H[:8],2));count+=len(H)
 return count

def gap_checks():
 ct=main=0
 for n in range(4,17):
  vs=[(i,i*i,i**3+i) for i in range(n)];
  for edge in range(n-1):
   # Old coordinate is middle; projected points (i,i^3+i) are strictly convex.
   # Supporting covector normal to a lower-bound edge, sign chosen to expose it above.
   C=(edge+1)**3-edge**3+1
   val=lambda x:C*x[0]-x[2]
   M=max(map(val,vs));m=min(map(val,vs));assert [j for j,z in enumerate(vs)if val(z)==M]==[edge,edge+1]
   for sign in (-1,1):
    # Full rational generic tie-breaking while allowing nonzero old weight.
    wt=lambda x:10**9*val(x)+sign*(10000*x[0]+x[1])
    sortedp=sorted(((wt(vs[i])-wt(vs[j]),i,j)for i,j in product(range(n),repeat=2)if i!=j),reverse=True);assert len({u for u,i,j in sortedp})==len(sortedp)
    t1,a,b=sortedp[0];t2,c,d=sortedp[1];assert (a==c)^(b==d);assert t1>t2>0;assert all(val(vs[i])-val(vs[j])==M-m for i,j in ((a,b),(c,d)))
    P=[(vs[i][0]-vs[j][0],vs[i][2]-vs[j][2])for i,j in ((a,b),(c,d))];assert P[0][0]*P[1][1]!=P[1][0]*P[0][1];ct+=1
    for H,K in ((3,2),(11,3),(15,14)):
     for m1,m2 in ((1,1),(H,K-1),(H-1,K),(H,K)):
      maxval=max(m1*v1+m2*v2 for v1,i,j in sortedp[:3]for v2,k,l in sortedp[:3]if (i,j)!=(k,l));assert maxval<=H*t1+K*t2 and (maxval==H*t1+K*t2)==((m1,m2)==(H,K));main+=1
 return ct,main

def mm(A,B):return [[sum(x*y for x,y in zip(row,col))for col in zip(*B)]for row in A]
def diag(X):return [[val if i==j else Q(0) for j in range(len(X))]for i,val in enumerate(X)]
def transpose(A):return list(map(list,zip(*A)))
def det2(A,B):return A[0]*B[1]-A[1]*B[0]
def grad_test():
 checks=neg=0
 for pts in [[(0,0),(1,0),(0,1),(2,3)],[(0,0),(2,1),(-1,1),(1,-2)]]:
  n=len(pts);I=diag([Q(1)]*n);M=I
  for ix,(a,b) in enumerate(((0,1),(2,3),(1,3),(0,2))):
   u=Q(1,10+ix);c=(1-u*u)/(1+u*u);s=2*u/(1+u*u);R=[x[:] for x in I];R[a][a]=R[b][b]=c;R[a][b]=s;R[b][a]=-s;M=mm(M,R)
  assert mm(M,transpose(M))==I
  for x,y in ((Q(2),Q(3)),(Q(4,3),Q(7,3)),(Q(7,2),Q(5,2))):
   Z=[x**a*y**b for a,b in pts];U=mm(diag(Z),M);V=mm(transpose(M),diag([1/z for z in Z]));assert mm(U,V)==I;F=G=I;rows=[]
   for h in range(1,8):
    F=mm(F,U);G=mm(G,V);sf=sum(F[i][i]for i in range(n));sg=sum(G[i][i]for i in range(n));rows.append(tuple(h*(sum(pts[i][j]*F[i][i]for i in range(n))*sg-sum(pts[i][j]*G[i][i]for i in range(n))*sf)for j in range(2)))
   for a,b in combinations(rows,2):assert det2(a,b)!=0;checks+=1
   for c,d in product((-2,-1,1,2),repeat=2):
    mix=[c*t+d*u for t,u in zip(rows[0],rows[3])];dup=[t*2 for t in mix];assert det2(mix,dup)==0 and det2(mix,rows[-1])!=0;neg+=1
 return checks,neg
print(json.dumps(dict(genuine_joined_valuation_controls=plane(),projected_runner_and_weight_controls=gap_checks(),exact_full_orthogonal_scatter_trace_jacobians_and_negative_controls=grad_test(),scope='Finite kernels and exact synthetic complete unmarked Floquet sums; no Monte Carlo or numerical value/rate for the infinite physical pin.'),sort_keys=True))
