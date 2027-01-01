import os,hashlib,zipfile,tarfile,json,collections,pathlib,re,struct,subprocess
from pathlib import Path
os.chdir(Path(__file__).parent)
def H(b):return hashlib.sha256(b).hexdigest()
def ck(v,s):
 if not v:raise RuntimeError(s)
def J(z,p):return json.loads(z.read(p))
def main():
 z=zipfile.ZipFile("727.aggregate.zip"); rep=json.loads(z.read("workspace.json")); r= {}
 ck(H(Path("727.aggregate.zip").read_bytes())=="546ad20baebe3fdff3fedfcd9672f5f4f076026aef8c1a4d5e359111869f4fff","aggregate digest")
 ck(len(z.namelist())==len(set(z.namelist())) and z.testzip() is None,"ZIP CRC/duplicates")
 r['zip_entries']=len(z.namelist())
 commit='865cc160275483aab12f106f3bcd5b3aa7df659a'
 ck(rep['input_commit']==commit,"aggregate commit")
 ls={}
 for line in Path('727.ls-tree.z').read_bytes().split(b'\0'):
  if line:
   mode,typ,rest=line.split(b' ',2); sha,path=rest.split(b'\t',1); ls[path.decode()]=(mode.decode(),sha.decode())
 source={}
 prefix="BGS-"+commit+"/"
 with tarfile.open('727.hosted.tgz',mode='r|gz') as t:
  for m in t:
   if not m.isfile() and not m.issym():continue
   p=m.name[len(prefix):];ck(m.name.startswith(prefix) and p in ls and p not in source, 'path '+p)
   data=t.extractfile(m).read() if m.isfile() else m.linkname.encode()
   ck(ls[p][0]==('120000' if m.issym() else '100755' if m.mode&0o111 else '100644'), 'mode '+p)
   ck(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==ls[p][1], 'git blob '+p)
   source[p]=H(data)
 ck(source.keys()==ls.keys(), 'source missing '+str(list(ls.keys()-source.keys())[:5]))
 ck(source==rep['source_manifest'], 'source manifest')
 r['git_verified_files']=len(source);r['source_sha256']=rep['source_tree_sha256_before']
 ck(rep['source_tree_sha256_after']==rep['source_tree_sha256_before'] and rep['source_tree_unchanged'] and not rep['allow_dirty'] and rep['git_status_before']==rep['git_status_after']==[],'dirty')
 wschecks={x['name']:x for x in rep['checks']}; ck(len(wschecks)==len(rep['checks'])==rep['total']==rep['passed']==2676,'plan count')
 for x in wschecks.values():ck(x['execution_status']=='passed' and x['exit_code']==0 and x['source_unchanged'] and x['sha256']==source[x['source']], 'check provenance '+x['name'])
 refs=rep['artifact_file_sha256']; 
 for p,h in refs.items(): ck(H(z.read('checks/'+p))==h,p)
 r['declared_artifacts_rehashed']=len(refs)
 r['shards']=[];seen=set(); mapped=set()
 for i in range(8):
  s=zipfile.ZipFile(next(Path().glob(f'workspace-shard-*-{i}.zip')));ck(s.testzip() is None,'shard zip')
  a=s.read('workspace.json'); q=json.loads(a);ck(q['input_commit']==commit and q['source_manifest']==source and q['complete_plan_sha256']==rep['complete_plan_sha256'],f'shard source/plan {i}')
  k=f'checks/_workspace_shard_receipts/{i}.json';ck(z.read(k)==a and H(a)==rep['raw_shard_receipts'][i]['sha256'],'shard receipt');mapped.add(k)
  for x in q['checks']:
   n=x['name'];ck(n not in seen and x==wschecks[n],n);seen.add(n)
  r['shards'].append(len(q['checks']))
  for p in s.namelist():
   if p=='workspace.json':continue
   if p.endswith('/workspace_progress.jsonl'):ck(H(s.read(p))==q['progress_receipt_sha256'],'progress')
   # Random certificate directories are canonicalized during assembly.
   if p not in z.NameToInfo:
    h=H(s.read(p)); opts=[k for k in refs if refs[k]==h and Path(k).name==Path(p).name]
    ck(opts,f'unmapped {p}');p2='checks/'+opts[0]
   else:p2=p
   ck(s.read(p)==z.read(p2),'assembled '+p);mapped.add(p2)
 ck(seen==set(wschecks),'partial plan')
 e=zipfile.ZipFile(next(Path().glob('explicit-replay*.zip'))); p='checks/_explicit_replay_receipt.json';ck(e.read('explicit-replay-receipt.json')==z.read(p),'replay receipt');mapped.add(p)
 er=J(z,p);ck(er['source_manifest']==source and er['input_commit']==commit,'explicit source')
 for k,h in er['logs'].items():
  dest='checks/_explicit_replays/'+k; ck(e.read('checks/'+k)==z.read(dest) and H(z.read(dest))==h,dest);mapped.add(dest)
 dest='fixed-map-replay/verification.json';ck(e.read(dest)==z.read(dest) and H(z.read(dest))==er['supplement_sha256'],dest);mapped.add(dest)
 ck(H(z.read('checks/_workspace_shard_receipts/aggregate_progress.jsonl'))==rep['progress_receipt_sha256'],'progress');mapped.update(['checks/_workspace_shard_receipts/aggregate_progress.jsonl','workspace.json'])
 ck(mapped==set(z.namelist()),'unmapped aggregate '+str(list(set(z.namelist())-mapped)[:12]))
 r.update(passed=len(seen),explicit_logs=len(er['logs']),aggregate_complete=len(mapped),plan_sha256=rep['complete_plan_sha256'])
 step=zipfile.ZipFile('hosted-manuscript.zip');m=J(step,'build_manifest.json');ck(m['sources_unchanged'] and not m['forbidden_warnings'] and m['status']=='PASS' and m['page_count']==7000,'pdf')
 for k,h in m['source_sha256'].items():ck(source[k]==h,'tex '+k)
 for x in m['passes']:ck(x['returncode']==0 and H(step.read(x['log']))==x['sha256'],'pdflatex log')
 ck(H(step.read('BGS_unified.pdf'))==m['pdf_sha256'] and H(step.read('BGS_unified.log'))==m['latex_log_sha256'],'hosted pdf')
 r.update(pdf_sha256=m['pdf_sha256'],tex_sources=len(m['source_sha256']),pdf_pages=m['page_count'])
 for f in Path().glob('wave2-portable*.zip'):
  w=zipfile.ZipFile(f);r[f.stem]=[]
  for n in w.namelist():
   if n.endswith('.expected.raw'):
    name=n[:-13]; same=w.read(n)==w.read(name+'.actual.raw');r[f.stem].append([name,same])
 print(json.dumps(r,indent=2));Path('independent_verified.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n')
main()
