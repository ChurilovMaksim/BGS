if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from math import comb
import sympy as s
# 844 determinant nonzero at exact rational test shear t≠0; generating endpoint mixed action.
L=s.Matrix([[3,-4],[-2,3]])
for t in [Q(-1,8),Q(-1,1000),Q(1,8),Q(1,1000)]:
 M=s.Matrix([[3,-4],[3*t-2,3-4*t]])
 for k in range(2,20):assert (M**k-L**k).det()!=0
slack=Q(2,3)-Q(1,100)-Q(51,100)-Q(163,1000)*Q(1792,1000)/2
assert slack>Q(618,10**6)
assert slack*700*Q(37,10)>Q(694,1000)+Q(1792,2000)
# 845 exact Schur scattering and determinant resolvent on rational orthogonal matrices.
ctr=0
for n in range(3,6):
 for shift in range(1,n):
  U=s.eye(n)[:,[(j+shift)%n for j in range(n)]]
  for h in range(1,n):
   A=U[:h,:h]; C=U[:h,h:]; B=U[h:,:h]; D=U[h:,h:]
   if (s.eye(h)-A).det()==0:continue
   R=(s.eye(h)-A).inv();X=D+B*R*C
   assert X.T*X==s.eye(n-h)
   Y=R*C
   for z in [Q(1,10),Q(1,3),Q(9,10)]:
    Sz=(s.eye(h)-z*A)*R;Mz=z*(1-z)*(s.eye(n-h)-z*X).inv()*X
    Tz=Sz+Y*Mz*Y.T
    assert Tz.inv()==((s.eye(n)-U)*(s.eye(n)-z*U).inv())[:h,:h]
    assert (s.eye(n)-z*U).det()==(s.eye(h)-A).det()*(s.eye(n-h)-z*X).det()*Tz.det()
    ctr+=1
# 846 exact bounds
H=Q(47,82)-Q(4,3)*Q(3585,100000)
assert H>Q(5253,10000)
assert Q(5,36)*(4/(1-Q(5253,10000))-2)>Q(89,100)
assert 9**80*500**31<11**31*40**80
assert 20*Q(506,10000)>1 and 4*Q(22,1000)<Q(9,100)
assert Q(482,100)/(Q(21,100)**2)<110
c=(Q(22,7))**2
t=s.symbols('t');P=1-c*t*t/6+c*c*t**4/120-c**3*t**6/5040
assert s.integrate(2*(2-t)*P**2,(t,0,Q(9,10)))>Q(31,20)
# 847 pure clock sample and cloud cross tail normalization checked in exact weights.
for N in range(3,123,2):
 ws=[16*max(0,1-4*abs(Q(m,N)-Q(3,2)))**2 for m in range(N,2*N+1)]
 assert sum(ws)<=Q(8,3)*N
# 848 cohomological discrete telescoping coefficient exact and sign under pair-shore reversal.
for J in range(2,60):
 X=[Q(J-1-k,J) if k<J-1 else 0 for k in range(J)]
 assert [X[k]-(X[k-1] if k else 0) for k in range(J)]==[1-Q(1,J)]+[-Q(1,J)]*(J-1)
# 849 tridiagonal free Hessian recurrence exact PSD minor lower bound via rational lower r+.
d0,d1=Q(1),Q(3,2)
for m in range(1,41):
 assert d1>=Q(1457,1000)**m
 d0,d1=d1,Q(3,2)*d1-Q(1,16)*d0
assert Q(969025289,10**9)<1
# 850 scalar moment constants/inequalities across n; bin occupancy counting upper bound.
for n in range(3,1000):
 assert (n-1)*(n-2)>=Q(2,9)*n*n
 for n2 in range(n-1,n+2): assert (n-1)*(n-2)<=n2*(n2-1)
for p in range(2,100):
 assert (1-Q(1,2*p))**p>=Q(1,2)
print('844 exact shears/window; 845 scattering checks',ctr,'; 846 exact bounds; 847 clock; 848 cohomology; 849 determinant; 850 occupancy constants')
