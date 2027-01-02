"""Finite two-sided flag schedules and native bare L long-gap checks; not verification of true nonlinear transfer."""
import random,itertools,math,json
from fractions import Fraction as F
import mpmath as mp
r=random.Random(437085);wedge=lower=curv=split=mult=0
def arc(i,t,m):return {(i+a)%m for a in range(t)}
def comps(S,m):return 1 if len(S)==m else sum((i-1)%m not in S for i in S)
for m in range(13,79):
 for q in range(-m//4,m//4+1):
  if (m+q)%2:continue
  l=(m+q)//2
  for _ in range(31):
   d=r.randrange(1,max(2,m//6));z=r.randrange(-m//8,m//8+1);s=r.randrange(-m//8,m//8+1)
   K=[k for k in range(1,m-d) if k+z>=l and m-k+s-d>=l]
   # abstract integral wedge (physical end constraints when wide parameters are also checked separately).
   K0=[k for k in range(-2*m,2*m+1) if k+z>=l and m-k+s-d>=l]
   W=lambda n:max(0,z+s-d-n+1)
   assert len(K0)==W(q) and set(K)<=set(K0)
   if K0 and 1<=min(K0) and max(K0)<m-d:assert K==K0
   assert W(q)-2*W(q+1)+W(q+2)==int(z+s==d+q);curv+=1
   assert 2*(l+1)-(m+2)==q;wedge+=1;lower+=int(q<0 and W(q)>0)
  for _ in range(8):
   i,j=r.randrange(m),r.randrange(m);e1,e2=r.randrange(l,m),r.randrange(l,m)
   a,b=arc(i,e1,m),arc(j,e2,m);intx=a&b;nc=comps(intx,m)
   assert nc<=2 and len(a)+len(b)<=m+len(intx)
   st=(j-i)%m;hh=m//2
   old=len(arc(i,hh,m)&arc(j,hh,m))
   assert old>=abs(st-m/2)-1 and old<=len(intx)+2*max(0,m/2-l+1)
   split+=int(nc==2)
 # Genuine adverse Boolean below-half schedules: two disjoint runs at one lag.
 for l in range(max(1,m//2-3),m//2):
  if 2*l+2>m:continue
  fs=[(2,0,l),(2,l+1,l)]
  assert len({a for a,i,t in fs})==1 and fs[0][1]+fs[0][2]<fs[1][1] and sum(a!=b for (a,_,_),(b,_,_) in itertools.combinations(fs,2))==0
  mult+=1
# Exact Fourier alias test at actual native L for periodic roots and exponentially increasing test frequencies.
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
P=[I]
for j in range(608):P.append(mm(P[-1],L))
fa=0
for m in (37,64,101,179,401,607):
 a,b,c,d=P[m];a-=1;d-=1;det=a*d-b*c
 for _ in range(777):
  k=r.randrange(m//3,2*m//3+1);g=2**max(1,m//14)
  u,v=[(r.randrange(-g,g),r.randrange(-g,g)) for _ in (1,2)];A,B,C,D=P[k]
  x=u[0]+A*v[0]+C*v[1];y=u[1]+B*v[0]+D*v[1]
  assert ((d*x-c*y)%det==0 and (-b*x+a*y)%det==0)==(u==v==(0,0));fa+=1
# Positive cyclic Markov quadrature with tilted stationary law != uniform and exp-weighted near-seam windows.
M=(F(74,100),F(26,100),F(17,100),F(83,100));lam=M[0]+M[3]-1;pi=(F(17,43),F(26,43))
def pt(j,i,k):return pi[k]+lam**j*(int(i==k)-pi[k])
mk=0;bad=0
for m in (40,63,100,166,251,409):
 for k in (m//3,m//2,2*m//3):
  S=max(1,m//70)
  f=(F(2**S),F(-2**S,3));g=(F(3**S,7),F(3**S))
  trace=sum(f[i]*g[j]*pt(k,i,j)*pt(m-k,j,i) for i in range(2) for j in range(2))
  target=sum(pi[i]*f[i] for i in range(2))*sum(pi[j]*g[j] for j in range(2))
  assert abs(trace-target)<=10*6**S*lam**min(k,m-k)
  same=sum(f[i]*g[i]*pt(m,i,i) for i in range(2));bad+=int(abs(same-target)>6**S/100)
  mk+=1
# Actual eigenvalue lambda of the bare native map, exact periodic stable/unstable Green formula.
mp.mp.dps=150;lp=3+2*mp.sqrt(2);green=interval=0
for m in (83,221,361,733,1267):
 k=m//2+max(1,m//29);s=max(1,m//33);amp=lp**s
 for a in (1/lp,lp):
  if a<1:
   exact=lambda t:amp*(a**(t%m)-2*a**((t-k)%m))/(1-a**m)
   loc=lambda b,t:([1,-2][b])*amp*(a**t if t>=0 else 0)
  else:
   wait=lambda v: m-1-(v-1)%m+1 if False else ((v-1)%m+1)
   exact=lambda t:-amp*(a**(-wait(-t))-2*a**(-wait(k-t)))/(1-a**(-m))
   loc=lambda b,t:-([1,-2][b])*amp*(a**t if t<0 else 0)
  for b,t0 in enumerate((0,k)):
   for t in range(-m//10,m//10+1):
    err=abs(exact(t+t0)-loc(b,t))
    # Round-off in subtracting enormous nearly equal numbers is explicitly separate.
    assert err<=20*amp*lp**(-m//4)+30*amp*mp.mpf('1e-146')
    green+=1
 # Caution: unrelated amplifying exponential before a fixed gap would invalidate the budget.
 for z in range(100):
  aa,hh=r.randrange(1,270),r.randrange(1,59);gap=1000*aa*hh
  alpha=F(hh,24*aa);kap=F(hh*alpha,77*aa)
  for t in (F(0),kap/2,kap):
   assert aa*t+aa*alpha<hh and aa*t<hh*alpha
   interval+=1
print(json.dumps(dict(two_sided_wedges=wedge,nontrivial_below_half_placements=lower,genuine_second_differences=curv,
 wrapped_two_component_arc_intersections=split,same_offset_two_flag_adverse=mult,
 exact_native_long_gap_joint_character_tests=fa,true_eigenvalue_isolated_vs_periodic_Green=green,
 positive_tilted_markov_transfer_tests=mk,wrong_independent_nearby_window_adverse=bad,separated_uniform_exponential_budgets=interval),
 sort_keys=True,indent=2))
