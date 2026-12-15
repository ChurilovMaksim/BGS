"""Finite exact Stokes and cancellation checks in a nonlinear symplectic chart."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random

def insist(ok,msg):
 if not ok: raise RuntimeError(msg)
def J(u,s):return u*s+u*u*s*s/4
def lamseg(a,b):
 if a[0]==b[0]:return Q(0)
 insist(a[1]==b[1],'axis alignment')
 return J(b[0],a[1])-J(a[0],a[1])
def path(points):return sum(lamseg(a,b) for a,b in zip(points,points[1:]))
def seam(p,q,y):
 return [p,(y[0],p[1]),y,(y[0],q[1]),q]
def signed_rectangles(loops):
 # Accumulate signed lower/upper horizontal-edge contributions cell by cell.
 us=sorted({x for p in loops for x,y in p})
 ss=sorted({y for p in loops for x,y in p})
 ans=Q(0)
 for xl,xr in zip(us,us[1:]):
  for sl,sr in zip(ss,ss[1:]):
   n=0
   for loop in loops:
    for (a,y),(b,z) in zip(loop,loop[1:]):
     if y==z and y>=sr and min(a,b)<=xl<xr<=max(a,b):
      n+=1 if b>a else -1
   ans+=n*(J(xr,sr)-J(xl,sr)-J(xr,sl)+J(xl,sl))
 return ans
def main():
 R=Random(765)
 count=0;bad=0; scale_count=0
 def pt():return (Q(R.randrange(-8,9),16),Q(R.randrange(-8,9),16))
 for n in range(2,6):
  for tail in permutations(range(1,n)):
   cy=[0,*tail];P=[pt() for i in cy];Y=[pt() for i in cy]
   loops=[seam(P[i],P[k],Y[i]) for i,k in zip(cy,cy[1:]+cy[:1])]
   direct=sum(path(loop) for loop in loops)
   signed=signed_rectangles(loops)
   formula=sum(J(Y[i][0],P[i][1])-J(Y[j][0],P[i][1])
               for i,j in zip(cy,cy[-1:]+cy[:-1]))
   insist(direct==signed==formula,('nonlinear seam / Stokes mismatch',cy))
   bad+=formula!=0
   Y2=[(y[0],pt()[1]) for y in Y]
   insist(sum(path(seam(P[i],P[k],Y2[i])) for i,k in zip(cy,cy[1:]+cy[:1]))==formula,'stable shadow label dependence')
   count+=1
   for loop in loops:
    scaled=[(2*u,s/2) for u,s in loop]
    insist(path(scaled)==path(loop),'reciprocal propagation pulls back primitive')
    scale_count+=1
 insist(bad>0,'nontrivial nonlinear Stokes values')
 print('exact nonlinear seam cycles',count,'nonzero',bad,'reciprocal branch checks',scale_count)
if __name__=='__main__':main()

def branch(u,s,a,b,c,d):
 return (u/(1+a*u)+b,c*s+d)
def inverse(u,s,a,b,c,d):
 v=u-b
 return (v/(1-a*v),(s-d)/c)
def forward(u,s,schedule):
 for a,b,c,d in schedule:u,s=branch(u,s,a,b,c,d)
 return u,s
def backward(u,s,schedule):
 for a,b,c,d in reversed(schedule):u,s=inverse(u,s,a,b,c,d)
 return u,s
def moved_j(u,s,schedule):
 # Primitive double integral normalized at u=s=0, for the moved density.
 u0,s0=backward(u,s,schedule)
 ul,sl=backward(Q(0),Q(0),schedule)
 return J(u0,s0)-J(u0,sl)-J(ul,s0)+J(ul,sl)

def exact_runs():
 R=Random(97851);total=0;offsets=0;length_sum=0
 for n in range(1,13):
  for k in range(12):
   schedule=[(Q(R.choice((-1,1)),4),Q(R.choice((-1,1)),64),
              R.choice((Q(1,2),Q(1),Q(2))), Q(0) if k%2==0 else Q(R.choice((-1,1)),128))
             for _ in range(n)]
   start=Q(R.randrange(-7,8),64); last=Q(R.randrange(-7,8),64)
   initial_stable=Q(R.randrange(-7,8),32)
   xs=[start]+[Q(R.randrange(-7,8),64) for _ in range(n)]+[last]
   actual=Q(0);C=Q(0)
   for j in range(n+1):
    part=schedule[:j]
    u_plus,s=forward(xs[j],initial_stable,part)
    u_minus,z=forward(xs[j+1],initial_stable,part)
    insist(s==z,'branch not product')
    if j<n:
     next_u,_=forward(xs[j+1],initial_stable,schedule[:j+1])
     insist(branch(u_minus,s,*schedule[j])[0]==next_u,'neighbor endpoints do not join')
    actual+=moved_j(u_plus,s,part)-moved_j(u_minus,s,part)
    _,gzero=forward(Q(0),Q(0),part)
    C+=moved_j(u_plus,gzero,part)-moved_j(u_minus,gzero,part)
   insist(actual==J(start,initial_stable)-J(last,initial_stable)+C,'short-run exact telescope')
   if k%2==0:insist(C==0,'zero-anchored branch produced offset')
   offsets+=C!=0;total+=1;length_sum+=n
 insist(offsets>0,'nonzero unstable coordinate constant not tested')
 print('exact nonlinear run contractions',total,'short arcs',length_sum,'nonzero unstable constants',offsets)
if __name__=='__main__':exact_runs()
