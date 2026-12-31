import json,zipfile,hashlib,subprocess,pathlib,stat,sys
R=pathlib.Path('post718-next-main').resolve();D=pathlib.Path('kraus-integration/hosted719-fixed').resolve()
sys.path.insert(0,str(R/'computations/verification'))
import wave2_portable_replay as p
import wave2_checked_replay as h
sha=lambda b:hashlib.sha256(b).hexdigest()
def archive(path,expected):
 b=path.read_bytes();assert sha(b)==expected;z=zipfile.ZipFile(path);n=z.namelist();assert len(n)==len(set(n));assert all(not pathlib.PurePosixPath(k).is_absolute() and '..' not in pathlib.PurePosixPath(k).parts for k in n);assert not any(stat.S_ISLNK(v.external_attr>>16) for v in z.infolist());return z
man='d4075b8ce0bc2875f5e6f67ed9ed7d80ad2001094c45889c45b2cc51bb2845a3'
with archive(D/'manuscript.zip',man) as z:
 raw=z.read('build_manifest.json');m=json.loads(raw);assert m['status']=='PASS' and m['sources_unchanged'] and not m['forbidden_warnings'];assert m['engine_kind']=='pdflatex';assert len(m['passes'])==3
 for rel,d in m['source_sha256'].items():assert sha((R/rel).read_bytes())==d,rel
 for x in m['passes']:assert x['returncode']==0 and sha(z.read(x['log']))==x['sha256']
 pdf=z.read('BGS_unified.pdf');assert len(pdf)==m['pdf_bytes'] and sha(pdf)==m['pdf_sha256'];assert sha(z.read('BGS_unified.log'))==m['latex_log_sha256'];(D/'verified719.pdf').write_bytes(pdf)
 pages=int(next(x.split(':',1)[1] for x in subprocess.check_output(['pdfinfo',str(D/'verified719.pdf')],text=True).splitlines() if x.startswith('Pages:')).strip());assert pages==m['page_count']
 result=dict(status='PASS',artifact_id=18356453076,artifact_sha256=man,source_count=len(m['source_sha256']),pass_logs=[x['sha256'] for x in m['passes']],manifest_sha256=sha(raw),pdf_sha256=sha(pdf),pages=pages,checkout='14aa603acc7700adc11273dbdd8c880c0cad4eea',tree='615d7d55087574fed49b63ec2a6118daadfa94fa')
(D/'manuscript719_verification.json').write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
cached=p.sealed_source_bytes(R);hashes={k:sha(v) for k,v in cached.items()};contract=h.strict_json(cached[h.CONTRACT]);inputs=h.strict_json(cached[h.INPUTS]);pins={rel:x['sha256'] for rel,x in inputs['files'].items()};scoped=(json.dumps({'schema':'bgs-wave2-runtime-scoped-snapshot-v1','files':pins},indent=2)+'\n').encode();tasks={t['name']:t for t in contract['tasks']}
assert len(hashes)==70
out=[]
for name,id,digest in [('haswell',18356212968,'1e0203eab81e52dcd208e3570d86390af6e277f27b27ce019ed21f718470e58d'),('zen3',18356807529,'fd61afff4e550842df0aa25c720895696f47ce26267fe113e794b184a7dc60f5')]:
 with archive(D/(name+'.zip'),digest) as z:
  raw=z.read('replay_manifest.json');m=h.strict_json(raw);assert m['status']=='passed' and m['source_hashes']==hashes and m['original_sources_unchanged'] and m['copied_inputs_authenticated'];assert m['optimization']==0 and len(m['tasks'])==8
  for item in m['artifacts']:
   b=z.read(item['path']);assert len(b)==item['bytes'] and sha(b)==item['sha256']
  assert set(z.namelist())=={x['path'] for x in m['artifacts']}|{'replay_manifest.json'}
  assert z.read('replay_contract.original.json')==cached[h.CONTRACT];assert z.read('source_bindings.original.json')==(R/h.BINDINGS).read_bytes();assert z.read('scoped_input_bindings.original.json')==cached[h.INPUTS];assert z.read('runtime_scoped_snapshot_manifest.json')==scoped
  tt={}
  for t in m['tasks']:
   n=t['name'];task=tasks[n];expected=z.read(n+'.expected.raw');actual=z.read(n+'.actual.raw');assert sha(expected)==t['expected_raw_sha256'] and sha(actual)==t['actual_raw_sha256'];assert expected==cached[task['expected']] and t['source_sha256']==sha(cached[task['source']]);assert t['status']=='passed' and t['exit_status']==0 and not z.read(n+'.stderr')
   context={'optimization':0,'source_digest':sha(cached[task['source']]),'extra_digests':{sha(cached[x]) for x in task['extra_sources']},'historical_manifest_digest':contract['historical_manifest_sha256'],'scoped_manifest_digest':sha(scoped),'snapshot_pins':pins}
   with p.portable_comparison_scope(): info=h.compare(h.strict_json(expected),h.strict_json(actual),task,context)
   assert info['scientific_sha256']==t['scientific_sha256'],n
   tt[n]={'scientific':info['scientific_sha256'],'source':t['source_sha256'],'expected':t['expected_raw_sha256'],'actual':t['actual_raw_sha256']}
  out.append(dict(status='PASS',arch=name,artifact_id=id,artifact_sha256=digest,source_count=len(hashes),artifact_files=len(m['artifacts']),tasks=tt,manifest_sha256=sha(raw)));print(name,'PASS',len(tt),'tasks',flush=True)
assert [{k:v for k,v in t.items() if k!='actual'} for t in out[0]['tasks'].values()]==[{k:v for k,v in t.items() if k!='actual'} for t in out[1]['tasks'].values()]
(D/'portable719_verification.json').write_text(json.dumps(dict(status='PASS',architectures=out,comparison='All eight actual normalized scientific digests, source and expected digests match; disclosed raw float/provenance differences passed the original sealed portable comparator.'),indent=2)+'\n')
