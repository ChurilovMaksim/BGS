from pathlib import Path
import json,hashlib
D=Path(__file__).parent.resolve();R=D.parent/'bgs_readonly_bootstrap';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();out=[];ref=None
for arch in ('HASWELL','ZEN3'):
 A=D/f'wave2-portable-{arch}-53321243897';m=json.loads((A/'replay_manifest.json').read_text());b=json.loads((A/'source_bindings.original.json').read_text());s=json.loads((A/'scoped_input_bindings.original.json').read_text());rt=json.loads((A/'runtime_scoped_snapshot_manifest.json').read_text());c=json.loads((A/'replay_contract.original.json').read_text())
 assert m['status']=='passed' and m['schema']=='bgs-wave2-portable-replay-v2' and len(m['tasks'])==8 and len(m['source_hashes'])==70 and len(rt['files'])==50
 assert all(m[k]for k in ('original_sources_unchanged','copied_inputs_authenticated','expected_bytes_cached_before_execution')) and not m['historical_wave2_source_modified']
 assert m['scientific_equality'] is False and m['historical_v1_numeric_reference_equality'] is False and m['scientific_comparison_mode']=='strict_typed_exact_and_original_numerical_bounds_with_four_declared_basis_invariant_schur_split_norms'
 for p,h in m['source_hashes'].items():
  poss=[p,b['historical_resolutions'].get(p),s['files'].get(p,{}).get('source')];assert any(z and (R/z).is_file()and sha(R/z)==h for z in poss),p
 for p,h in rt['files'].items():
  q=s['files'][p];assert h==q['sha256'] and any(z and (R/z).is_file()and sha(R/z)==h for z in [q.get('source'),b['historical_resolutions'].get(p)]),p
 assert sha(A/'replay_contract.original.json')==sha(R/'record/wave2_replay_contract.json')
 assert sha(A/'source_bindings.original.json')==sha(R/'record/wave2_replay_source_bindings.json')
 assert sha(A/'scoped_input_bindings.original.json')==sha(R/'record/wave2_scoped_input_bindings.json')
 assert len(m['artifacts'])==44
 for t in m['artifacts']:
  p=A/t['path'];assert sha(p)==t['sha256'] and p.stat().st_size==t['bytes']
 assert {p.name for p in A.iterdir()if p.is_file()}=={t['path']for t in m['artifacts']}|{'replay_manifest.json'}
 for t,ct in zip(m['tasks'],c['tasks']):
  name=t['name'];assert name==ct['name'] and t['exit_status']==0 and t['status']=='passed'
  assert t['source_sha256']==sha(R/ct['source'])
  assert t['expected_raw_sha256']==sha(A/(name+'.expected.raw'))==sha(R/ct['expected'])
  assert t['actual_raw_sha256']==sha(A/(name+'.actual.raw'))
 hashes={t['name']:t['scientific_sha256']for t in m['tasks']}
 if ref is None:ref=hashes
 else:assert ref==hashes
 out.append({'arch':arch,'zip_SHA256':sha(D/(A.name+'.zip')),'manifest_SHA256':sha(A/'replay_manifest.json'),'source_pins':70,'scoped_pins':50,'artifact_files':44,'scientific_tasks':hashes,'historical_v1_numeric_reference_equality':False,'reviewed_portable_basis_invariant_scope':m['scientific_comparison_mode']})
p=D/'portable_independent.json';p.write_text(json.dumps({'status':'PASS','head':'7eff8c85b685d8dfa1ef95fd5e841292979de403','merge_ref':'d75920070251ddd4473986eeb99b5fc76e584818','scope':'All 70 reviewed source pins, 50 scoped pins, 44 actual artifact physical bytes per architecture; source/expected raw bytes matched exact maintained local immutable PR tree. Both architectures eight normalized scientific hashes exact identical. Existing explicitly reviewed portable basis-invariant four numerical checks preserve original thresholds; no claim of historical v1 float-to-float equality.','architectures':out},indent=2)+'\n');print(sha(p))
