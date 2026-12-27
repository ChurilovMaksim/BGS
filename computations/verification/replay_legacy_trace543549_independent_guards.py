if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import math
# independent exact Fourier arithmetic for d_j^3, complex rational pair
def mul(a,b):
 out={}
 for i,(x,y) in a.items():
  for j,(z,w) in b.items():
   u,v=out.get(i+j,(Q(0),Q(0)));out[i+j]=(u+x*z-y*w,v+x*w+y*z)
 return out
def add(*terms):
 out={}
 for a in terms:
  for k,(x,y) in a.items():
   u,v=out.get(k,(Q(0),Q(0)));out[k]=(u+x,v+y)
 return out
def scale(a,c):return {k:(x*c,y*c) for k,(x,y) in a.items()}
one={0:(Q(1),Q(0))}
cos=lambda k:{k:(Q(1,2),Q(0)),-k:(Q(1,2),Q(0))}
sin=lambda k:{k:(Q(0),Q(-1,2)),-k:(Q(0),Q(1,2))}
r=mul(add(one,scale(cos(7),-1)),add(one,cos(1)))
d=add(cos(7),scale(r,Q(1,10)),scale(mul(r,sin(1)),Q(1,100)),scale(one,Q(-1,10)))
cube=mul(mul(d,d),d)
assert cube[0]==(Q(-273,20000),Q(0))
vals=[]
for n in range(3,28,2):
 v=tuple(sum(t[i] for k,t in cube.items() if k%n==0) for i in range(2))
 assert v[1]==0 and abs(v[0])>Q(19,10000)
 vals.append((n,v[0]))
print("minimum",min(vals,key=lambda w:abs(w[1]))); assert abs(dict(vals)[9])==Q(25507,12800000)
print('exact cubic aliases',vals)
# unwrapped survivor deterministic with representative transitions, several signs & coordinate charts
Ts=[(3,2,4,3),(2,1,1,1),(-2,-1,-1,-1),(7,3,2,1),(1,3,1,4)]
count=0
for T in Ts:
 a,b,c,d=T;assert a*d-b*c==1
 U=(d,-b,-c,a)
 norm=max(abs(a)+abs(b),abs(c)+abs(d),abs(d)+abs(b),abs(c)+abs(a))
 for N in range(3,152,2):
  bound=N//(5*norm)
  ctr=lambda x:(x+N//2)%N-N//2
  get=lambda T,v:(T[0]*v[0]+T[1]*v[1],T[2]*v[0]+T[3]*v[1])
  for v in product(range(-bound,bound+1),repeat=2):
   if v==(0,0):continue
   escaped=False
   for A in [T,U]:
    w=v
    for j in range(1,math.ceil(20*math.log(2*N))+1):
     z=get(A,w);assert max(map(abs,z))<N/2
     w=tuple(map(ctr,z));assert w==z;count+=1
     if max(map(abs,w))>bound:escaped=True;break
   assert escaped
print('exact survivor transitions',count)
# modular Weyl product and cocycle gauge congruence: independent using phase on basis vectors.
cnt=0
for N in (3,5,9,15,21):
 h=pow(2,-1,N);J=lambda a:(-a[1],a[0])
 for k,c,l,d in product(range(N),repeat=4):
  x=(k,c);y=(l,d);sigma=k*d-c*l
  # W_x W_y evaluated at output j=0: W_y shifted by c
  lhs=k*h*c+l*(c+h*d)
  rhs=-h*sigma+(k+l)*h*(c+d)
  assert (lhs-rhs)%N==0;cnt+=1
print('exact modular Weyl product',cnt)
