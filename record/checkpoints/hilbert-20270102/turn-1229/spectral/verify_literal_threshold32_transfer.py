"""Directed rational full-band guards, independent of any literal matrix diagonalization at N=41^32."""
from fractions import Fraction as F
import math,json
import numpy as np
from pathlib import Path
PIU=F(22,7);PIL=F(157,50);D=F(41,5);h=3/D;b=F(3,20)
def root_up(x,k=12):
 p=10**k;q=math.isqrt(x.numerator*p*p//x.denominator)
 ans=F(q+1,p);assert ans**2>x;return ans
def w(t):return max(0,4-16*abs(t-F(3,2)))**2
def exp_up(t,K=20):
 a=F(1);v=a
 for j in range(1,K+1):a*=t/j;v+=a
 return v+a*t/(K+1)/(1-t/(K+2))
inp=Path(__file__).resolve().parent.parent/'base/record/audits/editorial_review_cycle35_20261228/native_finite/outputs/arb256.json'
if not inp.is_file():
 # Standalone exact immutable input integers are also verified against the maintained root otherwise.
 E0=F(14886454160025198446,10**24); gamma0=F(581502883688904583704,10**24)
else:
 d=json.loads(inp.read_text())['levels'][-1];assert d['n']==32
 E0=F(d['E_upper_e24'],10**24);gamma0=F(d['gamma_upper_e24'],10**24)
E=F(1489,10**8);gamma=F(582,10**6); U=F(3053,10**8);G=F(761,10**6)
assert E0<E and gamma0<gamma and D*E/4<U and D*gamma/(2*PIL)<G
N=41**32;T=5*N//41;Ys=180*F(N,10**80)**2*T/10**12
assert Ys<F(1,10**12)
tr=14*(E+Ys)+98*gamma**2
assert tr<F(25,10**5)
w0=[];w2=[]
for x in [F(0),F(1,4),F(3,10),F(7,20),F(1)]:
 t=[(j+x)/D for j in range(9,17)]
 w0.append(sum(map(w,t)));w2.append(sum((2*PIU*s)**2*w(s) for s in t))
S0=max(w0);S2=max(w2);assert S0<F(245,10) and S2<2180
X=(G+root_up(G*G+4*b*U))/2
assert X<F(256,100000)
B=D*X**2/(6*b*b);assert B<F(399,10**6)
Good=h*root_up(S2)*exp_up(PIU*b/2)*root_up(D/8)*X
Bad=2*h*root_up(S0)*root_up(B)
assert Good<F(57,1000) and Bad<F(73,1000)
S=F(35648,1681);R=F(1681,1000)
oldoff=F(21864332,10**6)-S*(1-F(25,10**5))**2;assert oldoff<F(670,1000)
cons=root_up(S)*(F(25,10**5)+h*(F(7,2)*PIU*D*(U+G)/8+2*B));assert cons<F(18,1000)
end=(root_up(R)+F(18,1000))**2+(root_up(F(670,1000))+F(130,1000))**2
assert end<F(2632,1000)
# Genuine carrier-centered DFT control, mixed signed legs and long/bad counts, arbitrary small sizes.
rng=np.random.default_rng(5502);samples=0
for L in (5,10,25,55,100):
 n=round(float(D)*L);m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);weight=np.sqrt(np.maximum(0,4-16*abs(m/n-1.5))**2)
 row=float(n)/L*np.arange(L)
 for _ in range(90):
  uu=rng.laplace(scale=.07,size=(8,L));vv=rng.normal(scale=.04,size=(8,L));d=uu+vv
  sel=np.take_along_axis(d,np.argsort(abs(d),axis=0)[:3],axis=0)
  mask=np.max(abs(sel),axis=0)<=float(b); near=sel.copy();near[:,~mask]=0.
  cap=np.minimum(abs(d),float(b));xx=np.mean(cap**2)**.5
  ub=(np.mean(vv**2)**.5+(np.mean(vv**2)+4*float(b)*np.mean(abs(uu)))**.5)/2
  assert xx<=ub+1e-14 and np.mean(near**2)<=xx**2+1e-12
  Eweighted=sum((np.exp(2j*np.pi*np.outer(m,row+dx)/n)-np.exp(2j*np.pi*np.outer(m,row)/n)).sum(axis=1) for dx in near)*weight/n
  norm=np.linalg.norm(Eweighted)
  bound=3*L/n*float(S2)**.5*math.exp(math.pi*float(b)/2)*np.mean(near**2)**.5
  assert norm<=bound+1e-12;samples+=1
print(json.dumps(dict(N='41^32',raw_dynamical_E_guard=str(E0),raw_static_gamma_guard=str(gamma0),
 exact_clocks_complex_guard=float(tr),alias_extrema_on_all_convex_pieces=[float(S0),float(S2)],
 bad_tooth_fraction=float(B),full_good_fourier_error=float(Good),full_missing_fourier_error=float(Bad),
 four_clock_only_error=float(cons),directed_conservative_final_upper=float(end),
 genuine_weighted_DFT_and_capped_signed_transport_controls=samples),indent=2))
