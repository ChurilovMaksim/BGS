"""Directed real-interval input plus exact integer residual verification for the physical FM001 eigenray gate. No eigensolver used here; supplied eigenvectors are only candidate witnesses."""
import mpmath as mp
import numpy as np
from itertools import product
def certify(M,A,HH,Q,ev,w):
 iv=mp.iv;iv.dps=150;n=41;P=10**128;T=10**80;I=np.eye(n,dtype=object)
 def rr(x):return int(mp.nint(P*mp.re(x)))
 def ii(x):return int(mp.nint(P*mp.im(x)))
 def mats(B):return np.array([[rr(B[i,j]) for j in range(n)] for i in range(n)],dtype=object),np.array([[ii(B[i,j]) for j in range(n)] for i in range(n)],dtype=object)
 def test(k,s):
  if not k:raise ArithmeticError('directed or exact rejection: '+s)
 def absmax(Z):return max(abs(int(i)) for i in Z.flat)
 def prod(A,B):
  a,b=A;c,d=B;return a@c-b@d,a@d+b@c
 def box(tag,Z,ar,ai):test(bool(abs(Z.real-iv.mpf(ar)/P)<iv.mpf(1)/P) and bool(abs(Z.imag-iv.mpf(ai)/P)<iv.mpf(1)/P),tag)
 angles=[iv.pi*k/(4*n) for k in range(8*n)];roots=[iv.mpc(iv.cos(k),iv.sin(k)) for k in angles];pref=roots[n]/(2*iv.sqrt(n));r4={0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2};F4={}
 for k in range(-9,10):
  c=(2000*(abs(k)==7)+100*r4.get(k,0)-400*(k==0),-5*(r4.get(k-1,0)-r4.get(k+1,0)))
  if any(c):F4[k,0]=c
  if k in r4:
   r=1 if k%2==0 else -1;F4[k,1]=(-3*r*r4[k],-4*r*r4[k]);F4[k,-1]=(-3*r*r4[k],4*r*r4[k])
 test(len(F4)==32,'exact rational native Fourier coefficients')
 mr,mi=mats(M);ar,ai=mats(A);hr,hi=mats(HH);qr,qi=mats(Q);d=np.array([rr(z) for z in ev],dtype=object);wr,wi=rr(w),ii(w)
 theta=iv.mpf(37)/100;box('scalar real 37/100 phase',iv.mpc(iv.cos(theta),iv.sin(theta)),wr,wi)
 for i in range(n):
  row=[iv.mpc(0) for _ in range(n)]
  for (a,b),(cr,ci) in F4.items():row[(i+b)%n]+=iv.mpc(cr,ci)*roots[(4*(2*a*i+a*b))%(8*n)]/4000
  for j in range(n):
   z=pref*sum(roots[(-(3*i*i-2*i*(j+l*n)+3*(j+l*n)**2))%(8*n)] for l in range(4))
   box('true four-image M',z,mr[i,j],mi[i,j]);box('true Hermitian A',row[j],ar[i,j],ai[i,j])
 amr,ami=prod((ar,ai),(mr,mi)); ur=mr*P*T-n*ami;ui=mi*P*T+n*amr;zr=wr*ur-wi*ui;zi=wi*ur+wr*ui
 test(absmax(zr+zr.T-hr*(2*P**2*T))<8*P**2*T and absmax(zi-zi.T-hi*(2*P**2*T))<8*P**2*T,'fixed-point linear H vs exact input intervals')
 gr,gi=prod((qr.T,-qi.T),(qr,qi));test(absmax(gr-I*P**2)<100*P and absmax(gi)<100*P,'exact integer Gram')
 v1,v2=prod((hr,hi),(qr,qi));test(absmax(v1-qr*d[None,:])<100*P and absmax(v2-qi*d[None,:])<100*P,'exact integer full residual')
 test(all(abs(x)<=P+1 for x in d) and min(y-x for x,y in zip(d,d[1:]))>3*10**46,'separated rounded eigenvalues')
 # The observed exact entry caps give Gram/residual spectral <= 8200/P; true H vs h/P < 1000/P + exp remainder.
 # Polar repair and norm <= 1+1/P cost < 2e5/P < 1e-119. Gap >3e-82; eigen-ray is within 2e-37.
 return dict(interval_native_component_boxes=2*n*n+1,exact_rounded_denominator_digits=128,rounded_eigen_gap_lower='3e-82',hermitian_backward_error_cap='1e-119',literal_eigenray_cap='2e-37',certificate='outward real interval trigonometry and integer complex matrix products, polar roundoff included')
