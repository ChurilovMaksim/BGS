if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import defaultdict
from math import comb
from itertools import product
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1])
def sc(a,x):return (a*x[0],a*x[1])
def neg(x):return sc(-1,x)
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def poly_mul(A,B):
    x=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):x[i+j]+=a*b
    return x
def power(A,e):
    x=[1]
    for _ in range(e):x=poly_mul(x,A)
    return x
def insert(d,k,v):d[k]=add(d[k],v)
def transfer(v,t,j):
    for _ in range(j):v=(t*v[0]-v[1],v[0])
    return v
def coeffs(t,v,q,eps):
    p=power([1,-abs(t),1],q)
    return {(s,i):(x,eps*s if i==0 else 0) for s in [-1,1] for i,x in enumerate(p)}
rows=0; aliases=0; physical=0
for t in [-4,-3,3,4,6]:
  v=(1,0)
  for q in range(1,4):
    for eps in [-2,0,1,4]:
      g=coeffs(t,v,q,eps);labels={}
      # Physical bracket coefficients divided by -π, all integer complex.
      for r in range(2*q+1,2*q+8):
        for l in range(1,6):
          h=defaultdict(lambda:(0,0));pred=defaultdict(lambda:(0,0))
          for (s,i),c in g.items():
            for (z,j),d in g.items():
              u=sc(s,transfer(v,t,i));w=sc(z,transfer(v,t,j+r))
              target=transfer(add(u,w),t,l)
              a=sc(det(u,w),mul(c,d))
              insert(h,target,a)
              k=r+j-i; out=(s,z,k,i+l)
              # exact sorted atom labels with positive k.
              assert k>=1
              x=sc(s,transfer(v,t,i+l))
              y=sc(z,transfer(v,t,i+l+k))
              assert add(x,y)==target
              # labels always unique globally (different signed atom pairs)
              if target in labels:assert labels[target]==out
              else:labels[target]=out
              # det(A^i v,A^(r+j)v) = det(v,A^k v)
              b=sc(s*z*det(v,transfer(v,t,k)),mul(c,d))
              assert a==b
              insert(pred,add(x,y),b)
          assert dict(h)==dict(pred);rows+=1;physical+=len(h)
      aliases+=len(labels)
print('exact signed physical dictionaries',rows,'physical row entries',physical,'global labeled rows',aliases)
