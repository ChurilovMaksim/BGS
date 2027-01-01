"""High-precision classical slope-sign checks at the literal time, exact analytic-rate constants.
The actual growing-rank proof is analytic; this is not a finite-N Gram bulk surrogate.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
import math,hashlib
from fractions import Fraction as Q
import mpmath as mp
D=Path(__file__).resolve().parents[2]
proofs={
'native_all_fixed_clock_diagonal_overlap_exact_alias_frontier.md':'06039d8cfed33e2428088937bfcb02793bbf2dbae549138a41f8229d61ae959f',
'native_growing_stationary_overlap_via_bunched_slope_separation.md':'efd9a133551de0d9ba80aca9f26cf13728472937596557cbed7ecf7ea314cfb3',
'native_quantitative_loglog_stationary_intensity_rank.md':'3923580f9015d06cd8bccea5ee6da21c0b04e0774f5ecff0317267a19ea8cae8',
'native_quantitative_sqrtlog_stationary_intensity_rank.md':'9f7b2a669f0f2c4e5a8305df3977167f4bc2367e7030355564b5a5565ff925b7'}
assert all(hashlib.sha256((D/('evidence/research/dirac_20270101_native_frontier_2760_2770/raw/' if f=='native_quantitative_loglog_stationary_intensity_rank.md' else 'mathematics/fixed-map/')/f).read_bytes()).hexdigest()==sha for f,sha in proofs.items())
mp.mp.dps=145
t=mp.mpf('1e-80')/(2*mp.pi)
L=mp.matrix([[3,-4],[-2,3]])
Li=L**-1
w=1/mp.sqrt(2);lam=3+2*mp.sqrt(2)
r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:-Q(1,2),-7:-Q(1,2),8:-Q(1,4),-8:-Q(1,4),6:-Q(1,4),-6:-Q(1,4)}
F={}
def add(k,l,v):F[(k,l)]=F.get((k,l),mp.mpc(0))+v
def qmp(v):return mp.mpf(v.numerator)/v.denominator
for k in (7,-7):add(k,0,mp.mpf('.5'))
add(0,0,-mp.mpf('.1'))
for k,v0 in r.items():
 v=qmp(v0)
 add(k,0,v/10);add(k+1,0,-mp.j*v/200);add(k-1,0,mp.j*v/200)
 for l in (-1,1):
  add(k,l,v*(-1)**abs(k)*(-3-4*mp.j*l)/1000)
F={kl:c for kl,c in F.items() if c}
def mod(z):return mp.matrix([v-mp.floor(v) for v in z])
def grad_hess(z):
 aq=ap=aqq=aqp=app=mp.mpf(0)
 for (k,l),a in F.items():
    c=a*mp.exp(2j*mp.pi*(k*z[0]+l*z[1]))
    x=2j*mp.pi*k;y=2j*mp.pi*l
    aq+=(x*c).real;ap+=(y*c).real
    aqq+=(x*x*c).real;aqp+=(x*y*c).real;app+=(y*y*c).real
 return mp.matrix([-ap,aq]),mp.matrix([[-aqp,-app],[aqq,aqp]]),mp.matrix([[aqq,aqp],[aqp,app]])
def flow(z,time):
    z0=mod(z);I=mp.eye(2)
    def rhs(x,J):
      X,DX,_=grad_hess(x);return X,DX*J
    k1,a1=rhs(z0,I);k2,a2=rhs(z0+time*k1/2,I+time*a1/2)
    k3,a3=rhs(z0+time*k2/2,I+time*a2/2);k4,a4=rhs(z0+time*k3,I+time*a3)
    return z0+time*(k1+2*k2+2*k3+k4)/6,I+time*(a1+2*a2+2*a3+a4)/6
def forward(z):
    x,J=flow(L*z,t);return mod(x),J*L
def backward(z):
    x,J=flow(z,-t);return mod(Li*x),Li*J
def graph(z,m,unstable):
    pts=[mod(z)]
    for j in range(m):pts.append((backward if unstable else forward)(pts[-1])[0])
    slope=-w if unstable else w
    for j in range(m,0,-1):
      H=(forward if unstable else backward)(pts[j])[1]
      slope=(H[1,0]+H[1,1]*slope)/(H[0,0]+H[0,1]*slope)
    return slope
def hfirst(z,m,unstable):
    direction=mp.matrix([1,-w if unstable else w]);x=mod(z);ans=mp.mpf(0)
    if not unstable:x=mod(L*x)
    for j in range(m):
      _,_,H=grad_hess(x)
      ans+=(1 if unstable else -1)*lam**(-2*(j if unstable else j+1))*(direction.T*H*direction)[0]
      x=mod((Li if unstable else L)*x)
    return ans
errors=[];dererrs=[]
for z in (mp.matrix([mp.mpf('.193'),mp.mpf('.371')]),mp.matrix([mp.mpf('.723'),mp.mpf('.019')])):
 for u in (True,False):
    m=24;w0=-w if u else w
    h=hfirst(z,m,u);s=graph(z,m,u)
    errors.append(abs((s-w0)/t-h))
    d=mp.mpf('1e-24');z2=z+mp.matrix([0,d])
    h2=hfirst(z2,m,u);s2=graph(z2,m,u)
    dererrs.append(abs((s2-s)/(t*d)-(h2-h)/d))
assert max(errors)<mp.mpf('1e-40') and max(dererrs)<mp.mpf('1e-35')
# Real constants for same/unequal clock alias comparisons.
assert 8*Q(1,16)<=Q(1,2)
assert (Q(1,16)*8)<1
assert 4**200>28*10**80
assert Q(10**15*201,10**80)<Q(1,100)
assert Q(10**13*10**20*1000,10**80)<Q(1,100)
assert Q(1000*10**13,10**20)<Q(1,100)
assert Q(1,800)*36*64*4>11
# Finite growth exponents for uniform amplitude/branch count bounds:
for C in (1,5,20,100):
  for ln in (10**6,10**12,10**20):
    m=max(1,int(math.sqrt(ln/math.log(ln))/(20*C)))
    assert C*m*m*math.log(2*m)<ln/20
print(proofs)
print(f"PASS high precision {len(errors)} slope signs and p derivative quotient: max residuals {mp.nstr(max(errors),6)}, {mp.nstr(max(dererrs),6)}; deterministic rank/alias margin controls; no native form factor evaluation.")
