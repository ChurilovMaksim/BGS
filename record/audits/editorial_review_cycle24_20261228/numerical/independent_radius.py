#!/usr/bin/env python3
"""Exact integer norm-square enclosure from authenticated actual V0/E0 radius arrays."""
import numpy as np,hashlib,math,json,argparse
from pathlib import Path
from fractions import Fraction as Q
p=argparse.ArgumentParser();p.add_argument('--raw-dir',required=True,type=Path);p.add_argument('--negative',action='store_true');a=p.parse_args()
def ck(ok,msg):
 if not ok:raise ArithmeticError(msg)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while x:=f.read(1<<22):h.update(x)
 return h.hexdigest()
def ceil_exact(bits,scale=100):
 e=(bits>>52)&2047;m=bits&((1<<52)-1)
 ck(bits>>63==0 and e!=2047,'invalid positive binary64')
 if e:m|=1<<52
 sh=(e if e else 1)-1075+scale
 return m<<sh if sh>=0 else (m+(1<<(-sh))-1)>>(-sh)
rng=np.random.default_rng(0);testvals=np.concatenate((np.array([0.,np.nextafter(0.,1.),1e-300,1e-25,1e-13,2**-100]),np.ldexp(rng.random(8192),rng.integers(-1000,-40,8192))))
for v,b in zip(testvals,testvals.view(np.uint64)):
 z=Q.from_float(float(v))*2**100
 ck(ceil_exact(int(b))==-(-z.numerator//z.denominator),'exact integer upward decoder')
def sqrtbound(z,den=10**35):
 n=math.isqrt(z.numerator*den**2//z.denominator);return Q(n+1,den)
expected={'V':('30185a212a4e4dadd4a4357505a3a78204ff4bd92dcb7ec43d6eff0bf3b958da',6762,Q('5.337517207281939e-15')),'E':(None,3920,Q('2.154723e-15'))}
# E raw recorded checksum supplied explicitly from archived receipt by external guard.
Esha='8ceec97481082a2aad922405fee5b6a667a8f6bfac4d0c49d587f4aa6b7cc2a9'
expected['E']=(Esha,*expected['E'][1:])
midsha={'V':'ee7f094edbb63d6d64c397361a1d12cacb15fcb9731b3b0f9a48bc2449f332c0','E':'382a79929e9dfe64cf81216a043b40ff4c8eefe75cc7d983ea6ac93b523a2447'}
buildsha={'V':'1e99217d0ce293c6fc214313066066c026efc4217a7c83bcaa0046c08696b9d7','E':'58e423b22125b6fd3dd51553edf71def3a8dfc09d5ed234830863402fa8c14b2'}
out={}
for k,(expected_sha,D,cap) in expected.items():
 path=a.raw_dir/f'prod{k}_b0_rad.npy';ck(sha(path)==expected_sha,'raw radius hash')
 ck(sha(a.raw_dir/f'prod{k}_b0_mid.npy')==midsha[k],'raw midpoint hash')
 ck(sha(a.raw_dir/f'prod{k}.json')==buildsha[k],'raw build metadata hash')
 x=np.load(path,mmap_mode='r',allow_pickle=False);ck(x.dtype==np.float64 and x.shape==(D,D),'raw shape')
 S=0
 # Scale exactly in binary64 by power of two, no rounding: every positive
 # finite number scales up, no overflow and max strictly below 2^53.
 # np.ceil returns exact integer in binary64. Each integer squared in Python.
 for i in range(0,D,64):
  r=x[i:i+64];ck(np.isfinite(r).all() and (r>=0).all(),'finite nonnegative radii')
  s=np.ldexp(r,100);ck(np.isfinite(s).all() and (s<2**53).all(),'exact scaling range')
  q=np.ceil(s).astype(np.uint64)
  ck(np.all(q.astype(np.float64)>=s),'upward integer ceilings')
  S+=sum(int(v)**2 for v in q.ravel())
 upper=sqrtbound(Q(S,2**200))
 if a.negative and k=='V':cap=Q('5e-15')
 ck(upper<cap,'strict actual radius Frobenius cap')
 out[k]={'D':D,'count':D*D,'scale':100,'norm_square_integer':S,'norm_upper_num':upper.numerator,'norm_upper_den':upper.denominator,'norm_upper':float(upper),'raw_sha256':expected_sha,'mid_sha256':midsha[k],'build_sha256':buildsha[k]}
print(json.dumps(out,sort_keys=True,indent=2))
