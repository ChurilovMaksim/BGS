#!/usr/bin/env python3
"""Independent exact rational Newton identities and phase/energy fixture, finite only."""
from fractions import Fraction as F
import numpy as np, math
from collections import defaultdict
def need(p,msg):
 if not p:raise RuntimeError(msg)
def conv(a,b):
 z=defaultdict(F)
 for i,x in a.items():
  for j,y in b.items():z[i+j]+=x*y
 return z
def test(N,a):
 # twice-mode indices, Newton recurrence from actual monic polynomial
 c=[F(0) for _ in range(N+1)];c[0]=1;c[N]=1
 for i,x in a.items():c[(N-i)//2]=2*x
 p=[F(0)]*(2*N+1)
 for m in range(1,len(p)):
  p[m]=-sum(c[j]*p[m-j] for j in range(1,min(m-1,N)+1))-(m*c[m] if m<=N else 0)
 A=defaultdict(F,{i:3*x for i,x in a.items()})
 for i,x in conv(conv(a,a),a).items():A[i]-=4*x
 ev=F(0);eu=F(0);cases=0
 for m in range(1,2*N+1):
  if 2*m<N-max(a):need(p[m]==0,'prefix failure')
  if 5*N<=4*m<=7*N:
   y=3*N-2*m;need(p[m]==F(2*m,3)*A.get(y,0),'exact complex packet coefficient');ev+=16*(1-F(2*abs(y),N))**2*(p[m]/N)**2;cases+=1
 for y,x in A.items():eu+=16*(1-F(2*abs(y),N))**2*(1+F(y*y,9*N*N))*x*x
 need(eu==ev,'normalized physical tent formula')
 return cases
def analytic():
 n=32768;t=np.arange(n)/n;z=np.exp(2j*np.pi*t);w=np.exp(2j*np.pi/3);k=0
 for r in (.3,(2/3)**(1/3),.94):
  W=np.exp(np.pi*1j*t+.5*(np.log(1+r/z)-np.log(1+r*z)));h1=W.imag;h2=(w*W).imag;a1=3*h1-4*h1**3;a2=3*h2-4*h2**3
  need(np.max(abs(a1-a2))<5e-15+12*np.max(abs(abs(W)-1)),'cubic difference');need(abs(16*np.mean(a1*a1)-8*(1-r**3))<2e-13,'energy calibration');need(abs(np.mean(h2*h2-h1*h1)-3*r/4)<2e-14,'microscopic gap separates');k+=1
 return k
if __name__=='__main__':
 q=[{-1:F(1,10),1:F(1,10)},{-3:F(1,30),-1:F(-1,15),1:F(-1,15),3:F(1,30)}];vals=sum(test(n,a) for n in (31,41,53,61) for a in q);print(f'PASS {vals} exact rational Newton-to-Chebyshev Heisenberg coefficients on eight odd spectra and all their exact scalar energies/prefixes; {analytic()} independent Möbius angle/target/microscopic gap tests.')
