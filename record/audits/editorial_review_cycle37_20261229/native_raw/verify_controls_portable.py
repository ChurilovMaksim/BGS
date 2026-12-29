#!/usr/bin/env python3
from fractions import Fraction as Q
import argparse,hashlib,json,pathlib,subprocess,sys
from cycle35_input import gauge,raw_marks,ck
from raw_taylor import small_sums_controls,level,kernel_budget
R=pathlib.Path(__file__).parent
O=R/'outputs'
parser=argparse.ArgumentParser();parser.add_argument('--repo',type=pathlib.Path,required=True);args=parser.parse_args()
def read(p):return json.loads((O/p).read_text())
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
repo=args.repo.resolve()
prior35=repo/'record/audits/editorial_review_cycle35_20261228/native_finite'
prior36=repo/'record/audits/editorial_review_cycle36_20261228/native_balanced'
# Archived packages are mandatory, not opportunistic scratch references.
for p,d in [(prior35,'d2c74d3d724785361a33ec578e6fe1f20d853fa40786e7cb0bf943190542c18a'),(prior36,'9856a833949dfe34186b3c82413009f1f505c867043a06b027591c10f149d76e')]:
 manifest=p/'agent-SHA256SUMS'
 ck(manifest.is_file(),'required archived prerequisite manifest missing '+str(manifest))
 ck(sha(manifest)==d,'sealed source dependency')
 for line in manifest.read_text().splitlines():
  digest,rel=line.split(None,1); path=p/rel.strip()
  ck(path.is_file() and sha(path)==digest,'sealed prerequisite member mismatch '+str(path))
 # Confirm the complete manifest is checked, not just the provenance digest.
ck((R/'cycle35_input.py').read_bytes()==(prior35/'rational_crosscheck.py').read_bytes()==(prior36/'cycle35_input.py').read_bytes(),'exact rational input')
ck((R/'arb_input.py').read_bytes()==(prior35/'directed_angular.py').read_bytes()==(prior36/'arb_input.py').read_bytes(),'exact Arb input')
# Bind downstream caps to the actual cycle36 sealed arithmetic, rather than merely hard-coding them.
prior_taylor=json.loads((prior36/'outputs/taylor.json').read_text())
prior_n32=json.loads((prior36/'outputs/n32.json').read_text())
ck(all(Q(row['H_upper_e12'],10**12)<=Q(cap) for row,cap in zip(prior_taylor['levels'][:2],['0.00000001773','0.001428822'],strict=True)),'cycle36 first-return caps')
ck(Q(prior_n32['H_signed_upper_e12'],10**12)<=Q('13.464143'),'cycle36 n32 signed first-return cap')
# Primary output equivalence.
for a,b in [('raw.json','raw_O.json'),('arb256.json','arb384_O.json'),('source_verify.txt','source_verify_O.txt')]:
 ck((O/a).read_bytes()==(O/b).read_bytes(),'normal/-O mismatch '+a)
a=read('raw.json');b=read('arb256.json')
rows=[]
for x,y in zip(a['levels'],b['levels'],strict=True):
 for k in y:
  if k in x:ck(x[k]==y[k],'independent endpoint mismatch '+k)
 n=x['n'];V=Q(x['best_lower_floor_e12'],10**12);U=Q(x['complete_upper_ceil_e12'],10**12)
 H=Q({30:'0.00000001773',31:'0.001428822',32:'13.464143'}[n]);N=41**n;A=10**6
 err=(20*(7+175*13)+1280)*(Q(35,A*A)+Q(14,10*A))+Q(1368,A)+Q(60,N)
 vals={'full_balanced_lower_floor_e12':V-H,'nonzero_balanced_lower_floor_e12':V-H-Q('2.08'),'selected_A1e6_lower_floor_e12':V-16-Q(8,3)-Q(312,175)-err}
 rows.append({'n':n,**{k:v.numerator*10**12//v.denominator for k,v in vals.items()}})
 ck(V>Q({30:'21.7401410448',31:'21.7401404287',32:'21.7147805147'}[n]) and U<Q({30:'21.7401410453',31:'21.7401757655',32:'24.8440212834'}[n]),'complete raw thresholds')
ck(read('downstream.json')=={'levels':rows},'downstream receipt')
def neg(fn,msg):
 try:fn()
 except ArithmeticError as e:
  ck(msg in str(e),'unexpected guard '+str(e))
  return msg
 raise ArithmeticError('negative unexpectedly passed')
negatives=[neg(lambda:gauge(32,tau=Q(1,10**79)),'literal pin'),neg(lambda:gauge(32,L=10**40),'gauge regime'),neg(lambda:gauge(33,L=10**24,ratio=16),'gauge regime'),neg(lambda:kernel_budget(41),'local chord regime')]
for mode in ('','-O'):
 p=subprocess.run([sys.executable]+([mode] if mode else [])+['verify_sources_historical.py','--repo',str(args.repo.resolve()),'--negative'],cwd=R,capture_output=True,text=True)
 ck(p.returncode and 'source hash mismatch' in p.stderr,'source negative')
 negatives.append('source mismatch '+(mode or 'normal'))
print(json.dumps({'exact_direct_polynomial_controls':small_sums_controls(),'raw_arithmetic':raw_marks(),'negative_controls':negatives,'independent_all_endpoint_rows_match':True,'exact_prerequisite_seals':True,'downstream':rows},sort_keys=True,indent=2))
