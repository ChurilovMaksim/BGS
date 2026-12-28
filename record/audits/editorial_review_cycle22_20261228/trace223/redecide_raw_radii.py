#!/usr/bin/env python3
"""Independent exact mantissa-grid norm of all six actual Line J input radius arrays."""
import sys,hashlib,json,argparse
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--manifest',required=True,type=Path);p.add_argument('--primary',required=True,type=Path);p.add_argument('--raw',required=True,type=Path);p.add_argument('--bundle',required=True,type=Path);a=p.parse_args()
def ck(x,s):
    if not x:raise ArithmeticError(s)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as s:
        while b:=s.read(1<<22):h.update(b)
    return h.hexdigest()
ck(sys.byteorder=='little','native little endian')
def mantissa_ceil(bit):
    e=(bit>>52)&2047
    if e==2047:raise ArithmeticError('nonfinite radius')
    x=bit&((1<<52)-1)
    if e:x|=1<<52;shift=955-e
    else:shift=954
    if not x:return 0
    ck(bit>>63==0,'nonnegative radius')
    if shift<=0:return x<<(-shift)
    if shift>=53:return 1
    return (x+(1<<shift)-1)>>shift
# 2^-120 upper norm grid, independent exact large integer squares.
def exact_norm_upper(arr):
    S=0;n=0
    for row in arr:
        for bits in memoryview(np.ascontiguousarray(row)).cast('B').cast('Q'):
            x=mantissa_ceil(bits);S+=x*x;n+=1
    ub=F(isqrt(S)+1,2**120)
    return S,n,ub
def decup(x,n=45):
    t=(x.numerator*10**n+x.denominator-1)//x.denominator
    return str(t//10**n)+'.'+str(t%10**n).zfill(n)
ck(sha(a.manifest)=='7ce674f5cadca05fd8e6a774dfb2c9a9294559736fb4127a103ef94f8fb591bc','manifest SHA')
out=[]
for case,m in sorted(json.load(open(a.manifest))['certificates'].items()):
    if m['kind']!='disc':continue
    pre=a.primary if case=='V_2_s4_b1_disc' else a.raw/m['family'];b=m['sector']
    p=Path(str(pre)+f'_b{b}_rad.npy');h=sha(p);ck(h==m['fresh_rad_sha256'],'actual radius SHA')
    A=np.load(p,mmap_mode='r',allow_pickle=False);ck(A.shape==(1980,1980) and A.dtype==np.float64,'raw radius shape')
    S,n,v=exact_norm_upper(A);ck(n==1980**2,'complete raw radius norm')
    for mode in ('normal','optimized'):
        for radius in ('1e-7','1e-8'):
            receipt=a.bundle/f'{mode}-{case}-{radius}.json';ck(receipt.with_suffix('.exit').read_text().strip()=='0','actual process exit');r=json.load(open(receipt));ck(v<=F.from_float(r['scalar_bounds']['epsA_upper']),'exact input radius below directed certificate')
    out.append({'case':case,'raw_sha256':h,'shape':list(A.shape),'exact_quantized_norm_square':S,'radius_norm_upper':decup(v),'components':n})
print(json.dumps({'rows':out,'total_components':sum(x['components'] for x in out),'scope':'Exact integer upper norm on actual directed radius arrays, not reconstruction of individual analytic matrix entry enclosures.'},indent=2))
