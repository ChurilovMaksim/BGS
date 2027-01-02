if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools, math,json

def partitions(n,cap=None):
 if n==0:yield ()
 else:
  for i in range(1,min(cap or n,n)+1):
   for p in partitions(n-i,i):yield (i,)+p

def dim(h):
 a=F(1);d=len(h)
 for i in range(d):
  for j in range(i+1,d):a*=F(j-i+h[i]-h[j],j-i)
 assert a.denominator==1
 return a.numerator

def main():
 c=0
 for k in range(2,7):
  for r in range(k+1):
   for l in partitions(r):
    for mu in partitions(k-r):
     for d in (2*k+1,2*k+4,3*k+6):
      v=tuple(-x for x in mu[::-1]);mixed=l+(0,)*(d-len(l)-len(mu))+v; pure=l+(0,)*(d-len(l));du=(0,)*(d-len(mu))+v
      D=dim(mixed);rho=F(D,dim(pure)*dim(du));rat=F(1)
      for i,a in enumerate(l):
       for j in range(d-len(v),d):
        L=j-i;b=-du[j];rat*=F(L*(L+a+b),(L+a)*(L+b))
      assert rho==rat and ((r-(k-r))*D)%d==0
      # full normalizer: contragredient SU weight iff reflected tuple equals modulo constant
      reflected=tuple(-w for w in reversed(mixed)); assert (len(set(a-b for a,b in zip(mixed,reflected)))==1)==(l==mu)
      c+=1
 neg=0
 for d in range(7,38,2):
  D=math.comb(d,2);L=2*D//d;a=(d-1)//2 # irreducible alternating square, no trace anchor
  assert F(2*a,d)-1==F(-1,d) and (F(-D,d)/L).denominator==2
  neg+=1
 print(json.dumps({'status':'PASS','weight_dimension_divisibility_duality':c,'indispensable_trace_anchor_counterexamples':neg},sort_keys=True))
if __name__=='__main__':main()
