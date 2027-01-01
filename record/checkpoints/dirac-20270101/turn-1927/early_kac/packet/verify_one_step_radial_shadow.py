"""Finite exact balanced simplex transforms, recurrence recovery and hostile confluent competitors."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
from math import comb, factorial, gcd
import json
from sympy import nextprime, primitive_root
P=1000000007

def inv(a,p=P): return pow(int(a)%p,p-2,p)
def solve(A,b,p):
 n=len(b); M=[[int(a)%p for a in list(row)+[rhs]] for row,rhs in zip(A,b)]
 for i in range(n):
  j=next(j for j in range(i,n) if M[j][i]);M[i],M[j]=M[j],M[i];a=inv(M[i][i],p);M[i]=[(a*x)%p for x in M[i]]
  for j in range(n):
   if j!=i:
    a=M[j][i]
    if a:M[j]=[(y-a*x)%p for x,y in zip(M[i],M[j])]
 return [row[-1] for row in M]
def hlist(z,m,p):
 t=[1]+[0]*m
 for a in z:
  for j in range(1,m+1): t[j]=(t[j]+a*t[j-1])%p
 return t
def rising(n,k):return factorial(n+k-1)//factorial(n-1)
def radial_moments(z,d,p):
 # balanced bivariate generating product: a direct independent integration formula.
 c={(0,0):1}
 for a in z:
  ia=inv(a,p); e={(u,v):comb(u+v,u)*pow(a,u,p)*pow(ia,v,p)%p for u in range(d+1) for v in range(d+1)}
  C={}
  for (i,j),b in c.items():
   for u in range(d-i+1):
    for v in range(d-j+1):
     k=(i+u,j+v);C[k]=(C.get(k,0)+b*e[u,v])%p
  c=C
 return [c[m,m]*factorial(m)**2*inv(rising(len(z),2*m),p)%p for m in range(d+1)]
def H_from_d(n,d,p):
 return [sum((-1)**(m-l)*comb(n+m+l-1,m-l)*rising(n,2*l)*inv(factorial(l)**2,p)*d[l] for l in range(m+1))%p for m in range(len(d))]
def poly_mul(A,B,p):
 C=[0]*(len(A)+len(B)-1)
 for i,a in enumerate(A):
  for j,b in enumerate(B): C[i+j]=(C[i+j]+a*b)%p
 return C

def main():
 tr=roots=rook=rec=comp=hc=0
 for n in (3,4,5,6,7,8):
  p=nextprime(10**8+41*n); p=int(p); a=int(primitive_root(p)); zz=[pow(a,4**i,p) for i in range(n)]
  assert all(3*4**(n-1)<p-1 for _ in range(1));assert len(set(sum(4**i for i in j) for j in product(range(n),repeat=3)))==comb(n+2,3)
  L=n*(n-1)+1; q=2*n*n+5; powers=hlist(zz,q,p);conj=hlist([inv(x,p) for x in zz],q,p);Hs=[x*y%p for x,y in zip(powers,conj)]
  d=radial_moments(zz,14,p);H2=H_from_d(n,d,p);assert H2==Hs[:len(H2)];tr+=len(d)
  actual={1}|{x*inv(y,p)%p for x in zz for y in zz};assert len(actual)==L
  recov=solve([Hs[i:i+L] for i in range(L)],[-Hs[L+i] for i in range(L)],p)+[1]
  direct=[1]
  for r in actual:direct=poly_mul(direct,[-r,1],p)
  assert direct==recov;roots+=L
  for m in range(q-L):assert sum(b*c for b,c in zip(recov,Hs[m:]))%p==0;rec+=1
  pairs={(i,j):zz[i]*inv(zz[j],p)%p for i in range(n) for j in range(n) if i!=j};R=set(pairs.values())
  for (ij,r),(kl,s) in product(pairs.items(),repeat=2):
   if ij==kl:continue
   assert (r*inv(s,p)%p in R)==(ij[0]==kl[0] or ij[1]==kl[1]);rook+=1
  for kind in ('one-repeat','all-repeat','mixed-repeat','permuted','rotated','reflected'):
   if kind=='one-repeat': z=zz[:-1]+zz[:1]
   elif kind=='all-repeat': z=zz[:1]*n
   elif kind=='mixed-repeat': z=zz[:2]+[zz[1]]*(n-2)
   elif kind=='permuted':z=list(reversed(zz))
   elif kind=='rotated':z=[7*x%p for x in zz]
   else:z=[inv(x,p) for x in zz]
   zh=hlist(z,q,p);zc=hlist([inv(x,p) for x in z],q,p);Z=[x*y%p for x,y in zip(zh,zc)]
   D=radial_moments(z,5,p);assert H_from_d(n,D,p)==Z[:6];hc+=6
   A=[1]
   for x in z:
    for y in z:A=poly_mul(A,[-x*inv(y,p)%p,1],p)
   for m in range(q-n*n):assert sum(b*c for b,c in zip(A,Z[m:]))%p==0;comp+=1
   if kind.endswith('repeat'):assert Z[:2*n*n]!=Hs[:2*n*n]
   else:assert Z==Hs
 print(json.dumps(dict(direct_balanced_radial_transforms=tr,additional_adverse_transforms=hc,exact_recovered_roots=roots,rook_pairs=rook,native_shape_recurrence=rec,generic_companion_recurrences=comp),sort_keys=True))
if __name__=='__main__':main()
