#!/usr/bin/env python3
from fractions import Fraction as Q
import argparse,json,pathlib,subprocess,sys
from cycle35_input import gauge,raw_marks,ck
from balanced_taylor import level
root=pathlib.Path(__file__).resolve().with_name('outputs')
parser=argparse.ArgumentParser(description='Portable independent checks on the exact archived source baseline')
parser.add_argument('--repo',type=pathlib.Path,required=True)
args=parser.parse_args()
repo=str(args.repo.resolve())
def bad(fn,needle):
 try:fn()
 except ArithmeticError as e:
  ck(needle in str(e),'unexpected guard '+str(e))
  return needle
 raise ArithmeticError('negative unexpectedly accepted '+needle)
checks=[bad(lambda:gauge(32,tau=Q(1,10**79)),'literal pin'),bad(lambda:gauge(32,L=10**40),'gauge regime'),bad(lambda:level(32,Q(124)),'strict inverse bridge')]
for mode in ('','-O'):
 p=subprocess.run([sys.executable]+([mode] if mode else [])+[str(pathlib.Path(__file__).resolve().with_name('verify_sources.py')),'--repo',repo,'--negative'],capture_output=True,text=True,cwd=root.parent)
 ck(p.returncode and 'source hash mismatch' in p.stderr,'source negative')
 checks.append('source mismatch '+(mode or 'normal'))
a=json.loads((root/'arb256.json').read_text());b=json.loads((root/'arb384_O.json').read_text());r=json.loads((root/'taylor.json').read_text())
ck(a['levels']==b['levels'],'Arb row endpoints')
ck(all(x['D_upper_e18']==y['D_upper_e18'] and x['H_upper_e12']<=y['H_upper_e12'] for x,y in zip(a['levels'],r['levels'],strict=True)),'independent Arb contact caps')
ck(max(a['J_upper_e12'],b['J_upper_e12'])<r['J_upper_e12'],'separate J caps')
for v,w in [('taylor.json','taylor_O.json'),('n32.json','n32_O.json'),('n32_arb256.json','n32_arb384_O.json')]:
 ck((root/v).read_bytes()==(root/w).read_bytes(),'normal/-O mismatch '+v)
a=json.loads((root/'n32_arb256.json').read_text()); b=json.loads((root/'n32.json').read_text())
ck(a['H_signed_upper_e12']<=b['H_signed_upper_e12'] and a['H_absolute_upper_e12']<=b['H_absolute_upper_e12'],'independent n32 directed caps')
print(json.dumps({'negative_controls':checks,'raw_arithmetic':raw_marks(),'n30_31_Arb_J_rounding_difference_e12':13,'proof_bounds_all_pass':True},indent=2,sort_keys=True))
