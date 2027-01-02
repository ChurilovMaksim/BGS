"""Independent controls for f614501c. No native traces are estimated numerically."""
import json, math
from fractions import Fraction as Q
import numpy as np
from scipy import special
rng=np.random.default_rng(12604497)
cases=0
worst_identity=0
max_defect=0
raw_adverse=[]
for N in (5,8,11,23):
 for d in (4,8):
  H=N*d
  x=(np.arange(H)+.5)/d
  for k in (min(H,2*d),min(H,4*d),H):
   L=k/d
   for mode in (1,3,N,2*N+1):
    t=mode/N
    for j in range(9):
     # Marked grid. Half-grid origin, exact equal-length compact test periodization.
     yy=(np.zeros(N,dtype=int) if j==0 else
        (d*np.arange(N) if j==1 else rng.integers(0,H,N)))/d
     o=np.floor((yy[None,:]-x[:,None])/N)
     z=yy[None,:]-x[:,None]-o*N   # [0,N)
     box=(z<L).astype(float)/L
     C=box.sum(axis=1); F=(box*np.exp(2j*np.pi*t*z)).sum(axis=1)
     a=(np.exp(2j*np.pi*t*L)-1)/(2j*np.pi*t*L)
     cc=np.exp(2j*np.pi*t*x)
     trace=np.exp(2j*np.pi*t*yy).mean()
     err=max(abs(C.mean()-1),abs((cc*F).mean()-trace),
             abs((cc*(F-a)).mean()-trace))
     worst_identity=max(worst_identity,float(err))
     J=np.minimum(abs(F),1)+np.maximum(1-C,0)
     J0=(np.minimum(abs(F-a),2)+np.maximum(1-C,0))/2
     defect=max(-J.min(),J.max()-1,-J0.min(),J0.max()-1,abs(trace)-J.mean(),abs(trace)/2-J0.mean())
     max_defect=max(max_defect,float(defect))
     if j==0 and L==2 and mode==N:
      raw_adverse.append(float(np.minimum(abs(F),1).mean()))
     cases+=1
assert worst_identity<2e-13 and max_defect<2e-13
def exact_sine_var(L):
 si,ci=special.sici(2*math.pi*L)
 return (2*math.sin(math.pi*L)**2+2*math.pi*L*(math.pi/2-si)+np.euler_gamma+math.log(2*math.pi*L)-ci)/math.pi**2
Ls=np.geomspace(1/math.pi,1000,357)
for L in Ls:
 v=exact_sine_var(float(L))
 assert v>=0 and v<=(3+2*math.log(math.pi*L))/math.pi**2+1e-12
L=697/70
v=exact_sine_var(L)
sine=L**-.5+math.sqrt(3+2*math.log(math.pi*L))/(2*math.pi*L)
tight=L**-.5+math.sqrt(v)/(2*L)
native33=Q(5933297,15600000)
assert Q(697,70)*Q(70,41)==17 and Q(697,70)+Q(1,25)<10
assert 1-28*math.pi/10000>.991 and float(native33)>.380 and sine<.369
assert float(native33)-1.5/math.sqrt(164)>.26
assert min(raw_adverse)<.09
out={"finite_exact_support_grid_inputs":cases,"exact_sine_variance_checks":len(Ls),
      "fourier_and_mass_identity_max_error":worst_identity,"normalized_statistic_max_defect":max_defect,
      "min_uncompensated_bunched_score_true_trace_one":min(raw_adverse),
      "sine_short_bound":sine,"sharp_count_only_short_bound":tight,"literal_level_33_lower":float(native33),
      "lower_prefix_le_32":1-28*math.pi/10000,"long_window_gap":float(native33)-1.5/math.sqrt(164)}
print(json.dumps(out,indent=2,sort_keys=True))
