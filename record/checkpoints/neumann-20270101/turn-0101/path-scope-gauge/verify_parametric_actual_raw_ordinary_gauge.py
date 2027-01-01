#!/usr/bin/env python3
"""Independent equality of the two exact FM001 quantization conventions."""
from pathlib import Path
from collections import Counter
import hashlib,json,sys
import numpy as np
P=Path(__file__).resolve().parent;c=Counter();bad=sys.argv[1] if len(sys.argv)>1 else ''
def ck(k,t):
 if not bool(t):raise RuntimeError(k)
 c[k]+=1
ck('frozen_proof',hashlib.sha256((P/'native_true_parametric_spectral_path_and_component_tag_lock.md').read_bytes()).hexdigest()=='10ee6976145d6d83a7146f711c090115dd63a762762816c86e7acd7ae9f15ee9')
tw=2*np.pi;Q=tw*np.arange(64)[:,None]/64;p=tw*np.arange(8)[None,:]/8
r=(1-np.cos(7*Q))*(1+np.cos(Q));rhalf=(1+np.cos(7*Q))*(1-np.cos(Q));phase=-.6*np.cos(p)+.8*np.sin(p)
d=np.cos(7*Q)+r/10+r*np.sin(Q)/100-.1;raw=d+r*phase/100;ord=d+rhalf*phase/100
cf=np.fft.fft2(raw)/(64*8);cg=np.fft.fft2(ord)/(64*8)
for N in [11,17,29,41,81,123]:
 x=np.arange(N);I=np.eye(N);A=np.zeros((N,N),complex);B=A.copy();wrongA=A.copy();wrongB=A.copy()
 for k in range(-9,10):
  for l in range(-1,2):
   F=cf[k%64,l%8];G=cg[k%64,l%8];sg=(-1.)**(k*l)
   T=np.exp(1j*tw*k*((x+pow(2,-1,N)*l)%N)/N)[:,None]*I[(x+l)%N,:]
   W=np.exp(1j*tw*k*(x+l/2)/N)[:,None]*I[(x+l)%N,:]
   ck('actual_raw_ordinary_label_conversion',np.max(abs(sg*T-W))<2e-13)
   ck('ordinary_coefficient_is_alternating_sign_of_raw',abs(F-sg*G)<2e-16)
   A+=F*T;B+=G*W;wrongA+=G*T;wrongB+=F*W
 ck('matrix_level_equality_in_both_correct_conventions',np.linalg.norm(A-(wrongA if bad=='raw' else wrongB if bad=='ordinary' else B))<2e-12)
 ck('reject_double_or_missing_midpoint_sign',min(np.linalg.norm(A-wrongA),np.linalg.norm(A-wrongB))>.01)
 ck('native_construction_remains_Hermitian',max(np.linalg.norm(A-A.conj().T),np.linalg.norm(B-B.conj().T))<2e-12)
print(json.dumps({'checks':sum(c.values()),'sections':dict(sorted(c.items())),'scope':'supplemental exact convention reproduction, not a new spectral model'},sort_keys=True))
