#!/usr/bin/env python3
"""Independent exact scalar redecision of verified local inverse disc receipts."""
import argparse,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--manifest',required=True,type=Path);p.add_argument('--primary',required=True,type=Path);p.add_argument('--raw',required=True,type=Path);p.add_argument('--bundle',required=True,type=Path);a=p.parse_args()
def ck(x,m):
    if not x:raise ArithmeticError(m)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck(sha(a.manifest)=='7ce674f5cadca05fd8e6a774dfb2c9a9294559736fb4127a103ef94f8fb591bc','exact manifest')
mf=json.load(open(a.manifest))['certificates']
f=lambda x:Q.from_float(float(x))
S=10**70
def sqrtlo(x):
    ck(x>=0,'sqrt domain')
    return Q(isqrt(x.numerator*S*S//x.denominator),S)
def sqrthi(x):return sqrtlo(x)+Q(1,S)
def norm2(z):return f(z[0])**2+f(z[1])**2
def upstr(x,n=20):
    t=(x.numerator*10**n+x.denominator-1)//x.denominator
    return str(t//10**n)+'.'+str(t%10**n).zfill(n)
def lostr(x,n=20):
    t=x.numerator*10**n//x.denominator
    return str(t//10**n)+'.'+str(t%10**n).zfill(n)
rows=[]
for mode in ('normal','optimized'):
 for case in sorted(x for x,y in mf.items() if y['kind']=='disc'):
  for rs in ('1e-7','1e-8'):
    rows.append((mode,a.bundle/f'{mode}-{case}-{rs}.json'))
 rows.append((mode,a.bundle/f'{mode}-primary-negative.json'))
 ck((a.bundle/f'{mode}-primary-too-small.exit').read_text().strip()!='0' and not (a.bundle/f'{mode}-primary-too-small.json').exists(),'ordinary negative must fail without positive receipt')
results=[]
for mode,p in rows:
    ck(p.with_suffix('.exit').read_text().strip()=='0','actual process exit')
    r=json.load(open(p));c=mf[r['case']]
    ck(r['input_hashes']==[c['fresh_build_json_sha256'],c['fresh_mid_sha256'],c['fresh_rad_sha256']],'manifest bindings')
    prefix=(a.primary if r['case']=='V_2_s4_b1_disc' else a.raw/c['family'])
    build=Path(str(prefix)+'.json');ck(sha(build)==r['input_hashes'][0],'exact builder JSON')
    info=json.load(open(build));cert=r['scalar_bounds'];R=Q(r['radius'])
    wpath=p.parent/r['reflector_file'];ck(sha(wpath)==r['reflector_sha256'],'exact reflector')
    W=np.load(wpath,allow_pickle=False);ck(W.shape==(1980,) and W.dtype==np.complex128,'reflector shape')
    sw=sum(f(v.real)**2+f(v.imag)**2 for v in W);tau=f(r['reflector_tau'])
    ck(f(r['reflector_norm2_lower'])<=sw<=f(r['reflector_norm2_upper']),'reflector squared norm enclosure')
    q=1-tau*sw;ck(abs(q)>Q(1,2),'exact reflector inverse')
    H=max(Q(1),abs(q));Hi=max(Q(1),1/abs(q));k=H*Hi
    ck(k<=f(cert['kappa_upper']),'exact kappa bound')
    center=r['center'];lam=r['scalar_lambda'];sep=sqrthi(sum((f(x)-f(y))**2 for x,y in zip(center,lam)))
    ck(sep<=f(cert['sep_upper']) and sep<R,'exact scalar root inside disc')
    rho=f(cert['inverse_residual_upper']);ck(0<=rho<1,'center residue')
    yc=f(cert['normX_upper'])/(1-rho);bc=f(cert['bX_upper'])/(1-rho)
    ck(R*yc<1,'whole-disc complement invertibility')
    Y=yc/(1-R*yc);B=bc/(1-R*yc);L=1/(R-sep)
    Rc=L*(1+B)+Y
    cz=sqrtlo(norm2(center));zmin=(cz-R)*(1-Q('1e-13'));ck(zmin>0 and f(cert['zmin_lower'])<=zmin,'exact source zmin')
    pad=1+Q(1,2**40);xn=f(info['Xnorm'])*pad
    pert=pad*sum(f(info[x]) for x in ('delta1','delta2','Delta'))+f(cert['epsA_upper'])
    pt=pert+k*(f(cert['eps_sim_upper'])+f(cert['b21_upper']))
    RR=(k*Rc+1/zmin)*(1+xn/zmin)+1/zmin
    F=pt*RR
    # Exact conservative redecision; small extra source midpoint rounding may shift last digits only.
    expect=r['certified'];ck((F<1) if expect else (F>1),'independent strict homotopy sign')
    ck(r['strict_count_in_disc']==(1 if expect else None),'scope count')
    mlo=cz-R;mhi=sqrthi(norm2(center))+R
    ck(f(r['abs_lower'])<=mlo and mhi<=f(r['abs_upper']),'outward recorded modulus')
    results.append({'mode':mode,'case':r['case'],'class':r['class'],'radius':r['radius'],'certified':expect,'F_upper_exact':upstr(F,25),'modulus_interval':[lostr(mlo,25),upstr(mhi,25)],'exact_kappa_upper':upstr(k,25),'receipt_sha256':sha(p),'reflector_sha256':sha(wpath)})
print(json.dumps({'results':results,'scope':'Independent Fraction redecision of all 24 positive and two negative scalar contour inequalities and exact reflector norms. Matrix GEMM witnesses from direct independent rankone replay; no BLAS accuracy beyond declared classical IEEE model.'},indent=2))
