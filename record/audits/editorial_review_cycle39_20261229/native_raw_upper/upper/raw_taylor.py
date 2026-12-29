#!/usr/bin/env python3
"""Complete raw V_N two-sided finite literal comparison via primitive Weyl linear cancellation."""
from fractions import Fraction as Q
from math import comb
from cycle35_input import gauge,pi_lo,pi_hi,ck,flo,ce,sqlo,squp
import json

def add(a,b):
 c=[Q(0)]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]+=x
 for i,x in enumerate(b):c[i]+=x
 return c
def mul(a,b):
 c=[Q(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c

def sums(n,d):
 if n<0:return [0]*(d+1)
 # Sum k^j over 0<=k<=n by the binomial telescoping identity.
 v=[n+1]
 for j in range(1,d+1):
  x=(n+1)**(j+1)-sum(comb(j+1,i)*v[i] for i in range(j))
  ck(x%(j+1)==0,'Faulhaber integrality')
  v.append(x//(j+1))
 return v

def sum_poly(c,l,r,skip=1):
 if l>r:return Q(0)
 d=len(c)-1
 def basic(l,r,c):
  a=sums(l-1,d);b=sums(r,d)
  return sum((x*(v-u) for x,u,v in zip(c,a,b)),Q(0))
 total=basic(l,r,c)
 if skip>1:
  total-=basic((l+skip-1)//skip,r//skip,[x*skip**j for j,x in enumerate(c)])
 return total

def tent_poly(step,N,left):
 t=Q(step,N)
 d=Q(5,4) if left else Q(7,4)
 # Both signs square to the same quadratic.
 return [256*d*d,-512*d*t,256*t*t]

def support(N,step):
 a=5*N//(4*step)+1;b=3*N//(2*step);c=7*N//(4*step)
 return [(a,b,True),(b+1,c,False)]

def W(N,step,r):
 v=Q(0)
 for l,h,left in support(N,step):
  v+=sum_poly([Q(0)]*r+[x*Q(step,N)**r for x in tent_poly(step,N,left)],l,h)
 return v

def small_sums_controls():
 count=0
 for n in (41,97,1681):
  for h in (1,5,41):
   for r in range(3):
    brute=Q(0)
    for k in range(5*n//(4*h)+1,7*n//(4*h)+1):
     t=Q(k*h,n);brute+=max(Q(0),4-16*abs(t-Q(3,2)))**2*t**r
    ck(brute==W(n,h,r),'independent direct polynomial sum')
    count+=1
 for l in range(1,7):
  for r in range(l,l+12):
   c=[Q(1,2),Q(2,3),Q(-1,5),Q(4,7)]
   for p in (1,2,5):
    ck(sum_poly(c,l,r,p)==sum((sum(x*k**j for j,x in enumerate(c)) for k in range(l,r+1) if p==1 or k%p),Q(0)),'excluded multiple sum')
    count+=1
 return count

def kernel_budget(N):
 # Original squared tent: A_r = mean positive clock sample t^r w(t), r=0..2.
 A=[Q('2.667'),Q('4.001'),Q('6.017')]
 ck(all(W(N,1,j)/N<A[j] for j in range(3)),'finite height')
 # Exact derivative total variation 512(3/2)^r; full support endpoints
 # are C1, g_r'' >=0 on each half, center derivative jump alone is 256(3/2)^r.
 BL=[Q(514),Q(770),Q(1155)];BG=[Q(1265),Q(1897),Q(2845)]
 ck(10000<Q(N,1000),'local chord regime')
 for j in range(3):
  TV=512*Q(3,2)**j
  ck(TV/Q('.999')**2<BL[j] and pi_hi*pi_hi*TV/4<BG[j],'finite second-difference envelopes')
 lam=Q(103,2);ck(Q(82,5)*pi_lo>lam and Q(82,5)*pi_hi<52,'actual scaled grid')
 # In the small h regime h<=3 or h<=lambda/4, first 100 signed rays
 # have physical principal scaled distances below 10000 and local chord.
 def tail(j,c):
  return (BL[j]*sum(1/(Q(k)-c)**2 for k in range(1,101))+BG[j]/(100-c))/lam**2
 initial=2*tail(1,Q(0)) # real even kernel has derivative exactly zero at bare equal center
 aq=A[2]/2+tail(2,3/lam)
 # h<=3: second derivative row bound aq*h². h>=B/A: direct
 # difference+linear derivative; near center 2A0, positive ray variation.
 ca=Q('4.0');cb=Q('6.4');cross=cb/ca
 ck(aq<ca and cross<3 and cross>=1,'quadratic row')
 moderate=2*A[0]/cross+2*tail(1,Q(1,4))+initial
 large=2*A[0]*14/lam+32*BG[0]/lam**3+initial
 ck(max(moderate,large)<cb,'linear row')
 return ca,cb,{'initial_row_upper_e12':ce(initial,10**12),'quadratic_row_upper_e12':ce(aq,10**12),'moderate_linear_upper_e12':ce(moderate,10**12),'large_linear_upper_e12':ce(large,10**12)}

def level(n):
 N=41**n;T=5*N//41;s=Q(N,10**80);E,g,delta,L=gauge(n);kap=s*s*T
 u=Q(82,5)*pi_hi*E/4;v2=(Q(41,5)*g)**2;Ys=180*kap/sqlo(L);Y=Q(41,5)*Ys
 # exact full bare V and weighted linear S, all clock layers, no giant loops.
 W0=W(N,1,0);W1=W(N,1,1)
 VB=W0/N**2;S=W1/N
 for j in range(n):
  H=T//41**j
  VB+=(Q(1,41**(2*j))-Q(1,41**(2*j+2)))*W(N,H,0)
  S+=(Q(1,41**j)-Q(1,41**(j+1)))*W(N,H,1)
 Snon5=(W1-W(N,5,1))/N
 lin=2*(S*(u+Y)+Snon5*Q(1151,1000)*s)
 ca,cb,diag=kernel_budget(N)
 rem=8*(8*n+1)*(cb*u+ca*v2)
 up=VB+lin+rem;down=VB-lin-rem
 # Improved second-order finite trace lower on EVERY nontrivial bare layer.
 # Exact polynomial q(k), monotone decreasing, clip positive part by binary search.
 low=Q(0);layers=[]
 for j in range(n):
  P=41**j;H=T//P
  q=[Q(1,P),-(E+(Ys if j else 0))/P,-g*g/(2*P*P)]
  def qval(k):return q[0]+q[1]*k+q[2]*k*k
  zpoly=mul(q,q)
  sub=Q(0);count=0
  for a,b,left in support(N,H):
   if a>b or qval(a)<=0:continue
   lo=a;hi=b+1
   while hi-lo>1:
    m=(lo+hi)//2
    if qval(m)>0:lo=m
    else:hi=m
   b=lo
   ck(qval(b)>0 and (b==support(N,H)[0 if left else 1][1] or qval(b+1)<=0),'positive lower endpoint')
   sub+=sum_poly(mul(tent_poly(H,N,left),zpoly),a,b,41 if j else 1)
   count+=b-a+1-((b//41-(a-1)//41) if j else 0)
  ck(sub>=0,'nonnegative retained layer')
  low+=sub
  if count:layers.append({'j':j,'positive_count':str(count),'V_lower_floor_e12':flo(sub,10**12)})
 # Close overall two-sided guard. Use maximum of direct lower and full-kernel lower.
 lower=max(low,down)
 return {'n':n,'bare_e18':[flo(VB,10**18),ce(VB,10**18)],'S_e12':[flo(S,10**12),ce(S,10**12)],'S_non5_e12':[flo(Snon5,10**12),ce(Snon5,10**12)],'linear_upper_e12':ce(lin,10**12),'remainder_upper_e12':ce(rem,10**12),'full_kernel_lower_floor_e12':flo(down,10**12),'complete_upper_ceil_e12':ce(up,10**12),'all_layer_lower_floor_e12':flo(low,10**12),'best_lower_floor_e12':flo(lower,10**12),'layers':layers,'row_budget':diag}

if __name__=='__main__':
 print(json.dumps({'exact_direct_polynomial_controls':small_sums_controls(),'levels':[level(n) for n in (30,31,32)]},indent=2,sort_keys=True))
