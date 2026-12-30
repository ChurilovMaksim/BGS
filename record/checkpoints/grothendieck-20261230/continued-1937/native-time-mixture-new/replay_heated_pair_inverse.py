import math
from scipy.integrate import quad
checks=0;worst=0
for a in [.05,.15,.4,1.,2.,4.]:
 atom=math.exp(-2*a)
 def density(u):
  if u<1:return a*(math.exp(-2*a*(1-u))-math.exp(-2*a*(1+u)))
  return a*(1-math.exp(-4*a))*math.exp(-2*a*(u-1))
 def S(u):
  if u<=1:return u-math.exp(-2*a)*math.sinh(2*a*u)/(2*a)
  return 1-(1-math.exp(-4*a))*math.exp(-2*a*(u-1))/(4*a)
 mass=atom+quad(density,0,1)[0]+quad(density,1,math.inf)[0]
 mean=quad(lambda u:u*density(u),0,1)[0]+quad(lambda u:u*density(u),1,math.inf)[0]
 assert abs(mass-1)<1e-10 and abs(mean-1)<1e-10
 for u in [.01,.1,.4,.7,1.,1.3,2.,4.]:
  integ=quad(lambda v:min(u,v)*density(v),0,1,points=[u] if u<1 else None)[0]+quad(lambda v:min(u,v)*density(v),1,math.inf)[0]
  assert abs(integ-S(u))<3e-7
  assert abs(density(u)/(4*a*a)+S(u)-min(u,1))<1e-10;checks+=1
  for N in [101,1001,10001]:
   p=max(1,round(u*N));uN=p/N;A=math.exp(-a/N);C=math.exp(a/N)
   beta=math.exp(-2*a)*(A-C)**2*math.exp(-2*a*(p-1)/N)*math.expm1(4*a*min(p,N)/N)/math.expm1(4*a/N)
   err=abs(N*beta-density(uN));worst=max(worst,N*err)
   assert err<=1e-9+10/N
 for b in [a+.03,a+.5,a+2,a+7]:
  L=atom+quad(lambda u:math.exp(-2*b*u)*density(u),0,1)[0]+quad(lambda u:math.exp(-2*b*u)*density(u),1,math.inf)[0]
  target=atom*(1+a*a*(-math.expm1(-2*(b-a)))/(b*b-a*a));assert abs(L-target)<1e-9;checks+=1
print({'ODE_mass_stoploss_Laplace_checks':checks,'finite_hook_profile_checks':6*8*3,'max_N_scaled_profile_error':worst})
