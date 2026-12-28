if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import json,pathlib
P=pathlib.Path(__file__).parent; BASE=pathlib.Path('/tmp/bgs-audit-main/evidence/executions/20261101/lineNgas/N21/logs')
t=json.load(open(P/'N21/logs/tail_DT_36_60_KK16.json')); f=json.load(open(BASE/'f_postC_v2.json'))
assert set(t['T_by_G'])==set(map(str,range(36,61)))
assert len(t['T_by_G'])==25 and t['KK']==16
assert all(f['count_by_G'][str(G)]==100 for G in range(16,37))
# exact rational reading of float outputs, additionally cover conversion to upper float by one ulp
import math
up=lambda x:F(math.nextafter(x,math.inf))
tail=sum(up(t['T_by_G'][str(G)]) for G in range(37,61))
rem=up(t['remainder'])
box=sum(up(f['dev_by_G'][str(G)]) for G in range(16,37))
low=up(f['coded_sum_abs_dev_upper_G_le_15'])
samples=json.load(open(P/'fresh_samples.json'))
assert len(samples)==24 and {s['G'] for s in samples}=={0,3,15,16,36,44}
assert max(s['dmid'] for s in samples)<1e-12
assert max(abs(s['relE']) for s in samples)<1e-6
assert tail<F('1.0843e-7') and rem<F('3.1e-13')
assert box<F('2.712658e-6') and low<F('2.2102e-6')
assert low+box+tail+rem<F('5.0313e-6')
print('fresh corrected tail 37..60',float(tail),'remainder',float(rem))
print('archived CA-fp low/box',float(low),float(box),'mixed total',float(low+box+tail+rem))
print('samples',len(samples),'max dmid',max(s['dmid'] for s in samples),'max relE',max(abs(s['relE']) for s in samples))
print('PASS; complete fresh D^T numerical postprocessing; partial CA-fp Lemma C replay; not new Lean or full Arb chain')
