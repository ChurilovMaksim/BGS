"""Independent circular log-potential and distinct/multiple-start tests; no imported analysis code."""
from collections import Counter
import numpy as np,json
rng=np.random.default_rng(744983);cnt=Counter();worst=Counter()
for J in [4001,6121,8153]:
 for rep in [1,3]:
  N=J*rep;src=(np.repeat(np.arange(J),rep)/J+rng.uniform(-.19,.19,size=N)/J)%1 if rep==1 else np.repeat((np.arange(J)/J+.064/J)%1,rep)
  src=np.sort(src); C=np.arange(N)/N-src;D=C.max()-C.min()+1/N;al=2*np.pi*src
  def F(z):
   v=np.exp(1j*(z-al));return ((1+v)/(1-v)).mean()
  def q(x,y):
   l=abs(1-np.exp(1j*(x-al)-abs(y)))
   if np.any(l==0):return -np.inf
   return abs(y)/2+np.log(l).mean()
  for t in [.84,.986]:
   E=16*np.pi*D/t
   if E>=1/64:continue
   for th in [0.,al[0],.195,2.77,3.98,5.5511]:
    def action(y):return -y*y/(2*t)+q(th,y)
    for y in np.array([.125,.177,.23,.25,.49,.5,.75,1,1.3])*t:
     h=F(th+1j*y)-1; assert abs(h)<=2*np.pi*D/np.sinh(y)+1e-12;cnt['true_complex_strip']+=1
    for y in np.linspace(0,t/4,13):
     loss=action(t/2)-action(y); assert loss>=t/64-1e-12;cnt['unsubtracted_vertical_loss']+=1
    z=th+1j*t/2
    for k in range(10): z=th+1j*t/2*F(z)
    assert abs(z-th-1j*t/2)<=t*E/2+8e-13;cnt['direct_true_saddles']+=1
    f0=(z.real-th)**2/(2*t)-z.imag**2/(2*t)+q(z.real,z.imag)
    for y in [0.,-t/4,t/4]:
     new=(z.real-th)**2/(2*t)-y*y/(2*t)+q(z.real,y)
     assert f0-new>=t/64-6e-13;cnt['stationary_reflected_U18']+=1
for J in [3,5,9,21,31,45]:
 for mult in [1,3,11,101]:
  N=J*mult
  for c in [.1,1.25,4.,7.]:
   e=np.mean([np.exp(-.5*c*(1+(J-1-2*k)/N)) for k in range(J)])
   a=np.exp(-c/2)*np.sinh(c*J/(2*N))/(J*np.sinh(c/(2*N)))
   worst['independent_hook_diff']=max(worst['independent_hook_diff'],abs(a-e))
   assert abs(a-e)<1e-13; cnt['comb_Casimir_vs_radial_coefficient']+=1
   assert e>.99*np.exp(-c/2); cnt['uniform_intensity_sharpness']+=1
print(json.dumps({'status':'PASS','checks':dict(cnt),'errors':dict(worst),'scope':'independent controls for true complex potential, stationary-reference replacement and exact repeated comb; no large-N simulation of Sine or original-map conclusion'},indent=2))
