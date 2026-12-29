#!/usr/bin/env python3
"""Independent Newton finite-difference polynomial summation + Arb comparison."""
from fractions import Fraction as Q
from math import comb
from flint import arb,ctx
from arb_input import gauge,A,ck,ce,flo
import argparse,json
def floorQ(x,d):return x.numerator*10**d//x.denominator

def newton(fn,l,r,d):
 if l>r:return Q(0)
 v=[fn(l+k) for k in range(d+1)]
 coeff=[]
 while v:
  coeff.append(v[0]);v=[b-a for a,b in zip(v,v[1:])]
 # Discrete Newton basis, exact sum by one hockey-stick identity.
 return sum((c*comb(r-l+1,j+1) for j,c in enumerate(coeff)),Q(0))

def halves(N,H):
 x=Q(N,H)
 # Half-open center: N odd, H divides N or 5N, so actual center never integer.
 return [(int(5*x/4)+1,int(3*x/2),Q(5,4)),(int(3*x/2)+1,int(7*x/4),Q(7,4))]

def W(N,H,r):
 t=Q(H,N)
 return sum((newton(lambda k:256*(t*k-d)**2*(t*k)**r,l,u,r+2) for l,u,d in halves(N,H)),Q(0))

def independently_guard_row(n):
 N=41**n;pi=arb.pi();lam=A(Q(82,5))*pi
 A0=A('2.667');A1=A('4.001');A2=A('6.017');local=[514,770,1155];global_=[1265,1897,2845]
 ck(lam>A('51.5') and lam<52 and Q(10000,N)<Q(1,1000),'scaled bare grid and local chord')
 for j in range(3):
  TV=A(512)*A(Q(3,2))**j
  ck(TV/A('.999')**2<local[j] and pi*pi*TV/4<global_[j] and A(W(N,1,j)/N)<[A0,A1,A2][j],'height/variation envelope')
 def tail(j,c):
  return (local[j]*sum(1/(A(k)-c)**2 for k in range(1,101))+global_[j]/(100-c))/lam**2
 initial=2*tail(1,A(0))
 aq=A2/2+tail(2,3/lam)
 ca=A(4);cb=A('6.4');cross=cb/ca
 moderate=2*A0/cross+2*tail(1,A('.25'))+initial
 large=2*A0*14/lam+32*global_[0]/lam**3+initial
 ck(aq<ca and moderate<cb and large<cb and cross<3,'directed row guards')
 return {'quadratic_upper_e12':ce(aq,12),'moderate_upper_e12':ce(moderate,12),'large_upper_e12':ce(large,12)}

def level(n):
 N=41**n;T=5*N//41;s=A(Q(N,10**80));E,g,delta=gauge(n);L=10**({30:19,31:22,32:24}[n]);kap=s*s*T
 u=A(Q(82,5))*arb.pi()*E/4;v2=(A(Q(41,5))*g)**2;Ys=180*kap/A(L).sqrt();Y=A(Q(41,5))*Ys
 VB=W(N,1,0)/N**2;S=W(N,1,1)/N
 for j in range(n):
  H=T//41**j
  VB+=(Q(1,41**(2*j))-Q(1,41**(2*j+2)))*W(N,H,0)
  S+=(Q(1,41**j)-Q(1,41**(j+1)))*W(N,H,1)
 Snon5=(W(N,1,1)-W(N,5,1))/N
 lin=2*(A(S)*(u+Y)+A(Snon5)*A('1.151')*s);rem=8*(8*n+1)*(A('6.4')*u+4*v2)
 up=A(VB)+lin+rem;down=A(VB)-lin-rem
 # Directed upper E,g,Y independently rounded into exact rational proposals.
 d=48;ee=Q(ce(E,d),10**d);gg=Q(ce(g,d),10**d);yy=Q(ce(Ys,d),10**d)
 total=Q(0);layers=[]
 for j in range(n):
  P=41**j;H=T//P;tt=Q(H,N)
  def q(k):
   t=Q(k,P)
   return Q(1,P)-t*(ee+(yy if j else 0))-t*t*gg*gg/2
  subtotal=Q(0);nr=0
  for l,r,center in halves(N,H):
   if l>r or q(l)<=0:continue
   # Direct binary bound of monotone polynomial; no division by uncertain root.
   a,b=l,r
   while a<b:
    c=(a+b+1)//2
    if q(c)>0:a=c
    else:b=c-1
   ck(q(a)>0 and (a==r or q(a+1)<=0),'positive guard')
   r=a
   fn=lambda k:256*(tt*k-center)**2*q(k)**2
   subtotal+=newton(fn,l,r,6)
   nr+=r-l+1
   if j:
    lo=(l+40)//41;hi=r//41
    subtotal-=newton(lambda k:fn(41*k),lo,hi,6)
    nr-=max(0,hi-lo+1)
  ck(subtotal>=0,'positive layer')
  total+=subtotal
  if nr:layers.append({'j':j,'positive_count':str(nr),'V_lower_floor_e12':floorQ(subtotal,12)})
 return {'n':n,'bare_e18':[floorQ(VB,18),-floorQ(-VB,18)],'S_e12':[floorQ(S,12),-floorQ(-S,12)],'S_non5_e12':[floorQ(Snon5,12),-floorQ(-Snon5,12)],'linear_upper_e12':ce(lin,12),'remainder_upper_e12':ce(rem,12),'full_kernel_lower_floor_e12':flo(down,12),'complete_upper_ceil_e12':ce(up,12),'all_layer_lower_floor_e12':floorQ(total,12),'layers':layers,'independent_row_guard':independently_guard_row(n)}
p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=256);args=p.parse_args();ctx.prec=args.bits
print(json.dumps({'levels':[level(n) for n in (30,31,32)]},indent=2,sort_keys=True))
