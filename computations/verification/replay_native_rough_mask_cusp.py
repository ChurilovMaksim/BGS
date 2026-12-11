#!/usr/bin/env python3
"""Independent all-native first-order grid optimizers' probes (not an optimizer search), and rational enclosure of the cusp coefficient."""
from replay_native_offset_kernel import data,ck
from certify_offset_graded_singulars import PI,fmt,sqrtQ,Q
import numpy as np,json
from math import pi
def main():
 C,_=data();h={v:complex(*[float(x) for x in w]) for v,w in C.items()};c=h[8,0];A=(Q(2048,6000)*sqrtQ(Q(101))[0]/PI[1],Q(2048,6000)*sqrtQ(Q(101))[1]/PI[0]);out=[]
 for n in (257,1001,10001,100001):
  rows=[];x=np.arange(n);inv=pow(4,-1,n)
  for ph in (0,np.angle(c)/4, np.angle(c)/4+pi/4,-.37,.81):
   s=np.where(np.cos(4*pi*x/n+ph)>0,1,-1);f=np.fft.fft(s)/n;r0=np.conj(f[2])*f[-2];r1=0j
   for (p,l),a in h.items():
    # -4(k+p)+3(l-4) == -4 mod n
    k=((3*l-8)*inv-p)%n;K=3*(k+p)-2*(l-4);z=-4*(k+p)+3*(l-4);ck((z+4)%n==0,'native modular return')
    sign=-1 if K*((z+4)//n)%2 else 1;r1+=np.conj(f[K%n])*f[k]*a*2*n*np.sin(pi*(l*k+4*p)/n)*sign
   d=(np.conj(r0)*r1/abs(r0)).real;a=2048/(15*pi)*(c*np.exp(-4j*ph)).real
   ck(abs(d-a)<200/n,'finite native Moyal correlation derivative approaches signed claimed continuum harmonic');rows.append(dict(phi=round(float(ph),9),finite_derivative=round(float(d),11),classical=round(float(a),11),error=round(float(abs(d-a)),11)))
  out.append(dict(N=n,rows=rows))
 return dict(scope='outward rational cusp coefficient and true finite native derivatives at five specified binary phase probes (including positive/negative leading optimum); no practical literal finite-grid onset',cusp_coefficient=fmt(A,35),all_native_seed_mask_first_jet=out)
if __name__=='__main__':print(json.dumps(main(),indent=2))
