"""Finite related complex-orbit diagnostics for relative analytic endpoint scales.
The simplified analytic shear below is a nonnative diagnostic, not the physical generator.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json,numpy as np,mpmath as mp

def main():
  mp.mp.dps=55;t=mp.mpf('0.00001');L=mp.matrix([[3,-4],[-2,3]])
  def orb(q,p,m):
      z=mp.matrix([q,p]);H=mp.eye(2)
      for _ in range(m):
          q1,p1=L*z;Df=mp.matrix([[1,2*mp.pi*t*mp.cos(2*mp.pi*p1)],[0,1]])*L
          z=mp.matrix([q1+t*mp.sin(2*mp.pi*p1),p1]);H=Df*H
      return z,H
  def solve(q,l,m):
      P=L**m;p=(P[0,0]*(q+l)-q)/(-P[0,1])
      for _ in range(20):
          z,H=orb(q+l,p,m);dif=(z[0]-q)/H[0,1];p-=dif
          if abs(dif)<mp.mpf('1e-49'):break
      z,H=orb(q+l,p,m);assert abs(z[0]-q)<mp.mpf('1e-39')
      b=H[0,1];return p,z[1],(1-H[0,0])/b,H[1,1]/b-1/b,b
  same=cross=0;worstsame=0.;worstcross=0.;period=0
  for m in range(2,11):
      P=L**m;a,b=int(P[0,0]),-int(P[0,1]);g=math.gcd(a-1,b)
      # Include the closest bare integer-slope-alias branch pair where it exists.
      for l in (1,max(1,b//g)):
        if l>=b:continue
        r0=solve(0,0,m);s0=solve(0,l,m);d0=int(mp.nint((s0[0]-r0[0]).real));dm=int(mp.nint((s0[1]-r0[1]).real))
        for q in (mp.mpc('.2','.0001'),mp.mpc('.6','-.0001'),mp.mpc('-.17','.00005')):
            r=solve(q,0,m);s=solve(q,l,m);I=s[0]-r[0]-d0;O=s[1]-r[1]-dm
            Ip=s[2]-r[2];Op=s[3]-r[3];ratio=float((abs(Ip)+abs(Op))/(t*(abs(I)+abs(O))));worstsame=max(worstsame,ratio);assert ratio<500; same+=1
        # Exact periodic endpoint deck changes only integer momenta, not derivatives.
        r=solve(mp.mpc('.4','.0001'),0,m);s=solve(mp.mpc('.4','.0001'),b,m)
        assert abs(s[1]-r[1]-1)<mp.mpf('1e-39') and abs(s[0]-r[0]-a)<mp.mpf('1e-39')
        assert abs(s[2]-r[2])+abs(s[3]-r[3])<mp.mpf('1e-39');period+=1
      for n in (m+1,m+2):
        r0=solve(0,1,m);s0=solve(0,1,n);d0=int(mp.nint((s0[0]-r0[0]).real));dm=int(mp.nint((s0[1]-r0[1]).real));b0=max(abs(1/r0[4]),abs(1/s0[4]))
        for q in (mp.mpc('.23','.0001'),mp.mpc('.72','-.0001')):
            r=solve(q,1,m);s=solve(q,1,n);I=s[0]-r[0]-d0;O=s[1]-r[1]-dm
            Ip=s[2]-r[2];Op=s[3]-r[3];ratio=float((abs(Ip)+abs(Op))/(t*(abs(I)+abs(O))+b0));worstcross=max(worstcross,ratio);assert ratio<20;cross+=1
  # Exact geometric slope sum/normalization recurrence and elementary phase-scale grid tests.
  exact=0
  for n in range(1,151):
      assert sum(F(1,2**k) for k in range(n))==2-F(1,2**(n-1));exact+=1
  discr=[]
  for N in (2048,8192,32768,131072):
      m=int(.18*math.log(N));x=np.arange(N)/N;a=8.**(-m);v=abs(np.mean(np.exp(2j*np.pi*N*a*x*x)))
      corrected=v*math.sqrt(N*a);assert corrected<2
      discr.append({'N':N,'m':m,'phase_scale':a,'normalized_oscillation':v,'fresnel_scaled':corrected})
  print(json.dumps({'complex_same_clock_relative_ODE_controls':same,'max_same_normalized_derivative':worstsame,'complex_cross_clock_ODE_controls':cross,'max_cross_normalized_derivative':worstcross,'integer_branch_period_controls':period,'exact_projective_geometric_sums':exact,'scaled_grid_oscillation_controls':discr},indent=2,sort_keys=True))
if __name__=='__main__':main()
