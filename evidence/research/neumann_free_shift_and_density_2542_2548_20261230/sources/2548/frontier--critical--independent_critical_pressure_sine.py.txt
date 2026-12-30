"""Independent finite Schur and curved saddle controls. Deliberately uses known-character repeated comb + tiny atoms."""
from fractions import Fraction as Q
import numpy as np, math, json
from collections import Counter
C=Counter();E=Counter()
def ok(k,v):
 if not v:raise RuntimeError(k)
 C[k]+=1
def near(k,e,tol):
 err=float(np.max(abs(e))); E[k]=max(E[k],err); ok(k,err<tol)
def div(a,b,n):
 out=[]
 for k in range(n):
  out.append(((a[k] if k<len(a) else 0)-sum(b[l]*out[k-l] for l in range(1,min(k+1,len(b)))))/b[0])
 return out
for k in range(2,17):
 gl=[Q(((j+4)*13)%9-4,100*k) for j in range(k)]
 x=[Q(2,5)]
 for g in reversed(gl):
  x=div([g]+x,[Q(1)]+[g*d for d in x],len(x)+1)
 x=x[:k];L0=sum(map(abs,x));spent=0
 for n,g in enumerate(gl):
  L=sum(map(abs,x));h=x[0];ok('exact_reconstructed_Schur_parameter',h==g)
  y=div(x[1:],[1-h*h]+[-h*s for s in x[1:]],len(x)-1)
  diff=L-sum(map(abs,y))
  ok('exact_l1_step_loss',diff>=(1-L*L)*abs(h));spent+=abs(h);x=y
 ok('total_Schur_cost',spent<=L0/(1-L0**2))
for q in [3,9,21,41,95]:
 for a in [4.035,4.35,7.,12.,31.]:
  t=a/q
  for eps in [0.,1e-4]:
   # Tiny asymmetric off-clock population allows nontrivial deformation beyond a centered comb.
   def FF(s,y):
    z=np.exp(-q*y+1j*q*s);zz=np.exp(-y+1j*(s-.37))
    with np.errstate(divide='ignore',invalid='ignore'):
     v=(1-eps)*(1+z)/(1-z)+eps*(1+zz)/(1-zz)
     fp=(1-eps)*2j*q*z/(1-z)**2+eps*2j*zz/(1-zz)**2
    return v,fp
   def curve(s):
    s=np.asarray(s);hi=np.full(s.shape,4.);lo=np.zeros(s.shape)
    for _ in range(56):
     d=(lo+hi)/2
     R=FF(s,t*d/2)[0].real;hi=np.where(R<d,d,hi);lo=np.where(R<d,lo,d)
    d=(lo+hi)/2;b=t*d/2
    v,fp=FF(s,b);D=1+t*fp.imag/2;bp=t*fp.real/(2*D);TH=s+t*v.imag/2
    tp=1+t*(fp*(1+1j*bp)).imag/2
    return d,b,TH,tp,D,bp
   phase=2*np.pi*(np.arange(4000)+.17)/4000
   d,b,T,Tp,D,bp=curve(phase)
   near('shape_positive_root',d-FF(phase,b)[0].real,2e-13)
   near('angular_Jacobian',Tp-D*(1+bp*bp),3e-13)
   ok('positive_differentiable_profile',min(d)>.015 and min(D)>0 and min(Tp)>0)
   if eps==0:
    near('profile_unit_integral',np.mean(d*Tp)-1,4e-7)
   sc=.1234;d0,b0,phi,tp0,D0,bp0=curve(sc)
   def action(s,y):
    qlog=y/2+(1-eps)*np.log(abs(1-np.exp(-q*y+1j*q*s)))/q+eps*np.log(abs(1-np.exp(-y+1j*(s-.37))))
    return ((s-phi)**2-y*y)/(2*t)+qlog
   A=action(sc,b0);dx=9e-7/q
   test=np.array([sc+.07,sc+.28,sc-1.3,sc+2*np.pi,sc-4*np.pi])
   _,bs,Ts,tps,_,_=curve(test)
   near('curved_action_derivative',(action(test+dx,curve(test+dx)[1])-action(test-dx,curve(test-dx)[1]))/(2*dx)-(Ts-phi)/t,1e-4)
   for s in np.linspace(-4*np.pi,4*np.pi,97):
    _,bv,_,_,_,_=curve(s)
    ok('global_curve_minimum',action(s,bv)+5e-14>=A)
   for f in [.001,.24,.67,.91,1.08,1.72,5.3]:
    ok('vertical_true_stationary_max',action(sc,b0*f)<=A+1e-15)
   # Every source tested has exact first missing-mode comb threshold in unperturbed limit.
   if not eps:
    dt=curve(np.pi/q)[0];mx=curve(0.)[0]
    near('midpoint_exact_threshold',dt-np.tanh(a*dt/4),4e-14)
    near('tooth_exact_threshold',mx-1/np.tanh(a*mx/4),5e-14)
for a in [2,3.8,4]:
 for d in np.linspace(.001,2,300):ok('no_positive_midpoint_below_four',np.tanh(a*d/4)<d)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':dict(sorted(E.items())),'scope':'independent small exact rational Schur walks and genuine finite-spectrum curved saddle diagnostics, not the native asymptotic proof'},sort_keys=True,indent=2))
