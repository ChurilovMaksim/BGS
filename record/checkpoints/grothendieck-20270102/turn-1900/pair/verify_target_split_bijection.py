from fractions import Fraction as Q
import random,json
S=((3,-4),(-2,3)); I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def inv(A):
 a,b=A[0];c,d=A[1];det=a*d-b*c
 return ((Q(d,det),Q(-b,det)),(Q(-c,det),Q(a,det)))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def ctr(x):return tuple(a-round(a) for a in x)
def mag(x):return max(map(abs,x))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
def reduce_basis(A):
 x,y=(A[0][0],A[1][0]),(A[0][1],A[1][1])
 while True:
  if dot(y,y)<dot(x,x):x,y=y,x
  q=round(dot(x,y)/dot(x,x))
  if q==0:return ((x[0],y[0]),(x[1],y[1]))
  y=add(y,neg(scale(q,x)))
def powS(j):
 A=I
 for _ in range(j):A=mm(S,A)
 return A
def integer(x):return all(a.denominator==1 for a in x)
rng=random.Random(599)
count=0; rejected=0
for d in range(3,10):
 for e in range(3,10):
  D,E,P=powS(d),powS(e),powS(d+e)
  di,ei=inv(sub(D,I)),inv(sub(E,I))
  pi=inv(sub(P,I))
  for k in range(50):
   x=ctr(mv(di,[rng.randrange(-100000,100000) for _ in range(2)]))
   # choose y as fixed period e nearest a small perturbed lift of x
   B=reduce_basis(ei)
   i=mv(inv(B),x)
   y=mv(B,tuple(round(a)+rng.randrange(-2,3) for a in i))
   delta=ctr(add(y,neg(x))); y=add(x,delta)
   if mag(delta)>Q(1,100):rejected+=1;continue
   h0=mv(pi,mv(sub(E,I),delta))
   hd=add(mv(D,h0),neg(delta))
   z=add(x,h0); zd=add(y,hd)
   if mag(h0)>Q(1,10) or mag(hd)>Q(1,10):raise ValueError('tracking')
   if not integer(mv(sub(P,I),z)):raise ValueError('period')
   if ctr(add(mv(D,z),neg(zd)))!=(0,0):raise ValueError('seam')
   Delta=ctr(add(zd,neg(z)))
   X=add(z,neg(mv(di,Delta)))
   Y=add(zd,mv(ei,Delta))
   if X!=x or Y!=y:raise ValueError('exact inverse')
   count+=1
if count<100:raise ValueError('coverage')
print(json.dumps({'exact_join_inverse':count,'outside_patch':rejected},sort_keys=True))
