#!/usr/bin/env python3
"""185-digit direct literal signed-flow check. The tiny fixed-time
flow is evaluated through second Taylor order; the analytic remainder
is O(1e17 t³) with the note's two-field C² bounds. Values below are a
finite numerical diagnostic, not interval certificates."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import json
import mpmath as m
def main():
  with m.workdps(185):
    tau=m.mpf(10)**-80;t=tau/(2*m.pi);P=2*m.pi
    def r(a):
      A=1-m.cos(7*a);B=1+m.cos(a);A1=7*m.sin(7*a);B1=-m.sin(a)
      return A*B,A1*B+A*B1,49*m.cos(7*a)*B+2*A1*B1-A*m.cos(a)
    def trig(a):return (-3*m.sin(a)-4*m.cos(a))/5,(-3*m.cos(a)+4*m.sin(a))/5
    def v(a):
      u,up,upp=r(a);s=m.sin(a);c=m.cos(a);g=m.mpf('.1')+s/100
      return -7*m.sin(7*a)+up*g+u*c/100,-49*m.cos(7*a)+upp*g+up*c/50-u*s/100
    def jet(z):
      x,p=z;vp,vpp=v(P*x);b,bp,bpp=(a/100 for a in r(P*x+m.pi));s,c=trig(P*p)
      X=m.matrix([-P*b*s,-P*(vp+bp*c)])
      DX=P**2*m.matrix([[-bp*s,-b*c],[-vpp-bpp*c,bp*s]])
      return X,DX
    J=m.matrix([[3,4],[-2,-3]]);C=m.matrix([[1,0],[3,4]])
    def f(z,s):
      X,DX=jet(z);return z+s*X+(s*s/2)*(DX*X)
    z=m.matrix([m.mpf(3)/17,m.mpf(2)/13])
    # F R F R = phi_g^-t J phi_g^-t J, not L^2.
    end=f(J*f(J*z,-t),-t);a,b=P*(C*(end-z));Gt=m.matrix([-b,a])/(4*P**2*t)
    x,p=z;Q=3*x+4*p;PP=-2*x-3*p
    H=m.matrix([-v(P*x)[0],v(P*Q)[0]])
    for idx,sg,l,dirs in ((1,1,PP,(m.mpf(1)/4,-m.mpf(3)/4)),(0,-1,p,(-m.mpf(3)/4,m.mpf(1)/4))):
      b,bp,_=(a/100 for a in r(P*(x,Q)[idx]+m.pi));sn,cs=trig(P*l)
      for j in (0,1):H[j]+=sg*(int(idx==j)*bp*cs-b*sn*dirs[j])
    err=max(abs(y)for y in Gt-H)
    assert err>m.mpf('1e-82') and err<m.mpf('1e-75')
    out=dict(precision_digits=185,point=['3/17','2/13'],t='1e-80/(2*pi)',angular_normalized_literal_commutator=[m.nstr(a,37)for a in Gt],difference_from_first_order_gradient=m.nstr(err,30),difference_divided_by_t=m.nstr(err/t,28),note='Second-order short-flow diagnostic; rigorous full-model box proof is separate.')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
