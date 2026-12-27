if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from pathlib import Path
import json,math,hashlib
P=(Path(__file__).resolve().parents[2]/'computations/verification/lineH')
pad=1+F(1,10**12)
def upper(x):return F(str(x))*pad
def ball(x):
 v=x.strip('[]').split('+/-'); c=F(v[0].strip());r=F(v[1].strip()) if len(v)==2 else F(0)
 return c,r
def ub(x):c,r=ball(x);return (c+r)*pad
def lb(x):c,r=ball(x);return (c-r)/pad
for lbl in ['V0','V2','V4','V6','E0','E2','E4','E6']:
 pre='prodV' if lbl=='V0' else 'prodVr' if lbl[0]=='V' else 'prodE'
 meta=P/'data'/f'{pre}.json'
 b=json.load(open(meta)); d=json.load(open(P/'logs'/f'v4_{lbl}_{"dom" if lbl=="V0" else "rest"}.json'))
 assert d['provenance']['build_json_sha256']==hashlib.sha256(meta.read_bytes()).hexdigest()
 assert d['D']==b['D']
 N=list(map(ub,d['N_str']));p=d['p'];X=upper(b['Xnorm'])
 assert len(N)==p+1
 perturb=sum(upper(b[x]) for x in ('delta1','delta2','Delta'))+upper(d['epsA'])
 def neu(z,L):
  q=N[p]/z**p;assert q<1
  return sum(L[j]/z**(j+1) for j in range(p))/(1-q)
 kap=ub(d['kappa_str'])
 def full(rc,z):return (kap*rc+1/z)*(1+X/z)+1/z
 if lbl=='V0':
  rows=list(map(ub,d['rows_str']));assert len(rows)==p+1
  perturb+=kap*(ub(d['epsH_str'])+ub(d['b21_str']))
  # eigenvalue center exact stored binary64 point, use 60 digit sqrt rational enclosure
  z2=F(d['b11_re'])**2+F(d['b11_im'])**2
  sc=10**60;n=math.isqrt(z2.numerator*sc*sc//z2.denominator)
  ablo=F(n,sc);abhi=ablo+F(1,sc)
  r=F('.05');R=F('1.5');z=ablo-r
  assert z>R and z>=F('1.846834') and abhi+r<F('1.946835')
  rc=(1+neu(z,rows))/r+neu(z,N)
  rc2=(1+neu(R,rows))/(ablo-R)+neu(R,N)
  vals=[perturb*full(rc,z),perturb*full(rc2,R)]
 else:
  R=F('1.45') if lbl[0]=='V' else F(1)
  vals=[perturb*full(neu(R,N),R)]
 assert all(v<1 for v in vals)
 assert upper(b['trace_norm'])<(F('10672.622') if lbl[0]=='V' else F('1106.332'))
 print(lbl,[float(v) for v in vals], 'build sha OK',flush=True)
