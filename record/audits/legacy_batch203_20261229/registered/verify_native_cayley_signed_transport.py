#!/usr/bin/env python3
"""Independent exact constants and actual finite-unitary Cayley inertia vs transport. No unstated global extrapolation."""
from fractions import Fraction as Q
import math,json,numpy as np
from scipy.optimize import linear_sum_assignment

def need(ok,msg):
 if not ok: raise ArithmeticError(msg)

def guards():
 checked=0;raw={}
 for n in range(1,33):
  N=41**n; T=5*N//41;s=Q(N,10**80);a=Q(1151,1000);r=Q(1,1000)
  for stop,d,U,B,logd,Lbound,bb,far,full in [
   (32,Q(1,3000),Q(224,10**8),244,9,121,Q(2622,1000),Q(3333,100000),Q(43,1000)),
   (31,Q(1,10**6),Q(324,10**13),234,14,116,Q(3604,1000),Q(765,10**8),Q(39,10**6))]:
   if n>stop:continue
   need(sum(Q(Lbound**k,math.factorial(k)) for k in range(350))>T,'rigorous T logarithm')
   need(sum(Q(logd**k,math.factorial(k)) for k in range(75))>(1-d)/d,'rigorous d logarithm')
   c=s*s*a*a*N/(4*(1-r)**2);need(c<U and (a*s)**3*T/(3*d)<r and a*s<Q(1,2),'exact massive-dimension physical bounds')
   bd=U/9*(1/d+B/(1-d))**2;ff=2*U/9*(1/d+2*B*logd+B**2);ww=2*d*(Q(41,5)+2*bd)+ff
   need(bd<bb and ff<far and ww<full,'integrated discrepancy constants')
   raw[stop]=float(ww);checked+=1
 return checked,raw

def finite():
 rng=np.random.default_rng(4133901);tests=events=cancel=duplicates=0;maxnorm=0.
 for n in (3,5,7,9,12):
  for typ in range(6):
   a=np.sort(rng.uniform(.01,2*np.pi-.01,n))
   if typ in [0,2,4]:a[1]=a[0];duplicates+=1
   H=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));H=(H+H.conj().T)*(.16 if typ<4 else .9)/np.sqrt(n)
   if typ==0:H=np.diag(np.linspace(-.19,.25,n))
   U=np.linalg.solve(np.eye(n)-1j*H,(np.eye(n)+1j*H)@np.diag(np.exp(1j*a)))
   z=np.angle(np.linalg.eigvals(U))%(2*np.pi);cuts=np.unique(np.r_[0,2*np.pi,a,(a+np.pi)%(2*np.pi),z]);mid=(cuts[1:]+cuts[:-1])/2
   xvals=np.unique(np.r_[mid,((a+np.pi)%(2*np.pi)+7e-6)%(2*np.pi),((a+np.pi)%(2*np.pi)-9e-6)%(2*np.pi)])
   def idx(t):
    V=np.tan((a-t)/2);return int(np.sum(np.linalg.eigvalsh(np.diag(V)+H)<0)-np.sum(V<0))
   g=[]
   for t in xvals:
    val=idx(t);rankdiff=int(np.sum(z<t))-int(np.sum(a<t));g.append(val-rankdiff)
    W=np.abs(np.tan((a-t)/2))**-.5;B=(W[:,None]*H)*W[None,:];sv=np.abs(np.linalg.eigvalsh(B));sn=float(np.sum(sv**2));k=int(sum(sv>=1-1.e-10))
    need(abs(val)<=k and k<=sn+1.e-8,'actual indefinite inertia change vs singular-rank budget');cancel+= k>abs(val);events+=1
   need(max(g)==min(g),'signed shift has no false antipodal jumps; full winding agrees up to a single integer')
   avg=sum(np.diff(cuts)*np.abs([idx(t) for t in mid]))/(2*np.pi)
   cost=np.abs((a[:,None]-z[None,:]+np.pi)%(2*np.pi)-np.pi);ii,jj=linear_sum_assignment(cost);w1=float(np.sum(cost[ii,jj])/(2*np.pi))
   need(w1<=avg+1.e-11,'unfolded Hungarian W1 vs actual signed primitive integral');maxnorm=max(maxnorm,avg-w1);tests+=1
 return tests,events,int(cancel),duplicates,maxnorm
if __name__=='__main__':
 a,b=guards();n,m,c,k,x=finite();print(json.dumps(dict(exact_literal_dimension_guards=a,max_rounded_integrated_guards=b,actual_noncommuting_Cayley_paths=n,all_angle_and_antipodal_inertia_checks=m,strict_signed_cancellations_found=c,duplicate_bare_spectrum_fixtures=k,max_inertia_bound_slack_vs_Hungarian=x,scope='finite case checks and exact native constants'),sort_keys=True))
