if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from scipy.linalg import schur
from fractions import Fraction
import math,json
rng=np.random.default_rng(202612291)
scalar=norm=effects=overlap=phase=0
worst_ratio=0.; worst_scalar=0.;worst_effect=0.
for N in (3,5,7,9,13,17):
 for j in range(6):
  z=0.5+0.25*j
  # Exact scalar resolvent average checked by periodic quadrature
  t=np.arange(4096)/4096
  c=np.mean(abs(N*(np.exp(2j*np.pi*t)-1)-z)**-2)
  exact=1/(2*N*z+z*z)
  assert abs(c-exact)<1e-12
  worst_scalar=max(worst_scalar,abs(c-exact));scalar+=1
  X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
  U=np.linalg.qr(X)[0]
  H=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));H=(H+H.conj().T)/2
  h,v=np.linalg.eigh(H);h=h/max(abs(h))
  eta=10**(-1-j/2)
  B=(v*np.exp(1j*eta*h))@v.conj().T@U
  eps=np.linalg.svd(B-U,compute_uv=False).sum()
  DA,VA=schur(U,output='complex');DB,VB=schur(B,output='complex')
  aa=np.diag(DA);bb=np.diag(DB)
  vals=[];eff=[]
  for t0 in np.arange(512)/512:
   c0=np.exp(-2j*np.pi*t0)
   ra=1/(N*(c0*aa-1)-z);rb=1/(N*(c0*bb-1)-z)
   R=(VB*rb)@VB.conj().T-(VA*ra)@VA.conj().T
   vals.append(np.linalg.svd(R,compute_uv=False).sum())
   ta=N*np.angle(c0*aa)/(2*np.pi);tb=N*np.angle(c0*bb)/(2*np.pi)
   fa=np.maximum(0,1-abs(ta));fb=np.maximum(0,1-abs(tb))
   E=(VB*fb)@VB.conj().T-(VA*fa)@VA.conj().T
   eff.append(np.linalg.svd(E,compute_uv=False).sum())
  ratio=np.mean(vals)*(2*z+z*z/N)/eps
  assert ratio<=1.002
  worst_ratio=max(worst_ratio,ratio);norm+=1
  er=np.mean(eff)/math.sqrt(eps)
  assert er<20
  worst_effect=max(worst_effect,er);effects+=1
# Exact cyclic window overlap and shift test on integer subgrids.
for N in (41,81,121):
 for r in range(1,9):
  for d in range(-r,r+1):
   if 4*r>=N:continue
   I=set(range(-r,r));O=len({x%N for x in I}&{(x+d)%N for x in I})
   assert O==2*r-abs(d) and O>=r
   overlap+=1
  for x in range(-3,4):
   for t0 in range(-3,4):
    p=2
    assert (t0+p-x)%N==(t0-(x-p))%N
    phase+=1
print(json.dumps(dict(status='PASS finite controls only',scalar_origin_resolvent=scalar,integrated_ordinary_trace_resolvent=norm,local_effect_trace_controls=effects,exact_window_overlap=overlap,exact_origin_shift=phase,max_scalar_quadrature_error=worst_scalar,max_trace_resolvent_bound_ratio=worst_ratio,max_effect_scaled_error=worst_effect),indent=2))
