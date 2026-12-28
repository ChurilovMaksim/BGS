"""Exact finite independent test, not Lean proof or native spectrum test."""
from itertools import product, permutations
from math import factorial
import sys

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(c,a): return (c*a[0],c*a[1])
def total(xs):
 a=(0,0)
 for x in xs: a=add(a,x)
 return a
def prod(xs):
 a=(1,0)
 for x in xs: a=mul(a,x)
 return a
roots=((1,0),(0,1),(-1,0),(0,-1))
def partitions(k):
 if not k: yield (); return
 for p in partitions(k-1):
  yield p+((k-1,),)
  for i in range(len(p)):
   yield p[:i]+(p[i]+(k-1,),)+p[i+1:]
def check(x,m):
 ps=list(partitions(len(m)))
 if len(ps)!={2:2,3:5}[len(m)]: raise ArithmeticError("partition count mismatch")
 def trace(s): return total(roots[(z*s)%4] for z in x)
 actual=total(prod(roots[(x[j]*s)%4] for j,s in zip(q,m)) for q in permutations(range(len(x)),len(m)))
 du=total(prod(scale((-1)**(len(b)-1)*factorial(len(b)-1),trace(sum(m[i] for i in b))) for b in p) for p in ps)
 if len(m)==2:
  a,b=m
  exp=add(mul(trace(a),trace(b)),scale(-1,trace(a+b)))
 else:
  a,b,c=m
  exp=total((prod((trace(a),trace(b),trace(c))),scale(-1,mul(trace(a+b),trace(c))),scale(-1,mul(trace(a+c),trace(b))),scale(-1,mul(trace(b+c),trace(a))),scale(2,trace(a+b+c))))
 if not du==actual==exp: raise AssertionError((x,m,du,actual,exp))


def main():
    counts={}
    for k in (2,3):
     count=0
     for N in range(5):
      for x in product(range(4),repeat=N):
       for m in product(range(-2,3),repeat=k):
        check(x,m); count+=1
     counts[k]=count
    print("Exact Gaussian-integer checks:",counts,"total",sum(counts.values()),"optimization",sys.flags.optimize)

if __name__ == "__main__":
    main()
