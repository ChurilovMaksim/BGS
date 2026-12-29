if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from fractions import Fraction
import math,json
rng=np.random.default_rng(20261229)
basis=channel=gradient=gaussian=heat=0
worst_channel=0.;worst_moment=0.
for N in (3,5,7,9,13,17,21):
 x=np.arange(N); reps=np.arange(-(N//2),N//2+1); labels=[(a,b) for a in reps for b in reps]
 g=sum(np.exp(-math.pi*(x+k*N)**2/N) for k in range(-4,5)); g/=np.linalg.norm(g)
 eye=np.eye(N)
 def W(a,b):
  return np.exp(1j*math.pi*a*b/N)*np.exp(2j*np.pi*b*x/N)[:,None]*np.roll(eye,-a,axis=0)
 mats=np.array([W(a,b) for a,b in labels])
 G=np.column_stack([w@g for w in mats])
 avec=np.array([np.vdot(g,w@g) for w in mats]); p=abs(avec)**2/N
 assert abs(p.sum()-1)<1e-12
 assert np.linalg.norm(G@G.conj().T/N-eye)<1e-11
 moments=sum(pp*(abs(a)+abs(b)) for pp,(a,b) in zip(p,labels))
 worst_moment=max(worst_moment,moments/math.sqrt(N));assert moments<4*math.sqrt(N)
 gaussian+=1
 def aw(v):return (G*v[None,:])@G.conj().T/N
 def bez(Q):return aw(np.diag(G.conj().T@Q@G))
 def mix(Q):return sum(pp*w@Q@w.conj().T for pp,w in zip(p,mats))
 for j in rng.choice(len(labels),min(17,len(labels)),replace=False):
  w=mats[j]
  assert np.linalg.norm(bez(w)-abs(avec[j])**2*w,2)<1e-11
  basis+=1
 for _ in range(5):
  Q=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
  err=np.linalg.norm(bez(Q)-mix(Q),2);assert err<1e-11
  worst_channel=max(worst_channel,err);channel+=1
  eps=max(np.linalg.norm(Q@W(*u)-W(*u)@Q,2) for u in [(1,0),(0,1)])
  assert np.linalg.norm(bez(Q)-Q,2)<=eps*moments+1e-11
  vals=np.diag(G.conj().T@Q@G).reshape((N,N))
  assert max(np.max(abs(np.roll(vals,1,axis=i)-vals)) for i in [0,1])<=eps+1e-11
  gradient+=1
 # Exact AW on individual low-mode inverse heat multiplier and sign.
 for j,(a,b) in enumerate(labels):
  if max(abs(a),abs(b))<=min(2,N//4):
   w=mats[j];ak=avec[j]
   if abs(ak)>1e-12:
    char=np.diag(G.conj().T@w@G)/ak
    assert np.linalg.norm(aw(char)-np.conjugate(ak)*w,2)<1e-11
    # actual deck controlled, compare exact Gaussian inverse (weak bound small N)
    approx=aw(np.exp(math.pi*(a*a+b*b)/(2*N))*char)
    assert np.linalg.norm(approx-w,2)<0.3
    heat+=1
# Exact adaptive exponent arithmetic R=N^(1/4 + ell/2),
# ell in [0,1/2), Lipschitz N^ell.
powers=0
for den in range(2,101):
 for num in range((den-1)//2+1):
  ell=Fraction(num,den);r=Fraction(1,4)+ell/2
  assert ell-r<0 and r-Fraction(1,2)<0
  assert ell+r-1<0 and 3*r+ell-2<0
  powers+=1
print(json.dumps(dict(status='PASS finite controls only',weyl_basis_channel_checks=basis,full_berezin_channel=channel,physical_gradient_bound=gradient,gaussian_moment=gaussian,low_gaussian_multiplier=heat,exact_adaptive_exponent_checks=powers,max_berezin_mixture_error=worst_channel,max_gaussian_first_moment_over_sqrtN=worst_moment),indent=2))
