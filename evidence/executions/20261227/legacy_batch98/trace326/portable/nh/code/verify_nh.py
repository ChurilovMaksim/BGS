if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json,sys,pathlib,math,numpy as np
from flint import arb,acb,ctx
ctx.prec=120
P=pathlib.Path('/tmp/legacy-recheck326')
lip=json.load(open(P/'nh/logs/nh_fp_lip.json')); tab=json.load(open(P/'N15/logs/nh_table_rig_2048.json')); arch=json.load(open(P/'N13/logs/b_arb.json'))
assert len(lip['normTM_up'])==60
z=np.load(P/'N12/logs/adapted_norm_t0.0_k0.45.npz'); s=complex(z['s'])
pi=arb.pi(); I=acb(0,1); lam=3+2*arb(2).sqrt(); cc=1/(lam-1/lam); xx=arb('1.8')
def w4(n):
    J=xx.bessel_j(arb(abs(n)))*(1 if (n>=0 or n%2==0) else -1)
    return I**(n%4)*J*(2*pi*I*(cc*n*n/2+arb(4*n)/8)).exp()
ETA=arb('1.923e-12')
U=lambda v:arb(math.nextafter(float(v),math.inf))
L=sum((2*pi*abs(int(n))*abs(w4(int(n))/acb(s.real,s.imag))*U(v)/(1-ETA) for n,v in lip['normTM_up'].items()),arb(0))
L2=sum(((2*pi*int(n))**2*abs(w4(int(n))/acb(s.real,s.imag))*U(v)/(1-ETA) for n,v in lip['normTM_up'].items()),arb(0))
assert L<arb(arch['Lip_H']) and L2<arb(arch['L2'])
print('fresh certified weighted Lipschitz and second derivative',L.upper(),L2.upper())
rows={}
if (P/'nh/logs/nh_fp_p0.jsonl').exists():
    for l in open(P/'nh/logs/nh_fp_p0.jsonl'):
        r=json.loads(l);k=r['k'];assert 0<=k<2048 and k not in rows;rows[k]=r
if rows:
    margins={k:arb(tab['bound'][k])-U(r['centre_up'])-arb(arch['Lip_H'])/4096 for k,r in rows.items()}
    assert all(v>0 for v in margins.values())
    print('table fresh cells',len(rows),'minimum strict margin',min(margins.values(),key=lambda v:float(v.lower())).lower())
else: print('table not started')
print('full NH table fresh' if len(rows)==2048 else 'partial NH table fresh')
