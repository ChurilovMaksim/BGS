if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from math import comb, factorial, prod
import random, json
p=1000000007
EX='f850a4dfa33ca0ba0c54036e9e1c8bac6c6576d17b1e53f19d0332b0788b8a55'

def rising(n,k):return prod(range(n,n+k))%p

def compositions(k,n):
 if n==1:yield (k,);return
 for j in range(k+1):
  for a in compositions(k-j,n-1):yield (j,)+a

def h(z,M):
 out=[1]+[0]*M
 for t in z:
  for m in range(1,M+1):out[m]=(out[m]+t*out[m-1])%p
 return out

def raw_d(z,m):
 n=len(z);roots=list(compositions(m,n));a=[prod(pow(x,k,p) for x,k in zip(z,r))%p for r in roots];b=[pow(v,-1,p) for v in a];total=0
 for i,r in enumerate(roots):
  for j,s in enumerate(roots):
   w=prod(comb(x+y,x) for x,y in zip(r,s))%p;total=(total+a[i]*b[j]*w)%p
 return total*factorial(m)**2*pow(rising(n,2*m),-1,p)%p

def recover_d(H,n,m,d):
 z=H[m]-sum((-1)**(m-l)*comb(n+m+l-1,m-l)*rising(n,2*l)*pow(factorial(l)**2,-1,p)*d[l] for l in range(m));return z*factorial(m)**2*pow(rising(n,2*m),-1,p)%p

def linear(A,b):
 n=len(b);A=[list(v)+[x] for v,x in zip(A,b)];
 for i in range(n):
  j=next(j for j in range(i,n) if A[j][i]%p);A[i],A[j]=A[j],A[i];v=pow(A[i][i],-1,p);A[i]=[(x*v)%p for x in A[i]]
  for j in range(n):
   if j!=i:
    v=A[j][i];A[j]=[(x-v*y)%p for x,y in zip(A[j],A[i])]
 return [x[-1] for x in A]

def main():
 q=Path(__file__).parent.parent/'early_kac/packet/one_unperturbed_step_radial_numerical_shadow_native_necklace.md';assert sha256(q.read_bytes()).hexdigest()==EX;c=Counter();r=random.Random(270101)
 for n in (3,4,5,6,7):
  for u in range(5):
   z=[r.randrange(2,p) for _ in range(n)]
   if u==4:z[1]=z[0]
   L=n*(n-1)+1;M=2*n*n+5;H=[(a*b)%p for a,b in zip(h(z,M),h([pow(x,-1,p) for x in z],M))];d=[]
   for m in range(7):
    d.append(recover_d(H,n,m,d));assert d[-1]==raw_d(z,m);c['dirichlet_radial_transform']+=1
   if u==4:continue
   R={x*pow(y,-1,p)%p for x in z for y in z};assert len(R)==L
   poly=linear([[H[i+j] for j in range(L)] for i in range(L)],[-H[i+L] for i in range(L)])+[1]
   for x in R:assert sum(a*pow(x,k,p) for k,a in enumerate(poly))%p==0;c['hankel_native_roots']+=1
   for m in range(L,M+1):assert sum(a*H[m-L+k] for k,a in enumerate(poly))%p==0;c['long_recurrence_predictions']+=1
   for i in range(L):c['nonzero_hankel_pivots']+=1
 # The triple-index incidence graph tested on a dissociated B_3 set, and on a deliberately resonant nonunique triple.
 for n in (4,5,8,11):
  z=[4**i for i in range(n)];R={x-y:(i,j) for i,x in enumerate(z) for j,y in enumerate(z) if i!=j};assert len(R)==n*(n-1)
  for x,(i,j) in R.items():
   for y,(k,l) in R.items():
    if x==y:continue
    assert ((x-y) in R)==(i==k or j==l);c['rook_pair_incidences']+=1
  for j in range(n):assert {z[i]-z[j] for i in range(n)}==set([0]+[v for v,(i0,j0) in R.items() if j0==j]);c['full_star']+=1
 # repeated roots must not be forced into the simple exponential recurrence with repeated frequency counted once
 z=[2,2,7];M=20;H=[a*b%p for a,b in zip(h(z,M),h([pow(x,-1,p) for x in z],M))];R=list({a*pow(b,-1,p)%p for a in z for b in z});assert len(R)==3
 poly=[1]
 for x in R:
  v=[0]*(len(poly)+1)
  for i,t in enumerate(poly):v[i]=(v[i]-x*t)%p;v[i+1]=(v[i+1]+t)%p
  poly=v
 assert any(sum(x*H[m+k] for k,x in enumerate(poly))%p for m in range(M-len(R)));c['repeated_competitor_confluence']+=1
 print(json.dumps({'status':'PASS','p':p,'bound_source_sha':EX,'counts':dict(c)},sort_keys=True))
if __name__=='__main__':main()
