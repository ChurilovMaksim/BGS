from flint import arb,ctx
from decimal import Decimal
from collections import defaultdict
from pathlib import Path
import json
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
ctx.prec=160
r=Path('/tmp/bgs-audit-main'); comp=r/'computations/verification'; N15=comp/'lineN15/logs/a_cert3.jsonl'; census=comp/'lineN_span/logs/span_census_J16.jsonl'
rows=[json.loads(l,parse_float=Decimal) for l in open(N15)]
for f in sorted((r/'evidence/executions/20261101/lineNgas/N20/logs').glob('a_cert_ext*.jsonl')):rows.extend(x for x in map(lambda l:json.loads(l,parse_float=Decimal),open(f)) if not x.get('coded'))
sp={(x['a'],x['b']):x['span'] for x in map(json.loads,open(census))}
E=1+arb(2).sqrt();theta=arb(2).log()/E.log();beta=(arb(25)/7).log()/E.log();q=(arb(2).log()*arb('1.5')*(1-beta)).exp(); M=arb('.00103')
for C,J,a,cp,k in [('0.082',12,'.004319','.002620','.0011115'),('0.082',12,'.004410','.00263','.001113'),('.04',12,'.003184','.00259','.0010956'),('.00088',12,'.002619','.002565','.0010877'),('.082',14,'.003329','.00259','.0010975')]:
 C,a,cp,k=map(arb,(C,a,cp,k)); W=defaultdict(arb); seen=set()
 for x in rows:
  ab=(x['a'],x['b']);
  if x['j']>J or ab in {(1,0),(0,1),(2,0),(0,2)} or x['zr']>=4:continue
  assert ab not in seen;seen.add(ab);W[sp[ab]+4]+=arb(str(x['absw_up']))
 b=a+k; S=arb(0); S1=arb(0)
 for L,w in W.items():
  aw=2*w*(b*L+7*k).exp()*arb('1.000000001');S+=aw;S1+=L*aw
 R=q*(theta*b).exp();assert R<1; j=J+1; g=R**j/(1-R);gj=R**j*(j-(j-1)*R)/(1-R)**2;pref=2*C*C.sqrt()*(7*b+7*k).exp();S+=pref*g;S1+=pref*(theta*gj+7*g)
 U=M*(7*cp+7*(a+S)+S1).exp(); vals=[cp-arb(12)/5*U,k-(7*cp).exp()*U,a-S-(S1+12*k)/5]
 assert all(v>0 for v in vals)
 print('J',J,'C',C,'a',a,'cp',cp,'k',k,'S',S,'slack',*[float(v.lower()) for v in vals],flush=True)
