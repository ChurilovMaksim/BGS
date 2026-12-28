import contextlib,collections,gzip,hashlib,io,json,runpy,sys
from pathlib import Path
HERE=Path(__file__).parent; R=HERE.resolve().parents[3]
oldsys=sys.argv[:]
try:
 sys.argv=[str(HERE/'census.py'),'--root',str(R),'--check']
 with contextlib.redirect_stdout(io.StringIO()):m=runpy.run_path(str(HERE/'census.py'))
finally:sys.argv=oldsys
A=R/'record/audits/editorial_review_cycle3_20261228/lean_ci_source_receipt_602'
r=json.load(open(A/'receipt.json')); raw=gzip.decompress((A/'github_lean_job.log.gz').read_bytes())
if hashlib.sha256(raw).hexdigest()!=r['log_utf8_sha256']:raise ValueError('old exact log hash')
old,built=m['parse_log'](raw.decode().splitlines())
new=json.load(gzip.open(HERE/'axiom_receipt.json.gz'))
def key(x):return (x['source'],x['print_line'],x['name'],tuple(x['axioms_raw']))
co=collections.Counter(map(key,old));cn=collections.Counter(map(key,new['prints']))
cor=[x for x in old if x['name']=='Bgs.Fm009TraceObstruction.trace_cube_eq_zero_of_common_reversor']
if len(cor)!=1 or cor[0]['log_end']==cor[0]['log_start']:raise ValueError('expected one wrapped rectification')
other=['Bgs.Fm009CubeArith.S_cube_sub_one','Bgs.Fm009CubeArith.det_S_cube_sub_one','Bgs.Fm009CubeArith.det_unit_of_coprime']
if any(x['name'] in other for x in old):raise ValueError('unexpected disclosure')
old_src=r['module_sha256']; new_src={p:m['source_sha256'] for p,m in new['modules'].items()}
delta=dict(source_module_added=sorted(set(new_src)-set(old_src)),source_module_removed=sorted(set(old_src)-set(new_src)),source_module_changed=[dict(source=p,old_sha256=old_src[p],new_sha256=new_src[p]) for p in sorted(set(old_src)&set(new_src)) if old_src[p]!=new_src[p]],old_head=r['head'],old_log_sha256=hashlib.sha256(raw).hexdigest(),old_print_count=len(old),new_print_count=len(new['prints']),old_unique_names=len({x['name'] for x in old}),old_wrapped_events=sum(x['log_end']>x['log_start'] for x in old),old_trust=dict(collections.Counter(x['trust_class'] for x in old)),
  old_prints_removed=[list(k) for k in (co-cn).elements()],new_prints_added=[list(k) for k in (cn-co).elements()],
  cycle5_addendum=dict(reason='Old parser required axiom list on a single line. It missed wrapped FM009 trace-cube disclosure, now found without changing old immutable file.',previous_additional_printed=21,corrected_additional_printed=22,previous_additional_unprinted=4,corrected_additional_unprinted=3,still_unprinted=other,exact_rectifying_print=cor[0]))
(HERE/'comparison_602.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(delta,ensure_ascii=False,indent=2))
