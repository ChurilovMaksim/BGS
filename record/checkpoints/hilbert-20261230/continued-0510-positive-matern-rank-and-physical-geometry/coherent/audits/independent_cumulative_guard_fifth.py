#!/usr/bin/env python3
"""Independent immutable integration audit; --execute reruns current packet's standalones and 13 guarded modes each."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse,ast,collections,concurrent.futures,functools,hashlib,json,os,pathlib,re,subprocess,sys,tempfile
p=argparse.ArgumentParser(description=__doc__)
for k in ('repository','gates','pdf'):p.add_argument('--'+k,type=pathlib.Path,required=True)
for k in ('old','head','tree','inherited','evidence'):p.add_argument('--'+k,required=True)
p.add_argument('--execute',action='store_true');a=p.parse_args();root=a.repository
H=lambda s:hashlib.sha256(s).hexdigest();Z=H(b'');old=a.old;head=a.head;fresh=a.evidence.rstrip('/')
def git(*args):return subprocess.check_output(['git',*args],cwd=root)
ref=lambda n:git('rev-parse',n).decode().strip()
assert ref(head+'^{tree}')==a.tree
for x in [a.inherited,old]:assert subprocess.run(['git','merge-base','--is-ancestor',x,head],cwd=root).returncode==0
for folder in ('record','mathematics','manuscript','literature','formalization','.github'):
 assert ref(old+':'+folder)==ref(head+':'+folder)
changed=set(git('diff','--name-only',old,head).decode().splitlines());packages=sorted(p.rsplit('/',1)[0] for p in changed if p.endswith('/guard_transform.json'))
assert fresh in packages
proc=subprocess.Popen(['git','cat-file','--batch'],cwd=root,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
@functools.lru_cache(maxsize=900)
def cat(rev,path):
 proc.stdin.write((rev+':'+path+'\n').encode());proc.stdin.flush();r=proc.stdout.readline().decode().split();assert len(r)==3 and r[1]=='blob',(rev,path,r)
 s=proc.stdout.read(int(r[2]));assert proc.stdout.read(1)==b'\n';return s
J=lambda rev,path:json.loads(cat(rev,path));P='Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.'
guard=f'if not __debug__:\n    raise RuntimeError({P!r})\n'.encode();G=ast.dump(ast.parse(guard).body[0]);
def pre(s):
 v=ast.parse(s).body
 if isinstance(v[0],ast.Expr) and isinstance(v[0].value,ast.Constant) and isinstance(v[0].value.value,str):v=v[1:]
 while v and isinstance(v[0],ast.ImportFrom) and v[0].module=='__future__':v=v[1:]
 return bool(v) and ast.dump(v[0])==G
mods={f'{c}_{q}' for c in ('-O','-OO','env1','env2') for q in ('cli','import')}|{'mutant_'+c for c in ('normal','-O','-OO','env1','env2')}
known=set();tot=collections.Counter();jobs=[];coldret=[];refs={}
for d in packages:
 local=lambda f:d+'/'+f
 T=J(head,local('guard_transform.json'));r=J(head,local('assertion_guard_checks.json'));entries=T['entries'];rr=r['files'];assert entries.keys()==rr.keys() and r['modes_per_source']==13
 mf=local('MANIFEST.json');replay=local('finite_replay.json' if '2346_2347' in d else 'independent_integration_replay.json');
 known|={local(k) for k in ('guard_transform.json','assertion_guard_checks.json','MANIFEST.json','README.md','structural-gates.json')}|{replay}
 v0=J(old,mf)['assets'];v=J(head,mf)['assets'];assert v.keys()==v0.keys()
 prev=J(old,replay)['rows'];cur=J(head,replay)['rows'];assert len(prev)==len(cur);newnames={pathlib.Path(x).name:x for x in entries}
 for c,b in zip(cur,prev):
  assert (c['kind'],c['source'])==(b['kind'],b['source']); name=c['source']
  if name not in newnames:
   if c!=b:
    assert c['kind']=='guard' and all(c[k]==v for k,v in b.items() if k!='stderr')
    relative=re.sub(r'File "[^"\n]*/computations/verification/','File "computations/verification/',b['stderr'])
    assert c['stderr']==relative and P in c['stderr'];tot['unchanged_guard_traceback_paths_relativized']+=1
   continue
  ex=entries[newnames[name]];assert b['sha256']==ex['original_sha256'] and c['sha256']==ex['maintained_sha256']
  if c['kind']=='normal':
   assert c['exit']==b['exit']==0 and c['stdout']==b['stdout'] and c['stderr']==b['stderr']
   assert H(c['stdout'].encode())==rr[newnames[name]]['normal_stdout_sha256'];tot['unchanged_receipted_normal_outputs']+=1
  else:
   assert c['kind']=='guard' and c['exit']!=0 and not c['stdout'] and P in c['stderr'] and c['flag']==b['flag'] and c['extra_environment']==b['extra_environment']
 for pat,ex in entries.items():
  src=cat(head,pat);raw=cat(old,pat);assert cat(head,ex['original'])==raw and H(src)==ex['maintained_sha256'] and H(raw)==ex['original_sha256'];assert pre(src) and not pre(raw)
  if 'offset_bytes' in ex:
   n=ex['offset_bytes'];assert src==raw[:n]+guard+raw[n:] and H(raw[:n])==ex['unchanged_prefix_sha256'] and H(raw[n:])==ex['unchanged_suffix_sha256']
  else:
   og=ex['old_guard'].encode();ng=ex['new_guard'].encode();assert raw.count(og)==1 and ng==guard and raw.replace(og,guard)==src
  nc=rr[pat];assert set(nc['modes'])==mods and nc['guard_deletion_static_detected'] and nc['maintained_sha256']==H(src) and nc.get('protected_old_sha256',nc.get('original_sha256'))==H(raw)
  for key,c in nc['modes'].items():
   assert c['exit']!=0 and c['no_outputs']
   if 'mutant' in key:assert ('false' in c['expected_refusal'].lower()) if key=='mutant_normal' else (P==c['expected_refusal'])
   else:assert c['stdout_empty'] and c['policy_message_present']
  if d==fresh:jobs.append((pat,src,raw,nc['normal_stdout_sha256'],nc['normal_stderr_sha256']))
  known|={pat,ex['original']};tot['transformed_verifiers']+=1;tot['recorded_negative_modes']+=len(mods)
 for cid,row in v.items():
  for f,h in row.items():assert H(cat(head,f))==h,(cid,f)
  for f,h in v0[cid].items():
   assert f in row
   if f not in entries:assert row[f]==h
 for f in entries:
  cc={cid for cid,ff in v0.items() if f in ff};assert cc and all(entries[f]['original'] in v[cid] and local('guard_transform.json') in v[cid] for cid in cc)
 assert cat(head,local('README.md')).startswith(cat(old,local('README.md')))
 refs[d]=dict(verifiers=len(entries),exact_assets=len({f for row in v.values() for f in row}),normal_and_guard_and_lean_rows=len(cur));
 if d!=fresh:
  for fi in known:
   if fi.startswith(d+'/') or fi in entries: assert cat(head,fi)==cat(a.inherited,fi)
extra=fresh+'/cumulative_assertion_guard_controls.json'
ci=J(head,extra);known.add(extra)
assert ci['schema']=='cumulative-assertion-guard-controls-v1'
assert set(ci['packets'])=={pathlib.Path(x).name for x in packages}
for d in packages:
 q=ci['packets'][pathlib.Path(d).name]
 assert q['repairs']==refs[d]['verifiers'] and q['individual_checks_sha256']==H(cat(head,d+'/assertion_guard_checks.json')) and q['transform_sha256']==H(cat(head,d+'/guard_transform.json'))
assert ci['distinct_repaired_sources']==ci['guard_deletion_detections']==tot['transformed_verifiers']
assert ci['individual_negative_execution_controls']==tot['recorded_negative_modes']
pol=ci['official_repository_static']
assert pol['command']==['python','computations/maintenance/assertion_policy.py'] and H(cat(head,pol['command'][1]))==pol['policy_source_sha256']
check=subprocess.run([sys.executable,'-B',pol['command'][1]],cwd=root,capture_output=True,timeout=300)
assert check.returncode==pol['exit']==0 and not check.stderr and check.stdout.decode()==pol['stdout'] and H(check.stdout)==pol['stdout_sha256']
assert changed<=known and all(x.startswith(('computations/verification/','evidence/research/')) for x in changed)
known_gate=cat(head,fresh+'/structural-gates.json');assert known_gate==(a.gates/'wave_gates.json').read_bytes();gates=json.loads(known_gate)['gates']
for g in gates:assert g['exit']==0 and H((a.gates/(g['name']+'.log')).read_bytes())==g['output_sha256']
pdf=J(head,fresh+'/strict-pdf.json');assert cat(head,fresh+'/strict-pdf.json')==cat(old,fresh+'/strict-pdf.json')==(a.pdf/'build_manifest.json').read_bytes()
assert pdf['sources_unchanged'] and not pdf['forbidden_warnings'] and pdf['status']=='PASS'
for f,h in pdf['source_sha256'].items():assert H(cat(head,f))==h
for g in pdf['passes']:assert g['returncode']==0 and H((a.pdf/g['log']).read_bytes())==g['sha256']
assert H((a.pdf/'BGS_unified.log').read_bytes())==pdf['latex_log_sha256'];b=(a.pdf/'BGS_unified.pdf').read_bytes();assert H(b)==pdf['pdf_sha256'] and len(b)==pdf['pdf_bytes']
assert int(re.search(r'^Pages:\s*(\d+)',subprocess.check_output(['pdfinfo',str(a.pdf/'BGS_unified.pdf')]).decode(),re.M)[1])==pdf['page_count'];del b
assert ci['current_packet_scoped_replays']==refs[fresh]['normal_and_guard_and_lean_rows'] and ci['current_packet_structural_gates']==len(gates) and ci['unchanged_strict_pdf_source_inputs']==len(pdf['source_sha256']) and ci['unchanged_pdf_sha256']==pdf['pdf_sha256']
proc.stdin.close();proc.wait()
# Cold rerun on independent temp copies (all fresh fifth-wave source files standalone).
# Static insertion of an intentionally false verification assertion tests all optimized-mode refusal paths.
def run_one(job):
 pat,src,raw,normal,stderr=job
 with tempfile.TemporaryDirectory() as td:
  cwd=pathlib.Path(td);file=cwd/'source.py';file.write_bytes(src);mfile=cwd/'control.py';at=src.index(guard)+len(guard);mfile.write_bytes(src[:at]+b"assert False, 'independent deliberately false verification predicate'\n"+src[at:]);
  def child(mode,file,import_=False):
   env=dict(os.environ);env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1');env.pop('PYTHONOPTIMIZE',None);flags=['-B'];
   if mode in ('-O','-OO'):flags+=[mode]
   if mode.startswith('env'):env['PYTHONOPTIMIZE']=mode[-1]
   argv=['-c','import importlib.util,sys;s=importlib.util.spec_from_file_location("tested",sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)',str(file)] if import_ else [str(file)]
   x=subprocess.run([sys.executable,*flags,*argv],cwd=cwd,env=env,capture_output=True,timeout=240);assert set(q.name for q in cwd.iterdir())=={'source.py','control.py'}
   return x
  out=child('normal',file);assert out.returncode==0 and H(out.stdout)==normal and H(out.stderr)==stderr,(pat,H(out.stdout),normal,out.stderr[-200:])
  src0=file.read_bytes();file.write_bytes(raw);pr=child('normal',file);assert pr.stdout==out.stdout and pr.stderr==out.stderr and pr.returncode==0;file.write_bytes(src0)
  for mode in ('-O','-OO','env1','env2'):
   for imp in (False,True):
    z=child(mode,file,imp);assert not z.stdout and z.returncode!=0 and P.encode() in z.stderr
  for mode in ('normal','-O','-OO','env1','env2'):
   z=child(mode,mfile);msg=b'independent deliberately false verification predicate' if mode=='normal' else P.encode();assert z.returncode!=0 and not z.stdout and msg in z.stderr
 return pathlib.Path(pat).name
if a.execute:
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:coldret=list(pool.map(run_one,jobs))
print(json.dumps(dict(status='PASS_IMMUTABLE_LOCAL_REVIEW_NOT_HOSTED',old=old,head=head,tree=a.tree,inherited=a.inherited,unique_changed_paths=len(changed),packages=refs,cumulative_binding_counts=tot,independent_official_static_pass=True,cumulative_receipt_sha256=H((root/extra).read_bytes()),fresh_verifiers=len(jobs),negative_modes_independently_reexecuted=13*len(coldret),cold_old_new_normal_pairs=len(coldret),structural_full_logs=len(gates),strict_pdf_inputs=len(pdf['source_sha256']),strict_pdf_sha256=pdf['pdf_sha256'],strict_pdf_pages=pdf['page_count'],verified_strict_pass_logs=len(pdf['passes']),scope='No full new build, no hosted status or branch approval.'),sort_keys=True,indent=2))
