if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product
from math import ceil,log,sqrt
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
def mv(A,v):a,b,c,d=A;x,y=v;return a*x+b*y,c*x+d*y
def mm(A,B):a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def powm(A,k):
 if k<0:a,b,c,d=A;A=(d,-b,-c,a);k=-k
 B=(1,0,0,1)
 for _ in range(k):B=mm(B,A)
 return B
def center(v,N):return tuple((x+N//2)%N-N//2 for x in v)
def norm(v):return max(map(abs,v))
ct=stages=0
for T in [(2,1,1,1),(-2,-1,-1,-1),(3,2,4,3),(6,-1,7,-1),(-15,8,28,-15)]:
 tr=abs(T[0]+T[3]);la=(tr+sqrt(tr*tr-4))/2;C0=4*(2+max(abs(T[0])+abs(T[1]),abs(T[2])+abs(T[3])))
 for N in (105,315,945):
  X=max(1,N//(8*max(abs(T[0])+abs(T[1]),abs(T[2])+abs(T[3]),abs(T[3])+abs(T[1]),abs(T[2])+abs(T[0]))));j0=ceil(log(N)/log(la));R=.5
  while R<X:
   rad=min(X,R*2);J=ceil(log(C0*X/R)/log(la));P=[powm(T,j0+i) for i in range(-J,J+1)];M=powm(T,j0);u=int(rad)
   for v in product(range(-u,u+1),repeat=2):
    if norm(center(mv(M,v),N))>R:assert any(norm(center(mv(A,v),N))>X for A in P)
    ct+=1
   R=rad;stages+=1
print('PASS exact modular central covering',ct,stages)
