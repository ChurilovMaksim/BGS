if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from math import gcd, comb
import sympy as s
t=s.symbols('t')
w=[256*(t-Q(5,4))**2,256*(t-Q(7,4))**2]
a=[Q(5,4),Q(3,2),Q(7,4)]
def integrate(f):
    return sum(s.integrate(f*w[i],(t,a[i],a[i+1])) for i in range(2))
assert integrate(1)==Q(8,3)
assert integrate(t)==4
assert integrate(t*t)==Q(361,60)
for k,total,atom in [(1,768,-384),(2,1152,-576)]:
    h=[t**k*wi for wi in w]
    jump=s.diff(h[1],t).subs(t,a[1])-s.diff(h[0],t).subs(t,a[1])
    integrals=sum(s.integrate(s.diff(h[i],t,2),(t,a[i],a[i+1])) for i in range(2))
    assert jump==atom and integrals== -atom and integrals-jump==total
assert Q(1152,432)==Q(8,3)
# Exact anchored gap and angular pair geometry rational grid.
count=0
for N in range(2,13):
 for nums in [list(range(N)), [0]+list(range(N-1)), [0]*N, [i*i%(N*N) for i in range(N)]]:
    xs=sorted(Q(v,N) for v in nums)
    for l in range(1,N):
      ds=[xs[(j+l)%N]+(N if j+l>=N else 0)-xs[j] for j in range(N)]
      assert sum(ds)==N*l
      for x in ds:
       count+=1
       # window-origin overlap exact via interval boundaries
       for k in range(0,2*N+1):
        u=Q(k,2)
        pts=sorted({Q(0),Q(N),(-u)%N,x%N,(x-u)%N})
        mass=0
        for lo,hi in zip(pts,pts[1:]):
          mid=(lo+hi)/2
          if (-mid)%N<u and (x-mid)%N<u:mass+=hi-lo
        assert mass==max(0,u-x)+max(0,u-(N-x))
print("795/796 rational moments, curvature TV, exact angular overlap",count)
# 797 shear identity formal exact.
z=s.symbols('z'); L=s.Matrix([[3,-4],[-2,3]]); A=s.Matrix([[1,0],[z,1]])*L
assert s.trace(A)==6-4*z and s.trace(A*L)==34-24*z
assert s.simplify((8-6*z)**2-8*(8-12*z+4*z*z))==4*z*z
assert Q(2,10**78)**2*30**120/1600>10**9
# 798 equality graph rank and overcount for all offset subgraphs through m=10.
n=0
for m in range(3,11):
 for d in range(1,m):
  if 2*d==m:continue
  for mask in range(1,1<<m):
   edges=[(j,(j+d)%m) for j in range(m) if mask>>j&1]
   vs={x for e in edges for x in e}
   comps=[]
   while vs:
    c={vs.pop()}
    while True:
     ds={x for e in edges if c.intersection(e) for x in e}-c
     if not ds:break
     c|=ds;vs-=ds
    comps.append(c)
   r=len(edges); c=len(comps); full=sum(all((j+d)%m in v and mask>>j&1 for j in v) for v in comps)
   v=sum(map(len,comps))
   assert v==r+c-full and r-full>=c+(r-c+1)//2
   n+=1
assert Q(2)- (Q(1,Q(1,2)**2)-Q(1,Q(3,2)**2))==Q(-14,9)
P=[t*(t-b)**2 for b in [Q(5,4),Q(7,4)]]
F=[-256*sum(s.diff(p,t,i) for i in range(4)) for p in P]
assert [-F[0].subs(t,a[0]),F[0].subs(t,a[1])-F[1].subs(t,a[1]),F[1].subs(t,a[2])]==[2176,-896,-2432]
print("797 exact shear and 798 graph rank, Abel and antiderivative",n)
# 799/800 modular orbit and core grammar local exact brackets.
assert all(int(x)%28==0 for x in L**6-s.eye(2))
assert all(int(x)%8==0 for x in L**4-s.eye(2))
for ell in range(4):
 v=s.Matrix([0,Q(ell,4)])
 assert all(x%1==0 for x in L**2*v-v)
D=Q(143,1000); rlo,rhi=Q(17157,100000),Q(17158,100000)
assert 7*D-(1-2*D)/6<1
alo,ahi=Q(17677,100000),Q(17678,100000)
tail=6*ahi*rhi**5/(1-rhi)
assert tail<Q(2,10000)
assert alo-2*ahi*rhi*rhi/(1-rhi)-tail>Q(164,1000)
assert alo*(1-rhi)-2*ahi*rhi**3/(1-rhi)-tail>Q(144,1000)
x=s.Matrix([Q(1,14),Q(31,35)])
assert [tuple(int(y*70%70) for y in L**j*x) for j in range(6)]==[(5,62),(47,36),(67,14),(5,48),(33,64),(53,56)]
# 801 one impulse base pulse and tail/cut strict inequalities.
x=s.Matrix([Q(1,8),Q(1,2)])
assert [((L**i*x)[0]%1) for i in range(4)]==[Q(1,8),Q(3,8),Q(1,8),Q(3,8)]
assert 4*(Q(6,5)**4)<Q(4)* (3+Q(2)*Q(141421,100000))
assert Q(3,8)+rhi*Q(70711,100000)<Q(1,2)-Q(36,10000)
for m in range(3,24):
 v=(s.eye(2)-L**m).inv()*s.Matrix([0,1])
 assert all(y.q==1 for y in (s.eye(2)-L**m)*v)
 residues={tuple(y%1 for y in L**i*v) for i in range(m)}
 assert len(residues)==m
print("799/800 modular periods and rational Green margins; 801 21 exact finite pulse periods")
