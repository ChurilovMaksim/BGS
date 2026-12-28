#!/usr/bin/env python3
"""Independent rational scalar replay from deposited V0 receipt.

The optional raw prefix binds the actual regenerated arrays when available; the
small receipt by itself authenticates recorded hashes, not recomputes raw products.
"""
if not __debug__: raise RuntimeError('optimized interpreter forbidden')
import argparse,json,hashlib,sys
from pathlib import Path
from fractions import Fraction as Q
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P/'portable208-domv2'))
from redecide_dom import decision,sha
from pilot208 import SOURCES
import numpy as np
def read(n): return json.loads((P/n).read_text())
def main():
 p=argparse.ArgumentParser();p.add_argument('--raw-prefix',type=Path);a=p.parse_args()
 d=read('V0_fresh.json');m=read('pilot_manifest.json');pre=read('pre_certificate_input_hashes.json');info=read('prodV.json')
 assert d['version']=='dom-anchor-candidate-v2' and d['certified'] and d['D']==6762 and d['sector']==0 and Q(d['R'])==Q('1.5') and Q(d['r1'])==Q('.05')
 assert d['plan']==list(range(1,13))+[16,32] and d['p']==32 and len(d['logs'])==14
 assert sha(P/'V0_fresh.json')==m['result_sha256'] and sha(P/'pre_certificate_input_hashes.json')==m['pre_certificate_input_hashes_sha256']
 assert pre==m['actual_inputs_sha256'] and set(pre)=={'.json','_b0_mid.npy','_b0_rad.npy'}
 assert pre['.json']==sha(P/'prodV.json')==d['build_hash']
 assert pre['_b0_mid.npy']==d['source_hash'] and pre['_b0_rad.npy']==d['radius_hash']
 expect=json.loads((P/'portable208-domv2'/'V0-existing-sha.json').read_text())
 assert pre=={'.json':expect['build_json_sha256'],'_b0_mid.npy':expect['mid_sha256'],'_b0_rad.npy':expect['rad_sha256']}
 assert tuple(info[k] for k in ('typ','s','eta','K0','rho','beta','K','K2','Nmax','Rmax','D','prec','gamma','lami'))==('V',-1,'2',2,'0.85','3.5',30,24,150,40,6762,128,38,32)
 assert '0' in info['sectors'] and 'secs' in info
 assert m['builder_source_sha256']=={n:v[1] for n,v in SOURCES.items()}
 for n,h in m['builder_source_sha256'].items():assert sha(P/'source'/n)==h
 assert set(m['proof_code_sha256'])==set(d['proof_code_sha256'])=={'rest_anchors.py','rest_dyadic.py','dom_anchored.py'}
 for n,h in m['proof_code_sha256'].items(): assert sha(P/'portable208-domv2'/n)==h==d['proof_code_sha256'][n]
 assert set(m['execution_log_sha256'])=={'certificate.log'}
 assert sha(P/'certificate.log')==m['execution_log_sha256']['certificate.log']
 assert sha(P/'portable208-domv2'/'pilot208.py')==m['pilot_code_sha256'] and sha(P/'source'/'load_builder.py')==m['loader_sha256']
 assert not m['resource_guard']['stream_builder']
 assert [json.loads(x) for x in (P/'certificate.log').read_text().splitlines() if x.startswith('{')]==[d['deflation'],*d['logs']]
 refl=P/'V0_fresh.reflector.npy';assert sha(refl)==d['deflation']['reflector_sha256'];v=np.load(refl)
 bounds,lo,hi=decision(d,info,v)
 assert max(bounds)<1 and lo>=Q('1.846834') and hi<=Q('1.946835')
 if a.raw_prefix:
  for s,h in pre.items():assert sha(Path(str(a.raw_prefix)+s))==h
 print('PASS exact Fraction outer/disc',*[float(x) for x in bounds], 'dominant modulus',float(lo),float(hi),'14 anchors at p32')
 print('Actual raw arrays hash-checked' if a.raw_prefix else 'Raw array hashes bind deposited receipt; no raw-array rehash or matrix re-execution in small replay')
if __name__=='__main__':main()
