if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import sympy as s
from fractions import Fraction as Q
from itertools import product
# 886 exact exterior rank under tridiagonal perturbations on all cyclic masks n<=8.
ct=0
for n in range(4,9):
 A=s.diag(*([6]*n))
 for i in range(n):A[i,(i+1)%n]=A[(i+1)%n,i]=-1
 inv=A.inv()
 for mask in range(1,(1<<n)-1):
  J=[i for i in range(n) if mask>>i&1];I=[i for i in range(n) if not(mask>>i&1)]
  c=sum((mask>>i&1) and not(mask>>((i+1)%n)&1) for i in range(n))
  B=A.copy()
  for i in J:B[i,i]+=Q(1,8)
  for i in J:
   if (i+1)%n in J:B[i,(i+1)%n]+=Q(1,16);B[(i+1)%n,i]+=Q(1,16)
  assert (B.inv()-inv).extract(I,I).rank()<=2*c
  ct+=1
# 887 compulsory/optional pin inequality exact table by statuses.
table={'DD':(4,0),'DO':(4,1),'DN':(3,1),'OD':(2,0),'ND':(2,0)}
opt={'OO':(4,1),'ON':(3,1),'NO':(3,1),'NN':(2,1)}
for a,b in product('OND',repeat=2):
 status=a+b
 for ie in ([0,1] if 'D' not in status else [0]):
  occ,c=table.get(status,opt[status] if ie else (0,0))
  assert Q(-occ,2)+c<=-status.count('D')+Q(status=='DN',2)
# 888 exact general log increment interaction telescope, arbitrary nonlinear integer toy L.
def f(x):return sum((i+1)*u**3 for i,u in enumerate(x))+sum((u*v)**2 for i,u in enumerate(x) for v in x[i+1:])
for x in product(range(-1,2),repeat=4):
 for choices in product(range(2),repeat=4):
  y=list(x);u=[]
  for a in range(4):
   Us=[]
   for j in range(a+1):
    z=list(x)
    for b in range(a-j,a):z[b]+=choices[b]
    t=z[:];t[a]+=choices[a]
    Us.append(f(t)-f(z))
   u.extend([Us[0]]+[Us[j]-Us[j-1] for j in range(1,a+1)])
   y[a]+=choices[a]
  assert sum(u)==f(y)-f(x)
# 889 rational heat bath detailed balance and exact pair normalization with nonuniform weights.
p=s.Matrix([Q(1,10),Q(2,10),Q(3,10),Q(4,10)])
T=s.eye(4)
for S,g in [([0,1,2],Q(1,7)),([1,2,3],Q(1,9)),([0,3],Q(1,8))]:
 H=s.eye(4)
 for i in S:
  for j in S:H[i,j]=(1-g if i==j else 0)+g*p[j]/sum(p[k] for k in S)
 assert s.diag(*p)*H==H.T*s.diag(*p)
 T=T*H
K=s.diag(*p).inv()*T.T*s.diag(*p)*T
assert s.diag(*p)*K==K.T*s.diag(*p) and K*s.ones(4,1)==s.ones(4,1)
for f0 in product([-1,1],repeat=4):
 f1=s.Matrix(f0)
 assert (f1.T*s.diag(*p)*K*f1)[0]==((T*f1).T*s.diag(*p)*(T*f1))[0]
# 890 actual quota cut matrix
for n in [6,12]:
 for L in product([3,4],repeat=n//2):
  for R in product([3,4],repeat=n//2):
   top=[(0,r,1) for r in R]+[(0,1,2)]*(n//2)
   bot=[(l,1,1) for l in L]+[(0,1,2)]*(n//3)+[(1,2,0)]*(n//6)
   S=sum(a==b for t,u in zip(top,bot) for a,b in zip(t,u))
   C=sum(t[(i+1)%3]==u[i] for t,u in zip(top,bot) for i in range(3))
   assert (2*S>=3*n and 2*C>=3*n)==(L==R)
# 891 open fundamental reps from fractional coordinates modulo 1; cyclic injection.
num=0
for b in range(1,5):
 A=s.diag(*([6]*b))
 for i in range(b-1):A[i,i+1]=A[i+1,i]=-1
 D=int(A.det());Ai=A.inv();x=Ai[:,0]
 # generated e_1 coset order equals D
 reps=set()
 C=s.diag(*([6]*(b+3)))
 for i in range(b+3):C[i,(i+1)%(b+3)]=C[(i+1)%(b+3),i]=-1
 Ci=C.inv()
 cyc=set()
 for k in range(D):
  v=s.Matrix([((k*x[i]+Q(1,2))%1)-Q(1,2) for i in range(b)])
  u=A*v;assert all(t.q==1 and abs(t)<=4 for t in u)
  reps.add(tuple(u));cyc.add(tuple(t%1 for t in Ci*s.Matrix(list(u)+[0,0,0])))
 assert len(reps)==len(cyc)==D
 num+=D
# 892 good-good deck bound and exact cyclic operator inverse linear impulse controls.
assert Q(8,20)<1
L=s.Matrix([[3,-4],[-2,3]])
for m in range(1,15):
 assert (s.eye(2)-L**m).det()!=0
 for j in range(m):
  for n in [s.Matrix([1,0]),s.Matrix([0,1])]:
   u=(s.eye(2)-L**m).inv()*L**(m-1-j)*n
   v=u
   for i in range(m):v=L*v+(n if i==j else s.zeros(2,1))
   assert v==u
print('886 rank',ct,'887 pin table; 888 telescope; 889 heat bath; 890 hard cut; 891 classes',num,'892 cyclic inverse')
