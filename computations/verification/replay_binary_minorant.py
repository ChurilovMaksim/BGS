#!/usr/bin/env python3
"""Independent physical-grid and Hermite minorant crosschecks; not an interval proof."""
import mpmath as mp, numpy as np, scipy.linalg as sla,json
from replay_binary_shift_exact import sign,phase,ck

def curve(m):
 n=2*m+1;A=[mp.cospi(mp.mpf(2*j-1)/(2*n))**2 for j in range(1,m+1)];den=[mp.fprod(a-b for b in A if b!=a) for a in A];der=[sum(1/(a-b) for b in A if b!=a) for a in A]
 def L(y):
  x=y*y;h=mp.mpf(0);p=mp.fprod(1-x/a for a in A)
  for i,a in enumerate(A):
   v=mp.fprod(x-b for b in A if b!=a)/den[i];g=1/mp.sqrt(a);dg=-g/(2*a);h+=v*v*(g*(1-2*der[i]*(x-a))+dg*(x-a))
  return (1+y*h-p*p)/2
 c=4/mp.pi**2;pts=[mp.mpf(j)/128 for j in range(-128,129)]+[mp.cospi(mp.mpf(2*j-1)/(2*n)) for j in range(1,n+1)];mx=mp.mpf(0)
 for y in pts:
  if abs(y)<mp.mpf('1e-80'):y=mp.mpf(0)
  v=L(y);mx=max(mx,v-int(y>0),-mp.mpf(1)-v,v-1);ck(v<int(y>0)+mp.mpf('1e-55') and abs(v)<=1+mp.mpf('1e-55'),'stable Hermite strip pointwise lower and bound')
 nodes=[mp.cospi(mp.mpf(2*j-1)/(2*n)) for j in range(1,n+1)];nodes[m]=mp.mpf(0);exact=sum(L(y)*(1+2*c*y) for y in nodes)/n;form=(m+c/mp.tan(mp.pi/(2*n)))/n;ck(abs(exact-form)<mp.mpf('1e-55'),'weighted Gauss sum vs closed cotangent expression');return dict(m=m,degree=4*m,points=len(pts),max_observed_lower_violation=mp.nstr(mx,4),Gauss_mean_vs_formula_error=mp.nstr(abs(exact-form),4))
def small(n):
 M=np.array([[np.exp(2j*np.pi*phase(n,x,y)/n)/np.sqrt(n) for y in range(n)] for x in range(n)]);B=np.array([[sign(x-2,n)*(y==(x-4)%n) for y in range(n)] for x in range(n)]);D,Q=sla.schur(M,output='complex');ts=np.angle(np.diag(D));gaps=np.abs(np.angle(np.exp(1j*(ts[:,None]-ts[None,:]))))/(2*np.pi);p=abs(Q.conj().T@B@Q)**2/n;val=p[gaps<.25].sum();w=mp.sinpi(mp.mpf(1)/(2*n))*n;phi=(1+mp.sqrt(5))/2
 expected=(mp.mpf(1)/2+mp.mpf(2)/(3*w*w)) if n==5 else mp.mpf(3)/5+2*phi/(5*w*w)-2/(5*phi)*(2*mp.sinpi(mp.mpf(13)/41)/(41*mp.sinpi(mp.mpf(15)/41)))**2
 ck(abs(float(expected)-val)<2e-13,'direct complete finite bare unperturbed spectrum vs exact binary gap probability');return dict(N=n,complete_bare_Schur_probability=float(val),exact_expression=mp.nstr(expected,22),absolute_error=abs(float(expected)-val))
if __name__=='__main__':
 mp.mp.dps=90;print(json.dumps(dict(scope='finite numerical controls for the proved Hermite inequality and independent complete small bare matrices; actual literal enclosures come from phase stability and rational certificate',Hermite_rows=[curve(m) for m in (1,5,11,23)],small_complete_Schur=[small(5),small(41)]),indent=2))
