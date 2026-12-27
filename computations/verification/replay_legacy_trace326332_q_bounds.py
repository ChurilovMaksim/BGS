if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
p=root/'evidence/executions/20261101/lineNgas/N21/logs'
log=json.loads(next((p/'convC_replay_p0.out').open()))
def su(x):
    D=10**30
    return F(isqrt(x.numerator*D*D//x.denominator)+1,D)
def sl(x):
    D=10**30
    return F(isqrt(x.numerator*D*D//x.denominator),D)
def f(x):return F(str(x))
# modest outward rounded inputs from certified archive and logs
Er=f('1.6681e-11');El=f('6.7459e-11');nPhi=f('1.000001');nPsi=f('6.523738')
den=f('.99999999989');epsP=f('9.4e-14');cond=f('21.10309')
normPiA=(nPhi+Er)*(nPsi+El)/den
cdev=epsP+nPsi*Er
dQ=(Er*(nPsi+El)+nPhi*El+nPhi*nPsi*cdev)/den
kap=f('.45')*(1+f('1e-6'))+(1+f('1e-6'))*cond*dQ
assert dQ<f('8.9e-10') and kap<f('.45000047')
S=json.load(open(root/'computations/verification/lineN12/logs/adapted_norm_t0.0_k0.45.json'))['s']
sl0=sl(sum(F(a)**2 for a in S));su0=su(sum(F(a)**2 for a in S))
mulo=sl0-f('2.000001e-6')
X=f('6.159195');P=f('1.901001e-9');np=f('21.968116')
ra=normPiA/(sl0-f("2.000001e-6")-1)+1+normPiA+cond*su0*kap/(1-su0*kap)
st=su(ra**2+(X*ra+1)**2);rem=st*st*P/(1-st*P)
ss=su0/mulo;xs=f('3.215496')
m1=ss*(cond*kap+xs*(1+normPiA))+rem/mulo
m2=ss**2*cond*(kap**2+xs*kap)+rem/mulo**2
k0=np+max(m1,m2)
assert kap*ss<1 and 1/mulo<1
for name,v in [('nPiA',normPiA),('dQ',dQ),('kap',kap),('RA',ra),('ST',st),('Rem',rem),('m1',m1),('m2',m2),('K0',k0)]:
    print(name,float(v))
assert rem<f('1.591e-3') and k0<f('56.78')
rho=f('.5225');assert ss*kap<rho and 1/mulo<rho
Mr=max(1+np,m1/rho,m2/rho**2)
print('M_rho upper',float(Mr))
